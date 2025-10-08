from fastapi import FastAPI, HTTPException
from agents.agent_a import run_agent_a
from agents.agent_b import run_agent_b
from utils.cost_guard import check_cost

app = FastAPI(title="LSS Mini-MVP")

@app.get("/health")
def health_check():
    return {"status": "ok", "agents": ["A", "B"], "daily_cost": 0}

@app.post("/execute_task/")
def execute_task(task: str, expense: float):
    #check limiaion cost 
    try:
        check_cost(expense)
    except HTTPException as e:
        raise e

    # Simple routing: if expense < 20 → Agent A, otherwise Agent B mock
    if expense < 20:
        result = run_agent_a(task)
    else:
        result = run_agent_b(task)

    return {"task": task, "result": result, "expense_used": expense}
