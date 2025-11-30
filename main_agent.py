from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.memory.session_memory import get_session, update_session, get_user_profile
from project.core.observability import log_event
from project.core.a2a_protocol import make_message

class MainAgent:
    def __init__(self):
        self.planner = Planner()
        self.worker = Worker()
        self.evaluator = Evaluator()

    def handle_message(self, user_text: str, user_id: str = None) -> dict:
        request_id = "req-1"
        session = get_session(request_id)
        log_event("request_received", {"request_id": request_id, "text": user_text})
        # Planner
        plan = self.planner.plan(request_id, user_text, session)
        msg_plan = make_message("planner", "worker", "plan", plan)
        log_event("planner_output", {"request_id": request_id, "plan": plan})
        # Worker
        worker_output = self.worker.execute(plan)
        msg_worker = make_message("worker", "evaluator", "execution", worker_output, reply_to=msg_plan["message_id"])
        log_event("worker_output", {"request_id": request_id, "worker_output": worker_output})
        # Evaluator
        evaluation = self.evaluator.evaluate(worker_output, user_text, session)
        msg_eval = make_message("evaluator", "frontend", "evaluation", evaluation, reply_to=msg_worker["message_id"])
        log_event("evaluator_output", {"request_id": request_id, "evaluation": evaluation})
        # Update session memory
        update_session(request_id, {"user_text": user_text, "plan": plan, "worker_output": worker_output, "evaluation": evaluation})
        response = {"response": evaluation.get("final_message", ""), "diagnostics": {"plan": plan, "evaluation": evaluation}}
        return response

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
