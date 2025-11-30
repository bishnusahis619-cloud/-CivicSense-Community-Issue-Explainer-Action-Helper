from typing import Dict, Any
from project.tools.tools import classify_topic, extract_entities, check_safety

class Planner:
    def __init__(self):
        pass

    def plan(self, request_id: str, user_text: str, session_context: Dict[str, Any] = None) -> Dict[str, Any]:
        # Simple rule-based planner
        category_res = classify_topic(user_text)
        entities = extract_entities(user_text)
        safety = check_safety(user_text)
        urgency = "low"
        if "emergency" in user_text.lower() or "danger" in user_text.lower():
            urgency = "high"
        action_slots = ["report", "document", "connect"]
        if category_res["category"] == "uncertain":
            action_slots = ["document", "connect"]
        plan_payload = {
            "request_id": request_id,
            "issue_summary": category_res["summary"],
            "category": category_res["category"],
            "category_confidence": category_res["confidence"],
            "entities": entities,
            "urgency": urgency,
            "action_slots": action_slots,
            "policy_constraints": {"non_political": True, "no_illegal": True},
            "safety_flags": safety["flags"]
        }
        return plan_payload
