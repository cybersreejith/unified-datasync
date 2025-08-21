from typing import Dict, Any

# Canonical schema: { id, name, email, enabled }

def to_canonical(system: str, record: Dict[str, Any]) -> Dict[str, Any]:
    if system == "AUTHE1.0":
        return {
            "id": record["uid"],
            "name": record["name"],
            "email": record.get("mail"),
            "enabled": bool(record.get("active", True)),
        }
    if system == "AUTHE2.0":
        return {
            "id": record["id"],
            "name": record.get("full_name"),
            "email": record.get("email"),
            "enabled": record.get("status", "enabled") == "enabled",
        }
    if system == "AUTHENG":
        emails = record.get("emails") or []
        return {
            "id": record.get("userId"),
            "name": record.get("displayName"),
            "email": emails[0] if emails else None,
            "enabled": not bool(record.get("isDisabled", False)),
        }
    raise ValueError(f"Unknown system: {system}")


def from_canonical(system: str, canonical: Dict[str, Any]) -> Dict[str, Any]:
    if system == "AUTHE1.0":
        return {
            "uid": canonical["id"],
            "name": canonical["name"],
            "mail": canonical.get("email"),
            "active": bool(canonical.get("enabled", True)),
        }
    if system == "AUTHE2.0":
        return {
            "id": canonical["id"],
            "full_name": canonical.get("name"),
            "email": canonical.get("email"),
            "status": "enabled" if canonical.get("enabled", True) else "disabled",
        }
    if system == "AUTHENG":
        return {
            "userId": canonical["id"],
            "displayName": canonical.get("name"),
            "emails": [canonical.get("email")] if canonical.get("email") else [],
            "isDisabled": not bool(canonical.get("enabled", True)),
        }
    raise ValueError(f"Unknown system: {system}")


def map_record(source: str, dest: str, record: Dict[str, Any]) -> Dict[str, Any]:
    canonical = to_canonical(source, record)
    # Ensure we carry same id if not present
    canonical.setdefault("id", record.get("uid") or record.get("id") or record.get("userId"))
    return from_canonical(dest, canonical)
