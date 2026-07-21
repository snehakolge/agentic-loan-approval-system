from dataclasses import dataclass


@dataclass
class Customer:
    customer_name: str
    age: int
    monthly_income: float
    credit_score: int
    existing_emi: float
    has_previous_default: bool


@dataclass
class LoanApplication:
    requested_loan_amount: float
    property_value: float
    interest_rate: float

    approved_loan_amount: float = 0
    approved_tenure: int = 0

    emi: float = 0
    total_emi: float = 0

    debt_to_income_ratio: float = 0

    loan_to_value: float = 0