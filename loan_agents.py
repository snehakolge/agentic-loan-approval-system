from dataclasses import dataclass
from typing import List, Dict
class CustomerClass:
  def __init__(
      self,
      customer_id,
      name,
      age,
      gender,
      marital_status,
      employment_type,
      employer_name,
      years_of_experience,
      monthly_income,
      monthly_expenses,
      savings,
      credit_score,
      has_previous_default,
      number_of_previous_defaults,
      existing_loans,
      existing_emi,
      city,
      state
      ):
    #Personal information
    self.customer_id=customer_id
    self.name=name
    self.age = age
    self.gender = gender
    self.marital_status = marital_status
    self.city = city
    self.state = state

    # ==========================
    # Employment Information
    # ==========================
    self.employment_type = employment_type
    self.employer_name = employer_name
    self.years_of_experience = years_of_experience

    # ==========================
    # Financial Information
    # ==========================
    self.monthly_income = monthly_income
    self.monthly_expenses = monthly_expenses
    self.savings = savings
    self.existing_emi = existing_emi
    self.existing_loans = existing_loans

    # ==========================
    # Credit Information
    # ==========================
    self.credit_score = credit_score
    self.has_previous_default = has_previous_default
    self.number_of_previous_defaults = number_of_previous_defaults
  def display_customer(self):

        print("=" * 60)
        print("CUSTOMER PROFILE")
        print("=" * 60)

        print(f"Customer ID              : {self.customer_id}")
        print(f"Name                     : {self.name}")
        print(f"Age                      : {self.age}")
        print(f"Gender                   : {self.gender}")
        print(f"Marital Status           : {self.marital_status}")
        print(f"City                     : {self.city}")
        print(f"State                    : {self.state}")

        print("\nEmployment Details")
        print("-" * 60)
        print(f"Employment Type          : {self.employment_type}")
        print(f"Employer                 : {self.employer_name}")
        print(f"Experience               : {self.years_of_experience} Years")

        print("\nFinancial Details")
        print("-" * 60)
        print(f"Monthly Income           : ₹{self.monthly_income:,.2f}")
        print(f"Monthly Expenses         : ₹{self.monthly_expenses:,.2f}")
        print(f"Savings                  : ₹{self.savings:,.2f}")
        print(f"Existing EMI             : ₹{self.existing_emi:,.2f}")
        print(f"Existing Loans           : {self.existing_loans}")

        print("\nCredit Profile")
        print("-" * 60)
        print(f"Credit Score             : {self.credit_score}")
        print(f"Previous Default         : {self.has_previous_default}")
        print(f"Number of Defaults       : {self.number_of_previous_defaults}")

        print("=" * 60)

        # ==========================================
# CELL 6 : LOAN APPLICATION CLASS
# ==========================================

class LoanApplication:

    def __init__(
        self,
        application_id,
        customer,
        loan_type,
        loan_purpose,
        property_value,
        down_payment,
        requested_loan_amount,
        requested_tenure,
        interest_rate,
        co_applicant
    ):

        # ==========================
        # Application Information
        # ==========================
        self.application_id = application_id
        self.customer = customer

        # ==========================
        # Customer Request
        # ==========================
        self.loan_type = loan_type
        self.loan_purpose = loan_purpose

        self.property_value = property_value
        self.down_payment = down_payment

        self.requested_loan_amount = requested_loan_amount
        self.requested_tenure = requested_tenure

        self.interest_rate = interest_rate
        self.co_applicant = co_applicant

        # ==========================
        # Eligibility Agent Output
        # ==========================
        self.approved_loan_amount = None
        self.approved_tenure = None

        # ==========================
        # Financial Calculations
        # ==========================
        self.loan_to_value = None
        self.emi = None
        self.total_emi = None
        self.debt_to_income_ratio = None

        # ==========================
        # Risk Assessment
        # ==========================
        self.risk_score = None
        self.risk_category = None

        # ==========================
        # Final Decision
        # ==========================
        self.loan_status = "Pending"
        self.remarks = ""

    def display_application(self):

        print("=" * 70)
        print("HOME LOAN APPLICATION")
        print("=" * 70)

        print(f"Application ID        : {self.application_id}")
        print(f"Customer ID           : {self.customer.customer_id}")
        print(f"Customer Name         : {self.customer.name}")

        print(f"Loan Type             : {self.loan_type}")
        print(f"Loan Purpose          : {self.loan_purpose}")

        print(f"Property Value        : ₹{self.property_value:,.2f}")
        print(f"Down Payment          : ₹{self.down_payment:,.2f}")

        print(f"Requested Loan Amount : ₹{self.requested_loan_amount:,.2f}")
        print(f"Requested Tenure      : {self.requested_tenure} Years")

        print(f"Interest Rate         : {self.interest_rate}%")
        print(f"Co Applicant          : {self.co_applicant}")

        print("-" * 70)

        print(f"Approved Loan Amount  : {self.approved_loan_amount}")
        print(f"Approved Tenure       : {self.approved_tenure}")

        print(f"Loan To Value         : {self.loan_to_value}")
        print(f"EMI                   : {self.emi}")
        print(f"Total EMI             : {self.total_emi}")
        print(f"Debt To Income Ratio  : {self.debt_to_income_ratio}")

        print("-" * 70)

        print(f"Risk Score            : {self.risk_score}")
        print(f"Risk Category         : {self.risk_category}")

        print("-" * 70)

        print(f"Loan Status           : {self.loan_status}")
        print(f"Remarks               : {self.remarks}")

        print("=" * 70)

 # ==========================================
# ELIGIBILITY AGENT
# ==========================================

class EligibilityAgent:

    def __init__(self):

        self.retirement_age = 60
        self.max_bank_tenure = 30
        self.max_dti = 0.40
        self.maximum_ltv = 0.80

    # -------------------------
    # Tenure Calculation
    # -------------------------

    def calculate_tenure(self, age):

        tenure = self.retirement_age - age

        tenure = min(tenure, self.max_bank_tenure)

        return tenure

    # -------------------------
    # EMI Calculation
    # -------------------------

    def calculate_emi(
        self,
        loan_amount,
        interest_rate,
        tenure
    ):

        monthly_rate = interest_rate / (12 * 100)

        months = tenure * 12

        emi = (
            loan_amount
            * monthly_rate
            * (1 + monthly_rate) ** months
        ) / (
            (1 + monthly_rate) ** months - 1
        )

        return round(emi, 2)

    # -------------------------
    # Maximum Eligible Loan
    # -------------------------

    def calculate_maximum_loan(
        self,
        customer
    ):

        maximum_allowed_emi = (
            customer.monthly_income * self.max_dti
        ) - customer.existing_emi

        if maximum_allowed_emi < 0:
            maximum_allowed_emi = 0

        maximum_loan = maximum_allowed_emi * 200

        return round(maximum_loan, 2)

    # -------------------------
    # Debt To Income Ratio
    # -------------------------

    def calculate_dti(
        self,
        customer,
        emi
    ):

        total_emi = customer.existing_emi + emi

        dti = total_emi / customer.monthly_income

        return round(dti, 2)

    # -------------------------
    # Loan To Value Ratio
    # -------------------------

    def calculate_ltv(
        self,
        loan_amount,
        property_value
    ):

        ltv = loan_amount / property_value

        return round(ltv, 2)

    # -------------------------
    # Complete Eligibility Evaluation
    # -------------------------

    def evaluate(
        self,
        customer,
        loan_application
    ):

        approved_tenure = self.calculate_tenure(customer.age)

        approved_loan = self.calculate_maximum_loan(customer)

        approved_loan = min(
            approved_loan,
            loan_application.requested_loan_amount
        )

        emi = self.calculate_emi(
            approved_loan,
            loan_application.interest_rate,
            approved_tenure
        )

        dti = self.calculate_dti(
            customer,
            emi
        )

        ltv = self.calculate_ltv(
            approved_loan,
            loan_application.property_value
        )

        loan_application.approved_tenure = approved_tenure
        loan_application.approved_loan_amount = approved_loan

        loan_application.emi = emi
        loan_application.total_emi = customer.existing_emi + emi

        loan_application.debt_to_income_ratio = dti
        loan_application.loan_to_value = ltv

        return loan_application


eligibility_agent = EligibilityAgent()

    # ==========================================
# RISK AGENT
# ==========================================

class RiskAgent:

    def __init__(self):

        # ==========================
        # Bank Policies
        # ==========================

        self.min_credit_score = 650
        self.maximum_previous_defaults = 0
        self.max_dti = 0.40
        self.max_ltv = 0.85

    # ==========================
    # Evaluate Risk
    # ==========================

    def evaluate(self, loan_application, customer):

        risk_score = 0
        reasons = []

        # --------------------------
        # Previous Defaults
        # --------------------------

        if customer.has_previous_default:

            risk_score += 40
            reasons.append("Customer has previous loan default.")

        # --------------------------
        # Credit Score
        # --------------------------

        if customer.credit_score < self.min_credit_score:

            risk_score += 30
            reasons.append(
                f"Credit score ({customer.credit_score}) is below minimum required ({self.min_credit_score})."
            )

        # --------------------------
        # Debt To Income Ratio
        # --------------------------

        if loan_application.debt_to_income_ratio > self.max_dti:

            risk_score += 20
            reasons.append(
                f"Debt-to-Income Ratio ({loan_application.debt_to_income_ratio:.2f}) exceeds allowed limit ({self.max_dti:.2f})."
            )

        # --------------------------
        # Loan To Value Ratio
        # --------------------------

        if loan_application.loan_to_value > self.max_ltv:

            risk_score += 10
            reasons.append(
                f"Loan-to-Value Ratio ({loan_application.loan_to_value:.2f}) exceeds allowed limit ({self.max_ltv:.2f})."
            )

        # --------------------------
        # Final Risk Category
        # --------------------------

        if risk_score >= 70:
            risk_category = "HIGH RISK"

        elif risk_score >= 40:
            risk_category = "MEDIUM RISK"

        else:
            risk_category = "LOW RISK"

        return {
            "risk_score": risk_score,
            "risk_category": risk_category,
            "reasons": reasons
        }
    
class DecisionAgent:

    def __init__(self):
        self.min_credit_score = 650

    def evaluate(self, customer, risk_result):

        decision = ""
        reasons = []

        risk_score = risk_result["risk_score"]

        # Priority 1: Credit score rejection
        if customer.credit_score < self.min_credit_score:
            decision = "REJECTED"
            reasons.append(
                f"Credit Score ({customer.credit_score}) is below minimum required ({self.min_credit_score})."
            )

        # Priority 2: Risk Score
        else:
            if risk_score <= 30:
                decision = "APPROVED"
                reasons.append("Overall risk score is within approval limit.")

            elif risk_score <= 60:
                decision = "MANUAL REVIEW"
                reasons.append("Moderate risk detected. Manual underwriting required.")

            else:
                decision = "REJECTED"
                reasons.append("Risk score exceeds bank approval policy.")

        return {
            "decision": decision,
            "reasons": reasons
        }


decision_agent = DecisionAgent()


class LoanReviewAgent:

    def review(self, state):

        print("Loan sent for Manual Review")

        state["review_result"] = {
            "status": "MANUAL REVIEW COMPLETED"
        }

        return state


loan_review_agent = LoanReviewAgent()


# ==========================================
# # ==========================================
# AGENT OBJECTS
# ==========================================

eligibility_agent = EligibilityAgent()

risk_agent = RiskAgent()

decision_agent = DecisionAgent()

loan_review_agent = LoanReviewAgent()


# ==========================================
# ELIGIBILITY NODE
# ==========================================

def eligibility_node(state):

    customer = state["customer"]

    loan_application = state["loan_application"]

    loan_application = eligibility_agent.evaluate(
        customer,
        loan_application
    )

    state["loan_application"] = loan_application

    return state


# ==========================================
# RISK NODE
# ==========================================

def risk_node(state):

    customer = state["customer"]

    loan_application = state["loan_application"]

    risk_result = risk_agent.evaluate(
        loan_application,
        customer
    )

    state["risk_result"] = risk_result

    return state


# ==========================================
# DECISION NODE
# ==========================================

def decision_node(state):

    customer = state["customer"]

    risk_result = state["risk_result"]

    decision_result = decision_agent.evaluate(
        customer,
        risk_result
    )

    state["decision_result"] = decision_result

    return state


# ==========================================
# MANUAL REVIEW NODE
# ==========================================

def loan_review_node(state):

    return loan_review_agent.review(state)


# ==========================================
# CONDITIONAL ROUTER
# ==========================================

def route_after_risk(state):

    risk_score = state["risk_result"]["risk_score"]

    if risk_score > 60:
        return "LoanReview"

    return "Decision"