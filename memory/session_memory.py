from typing import Dict, Any
import time
_store = {}

def get_session(request_id: str) -> Dict[str, Any]:
    return _store.get(request_id, {"created_at": time.time(), "messages": []})

def update_session(request_id: str, data: Dict[str, Any]) -> None:
    sess = _store.setdefault(request_id, {"created_at": time.time(), "messages": []})
    sess["messages"].append(data)

def get_user_profile(user_id: str) -> Dict[str, Any]:
    # Placeholder for persistent user profiles
    return {"user_id": user_id, "opt_in_location": False, "preferred_tone": "neutral", "community_priorities": []}
