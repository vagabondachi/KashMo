from fastapi import FastAPI
app = FastAPI(title="KashMo API")

@app.get("/")
def home():
    return {"message": "Welcome to KashMo!"}

@app.get("/balance")
def get_balance(withdrawal: int = 0):
    start_balance = 1000
    deposit = 500
    total = start_balance + deposit
    remaining_balance = total - withdrawal

    if withdrawal < total or withdrawal <= 0:
        return {"message": "Sorry, we cant process your request, try again"} 
    else  :
        return {
        "start_balance": start_balance,
        "deposit": deposit,
        "total": total,
        "withdrawal": withdrawal,
        "remaining_balance": remaining_balance
    } 

             