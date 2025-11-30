from fastapi import FastAPI, Request
from pydantic import BaseModel
from project.main_agent import MainAgent

app = FastAPI()
agent = MainAgent()

class IssueRequest(BaseModel):
    text: str

@app.post("/api/issue")
async def submit_issue(req: IssueRequest):
    res = agent.handle_message(req.text)
    return {"response": res["response"], "diagnostics": res["diagnostics"]}
