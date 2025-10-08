from fastapi import HTTPException

DAILY_CAP = 35.0
current_day_cost = 0.0

def check_cost(expense_amount: float):
    global current_day_cost
    if current_day_cost + expense_amount > DAILY_CAP:
        raise HTTPException(status_code=403, detail="Daily cost limit exceeded!")
    current_day_cost += expense_amount
    return True
