from typing import Dict, Any, List
from project.tools.tools import generate_report_template, summarize_text, check_safety

class Worker:
    def __init__(self):
        pass

    def execute(self, plan_payload: Dict[str, Any]) -> Dict[str, Any]:
        explanation = summarize_text(plan_payload["issue_summary"])
        actions = []
        category = plan_payload.get("category", "general")
        entities = plan_payload.get("entities", {})
        # Simple action generation based on slots
        slots = plan_payload.get("action_slots", ["document", "report", "connect"])
        for slot in slots:
            if slot == "report":
                template = generate_report_template(category, entities)
                actions.append({
                    "title": f"Report to local authority ({category})",
                    "steps": [
                        "Collect photos if safe to do so",
                        "Use the template to submit a report",
                        "Follow up if you don't receive confirmation"
                    ],
                    "estimated_time": "5-15 minutes",
                    "resources_needed": ["Phone or camera", "Location description"],
                    "contact_template": template,
                    "safety_note": "Do not put yourself in danger while collecting evidence."
                })
            elif slot == "document":
                actions.append({
                    "title": "Document the issue",
                    "steps": [
                        "Note the exact location (street & nearest landmark)",
                        "Take clear photos from a safe distance",
                        "Record dates/times and any hazards observed"
                    ],
                    "estimated_time": "5-10 minutes",
                    "resources_needed": ["Phone"],
                    "contact_template": None,
                    "safety_note": "Avoid confronting individuals or entering restricted areas."
                })
            elif slot == "connect":
                actions.append({
                    "title": "Connect with local community groups",
                    "steps": [
                        "Search for local neighborhood associations or volunteer groups",
                        "Share your documented evidence with them",
                        "Coordinate non-confrontational actions like cleanups"
                    ],
                    "estimated_time": "15-60 minutes",
                    "resources_needed": ["Internet access"],
                    "contact_template": None,
                    "safety_note": "Prefer organized group activities to solo interventions."
                })
        worker_output = {
            "explanation": explanation,
            "actions": actions,
            "report_templates": [a["contact_template"] for a in actions if a["contact_template"]],
            "citations": []
        }
        return worker_output
