import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Literal, List, Dict, Optional
from .transform.mappings import map_record
from .agents.migrator import MigratorAgent
from .agents.sync import DataSyncAgent, SyncEvent
from .vectorstore.rag import SimpleVectorStore
from .vectorstore.knowledge import SCHEMA_DOCS

app = FastAPI(title="Unified DataSync API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory stores
JOBS: Dict[str, Dict] = {}
MOCK_DATA: Dict[str, List[Dict]] = {}
VECTOR = SimpleVectorStore()

class AgentConfig(BaseModel):
    source: Literal["AUTHE1.0", "AUTHE2.0", "AUTHENG"]
    destinations: List[Literal["AUTHE1.0", "AUTHE2.0", "AUTHENG"]]

class MigrateRequest(AgentConfig):
    job_id: Optional[str] = None

class SyncConfig(AgentConfig):
    enabled: bool = True

@app.on_event("startup")
def startup_event():
    # seed mock data for three systems (simple shape differences)
    MOCK_DATA["AUTHE1.0"] = [
        {"uid": "u1", "name": "Alice", "mail": "alice@x.com", "active": True},
        {"uid": "u2", "name": "Bob", "mail": "bob@x.com", "active": False},
    ]
    MOCK_DATA["AUTHE2.0"] = [
        {"id": "u3", "full_name": "Carol", "email": "carol@x.com", "status": "enabled"},
    ]
    MOCK_DATA["AUTHENG"] = [
        {"userId": "u4", "displayName": "Dave", "emails": ["dave@x.com"], "isDisabled": False},
    ]
    # seed vector knowledge for RAG helper
    VECTOR.add(SCHEMA_DOCS)

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/systems")
def get_systems():
    return ["AUTHE1.0", "AUTHE2.0", "AUTHENG"]

@app.get("/api/mock/{system}")
def get_mock(system: str):
    if system not in MOCK_DATA:
        raise HTTPException(404, "Unknown system")
    return MOCK_DATA[system]

@app.post("/api/migrate")
def migrate(req: MigrateRequest):
    job_id = req.job_id or f"job_{len(JOBS)+1}"
    src = req.source
    dests = [d for d in req.destinations if d != src]
    agent = MigratorAgent(mapper=map_record)
    migrated_summary: Dict[str, int] = {d: 0 for d in dests}
    for rec in MOCK_DATA.get(src, []):
        for d in dests:
            transformed = agent.transform(src, d, rec)
            MOCK_DATA.setdefault(d, []).append(transformed)
            migrated_summary[d] += 1
    JOBS[job_id] = {"type": "migrate", "source": src, "dests": dests, "summary": migrated_summary, "status": "done"}
    return {"job_id": job_id, **JOBS[job_id]}

SYNC_AGENT = DataSyncAgent(map_record)

@app.post("/api/sync/config")
def configure_sync(cfg: SyncConfig):
    SYNC_AGENT.configure(cfg.source, cfg.destinations, enabled=cfg.enabled)
    return {"status": "ok", "config": SYNC_AGENT.config}

@app.get("/api/sync/config")
def get_sync_config():
    return {"config": SYNC_AGENT.config}

@app.post("/api/sync/event")
def sync_event(ev: SyncEvent):
    if not SYNC_AGENT.config.get("enabled"):
        raise HTTPException(400, "Sync disabled")
    # push record to source mock data and propagate
    src = SYNC_AGENT.config.get("source")
    MOCK_DATA.setdefault(src, []).append(ev.record)
    propagated_to = []
    for d in SYNC_AGENT.config.get("destinations", []):
        transformed = SYNC_AGENT.transform(src, d, ev.record)
        MOCK_DATA.setdefault(d, []).append(transformed)
        propagated_to.append(d)
    return {"status": "ok", "propagated_to": propagated_to}

@app.get("/api/jobs")
def jobs():
    return JOBS

@app.get("/api/rag/search")
def rag_search(q: str):
    results = VECTOR.search(q, k=3)
    return {"query": q, "results": [{"text": t, "score": s} for t, s in results]}
