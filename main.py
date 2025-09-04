from fastapi import FastAPI
from typing import List
from pydantic import BaseModel

# FastAPI app banaya
app = FastAPI()

# -------------------------------
# Models (Response ka structure)
# -------------------------------

class State(BaseModel):
    id: int
    name: str

class Commission(BaseModel):
    id: int
    name: str

class Case(BaseModel):
    case_number: str
    case_stage: str
    filing_date: str
    complainant: str
    complainant_advocate: str
    respondent: str
    respondent_advocate: str
    document_link: str

# -------------------------------
# Root Endpoint
# -------------------------------

@app.get("/")
def root():
    return {"message": "Lexi Assessment API Running Successfully ✅"}

# -------------------------------
# Hello Endpoint (Demo)
# -------------------------------

@app.get("/hello")
def hello():
    return {"message": "Hello World"}

# -------------------------------
# States Endpoint (Dummy Data)
# -------------------------------

@app.get("/states", response_model=List[State])
def get_states():
    return [
        {"id": 1, "name": "KARNATAKA"},
        {"id": 2, "name": "DELHI"},
        {"id": 3, "name": "MAHARASHTRA"}
    ]

# -------------------------------
# Commissions Endpoint (Dummy Data)
# -------------------------------

@app.get("/commissions/{state_id}", response_model=List[Commission])
def get_commissions(state_id: int):
    if state_id == 1:
        return [
            {"id": 101, "name": "Bangalore 1st & Rural Additional"},
            {"id": 102, "name": "Mysore DCDRC"}
        ]
    elif state_id == 2:
        return [
            {"id": 201, "name": "Delhi DCDRC"}
        ]
    elif state_id == 3:
        return [
            {"id": 301, "name": "Mumbai DCDRC"}
        ]
    else:
        return []

# -------------------------------
# Cases Endpoint (By Complainant)
# -------------------------------

@app.get("/cases/by-complainant", response_model=List[Case])
def get_cases_by_complainant(state: str, commission: str, search_value: str):
    return [
        {
            "case_number": "123/2025",
            "case_stage": "Hearing",
            "filing_date": "2025-02-01",
            "complainant": search_value,
            "complainant_advocate": "Adv. Reddy",
            "respondent": "XYZ Ltd.",
            "respondent_advocate": "Adv. Mehta",
            "document_link": "https://e-jagriti.gov.in/.../case123"
        }
    ]

# -------------------------------
# Cases Endpoint (By Respondent)
# -------------------------------

@app.get("/cases/by-respondent", response_model=List[Case])
def get_cases_by_respondent(state: str, commission: str, search_value: str):
    return [
        {
            "case_number": "456/2025",
            "case_stage": "Order Reserved",
            "filing_date": "2025-01-15",
            "complainant": "John Doe",
            "complainant_advocate": "Adv. Singh",
            "respondent": search_value,
            "respondent_advocate": "Adv. Sharma",
            "document_link": "https://e-jagriti.gov.in/.../case456"
        }
    ] 