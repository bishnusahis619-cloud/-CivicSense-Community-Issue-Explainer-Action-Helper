import uuid, time
from typing import Dict, Any

def make_message(from_agent: str, to_agent: str, type_: str, payload: Dict[str, Any], reply_to: str = None) -> Dict[str, Any]:
    return {
        "message_id": str(uuid.uuid4()),
        "from": from_agent,
        "to": to_agent,
        "type": type_,
        "payload": payload,
        "timestamp": time.time(),
        "reply_to": reply_to
    }
