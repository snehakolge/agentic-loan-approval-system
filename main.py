from fastapi import FastAPI
from pydantic import BaseModel

from graph import graph
from models import Customer, LoanApplication

app = FastAPI(title="Agentic Loan Approval System")


class LoanRequest(BaseModel):
    customer_name: str
    age: int
    monthly_income: float
    credit_score: int
    existing_emi: float
    has_previous_default: bool

    requested_loan_amount: float
    property_value: float
    interest_rate: float


@app.get("/")
def home():
    return {"message": "Agentic Loan Approval API Running"}


@app.post("/loan")
def apply_loan(request: LoanRequest):

    customer = Customer(
        customer_name=request.customer_name,
        age=request.age,
        monthly_income=request.monthly_income,
        credit_score=request.credit_score,
        existing_emi=request.existing_emi,
        has_previous_default=request.has_previous_default,
    )

    loan_application = LoanApplication(
        requested_loan_amount=request.requested_loan_amount,
        property_value=request.property_value,
        interest_rate=request.interest_rate,
    )

    state = {
        "customer": customer,
        "loan_application": loan_application,
        "eligibility_result": {},
        "risk_result": {},
        "decision_result": {},
        "review_result": {},
    }

    result = graph.invoke(state)

    return {
        "decision": result["decision_result"],
        "risk": result["risk_result"],
        "review": result["review_result"],
        "loan": vars(result["loan_application"]),
    }