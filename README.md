# Agentic Loan Approval System

## Overview

An AI-powered multi-agent Loan Origination System (LOS) built using FastAPI and LangGraph.

The system evaluates loan applications using multiple agents that simulate a banking workflow.

## Features

- Eligibility Agent
- Risk Assessment Agent
- Decision Agent
- Manual Review Agent
- FastAPI REST API
- LangGraph Workflow
- Swagger Documentation

## Tech Stack

- Python
- FastAPI
- LangGraph
- Pydantic

## API

Run locally:

```bash
uvicorn main:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

## Sample Workflow

Customer
→ Eligibility Agent
→ Risk Agent
→ Manual Review (if required)
→ Decision Agent
→ Final Loan Recommendation

## Future Enhancements

- KYC Verification Agent
- Fraud Detection Agent
- Credit Bureau Agent
- SHAP Explainability
- ML-based Risk Scoring
- Docker Deployments