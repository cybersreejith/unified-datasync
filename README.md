# Unified DataSync (Agentic Migration + Real-time Sync)

This repo contains a minimal MVP for an agentic automation solution that migrates and syncs user data across multiple IDPs: AUTHE1.0, AUTHE2.0, AUTHENG.

Components:
- Backend: FastAPI + simple LangGraph scaffold running on port 12001
- Agents: MigratorAgent (batch migration), DataSyncAgent (watch-dog style real-time sync)
- Transformations: Source->Canonical->Destination mapping for different schemas
- Vectorstore: Simple in-memory vector store as RAG scaffold
- Frontend: React (Vite) UI on port 12000 with pages for configuration and status

Run locally:
1) Backend
   - python3 -m venv .venv && source .venv/bin/activate
   - pip install -r backend/requirements.txt
   - ./backend/uvicorn_start.sh

2) Frontend
   - cd frontend
   - npm install
   - npm run dev -- --host 0.0.0.0 --port 12000

Open UI at:
- https://work-1-euluvciffosqrpwp.prod-runtime.all-hands.dev (frontend)
- https://work-2-euluvciffosqrpwp.prod-runtime.all-hands.dev (backend)

API quick test:
- curl http://localhost:12001/api/systems
- curl -X POST http://localhost:12001/api/migrate -H 'Content-Type: application/json' -d '{"source":"AUTHE1.0","destinations":["AUTHE2.0","AUTHENG"]}'

Notes:
- OPENAI API not required for the MVP. Integrate OpenAI functions in agents if desired via env var OPENAI_API_KEY.
- Servers configured for CORS and dev proxy.
