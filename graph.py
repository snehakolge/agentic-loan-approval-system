print("Graph.py Started")
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from loan_agents import (
    eligibility_node,
    risk_node,
    decision_node,
    loan_review_node,
    route_after_risk
)

class LoanState(TypedDict):
    customer: object
    loan_application: object
    eligibility_result: dict
    risk_result: dict
    decision_result: dict
    review_result: dict

    

# ==========================
# BUILD GRAPH
# ==========================

builder = StateGraph(LoanState)

# ==========================
# ADD NODES
# ==========================

builder.add_node("Eligibility", eligibility_node)
builder.add_node("Risk", risk_node)
builder.add_node("Decision", decision_node)
builder.add_node("LoanReview", loan_review_node)

# ==========================
# NORMAL EDGES
# ==========================

builder.add_edge(START, "Eligibility")
builder.add_edge("Eligibility", "Risk")

# ==========================
# CONDITIONAL EDGE
# ==========================

builder.add_conditional_edges(
    "Risk",
    route_after_risk,
    {
        "LoanReview": "LoanReview",
        "Decision": "Decision",
    },
)

# ==========================
# FINAL EDGES
# ==========================

builder.add_edge("LoanReview", "Decision")
builder.add_edge("Decision", END)

# ==========================
# COMPILE
# ==========================

graph = builder.compile()

print("Loan Agent Graph Built Successfully!")