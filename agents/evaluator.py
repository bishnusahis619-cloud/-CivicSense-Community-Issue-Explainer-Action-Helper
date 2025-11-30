from typing import Dict, Any, List
from project.tools.tools import check_safety

class Evaluator:
    def __init__(self):
        pass

    def evaluate(self, worker_output: Dict[str, Any], original_text: str, session_context: Dict[str, Any] = None) -> Dict[str, Any]:
        approved = []
        rejections = []
        action_scores = []
        for action in worker_output.get("actions", []):
            safety = check_safety(action.get("title","") + " " + " ".join(action.get("steps",[])))
            reason = None
            score = {"safety": 1.0, "neutrality": 1.0, "feasibility": 1.0, "impact": 0.5}
            if safety["flags"]:
                reason = {"reason": "unsafe_or_pii", "flags": safety["flags"]}
                rejections.append({"action": action, "reason": reason})
                score["safety"] = 0.0
            else:
                approved.append(action)
            action_scores.append({"action_title": action.get("title"), "score": score, "rejection_reason": reason})
        final_message = worker_output.get("explanation", "") + "\\n\\nRecommended actions:\\n"
        for a in approved:
            final_message += f"- {a['title']}: {', '.join(a['steps'][:2])}...\\n"
        if not approved:
            final_message += "No safe actions could be determined. Please provide more details or contact local non-emergency services."
        evaluation = {
            "approved_actions": approved,
            "action_scores": action_scores,
            "rejections": rejections,
            "final_message": final_message
        }
        return evaluation
