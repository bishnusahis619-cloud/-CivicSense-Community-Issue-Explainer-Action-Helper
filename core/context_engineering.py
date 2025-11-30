PLANNER_PROMPT = \"\"\"You are the Planner agent for CivicSense.
Input: free-text user description of a community issue.
Output: JSON with fields {issue_summary, category, confidence, entities, urgency, action_slots, policy_constraints}.
\"\"\"

WORKER_PROMPT = \"\"\"You are the Worker agent.
Input: plan payload from Planner.
Output: JSON with fields {explanation, actions[], report_templates[]}.
\"\"\"

EVALUATOR_PROMPT = \"\"\"You are the Evaluator agent.
Input: worker output + original user text.
Output: JSON with fields {approved_actions, action_scores, rejections, final_message}.
\"\"\"
