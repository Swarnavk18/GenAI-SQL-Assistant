from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from service import process_question
from db import get_connection

app = FastAPI()


class QuestionRequest(BaseModel):
    question: str
    history: List[dict] = []


@app.get("/")
def home():

    return {
        "message": "GenAI SQL System Running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    return process_question(
        request.question,
        request.history
    )


@app.get("/stats")
def get_stats():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT COUNT(*) AS total FROM employees"
    )
    employees = cur.fetchone()["total"]

    cur.execute(
        "SELECT COUNT(*) AS total FROM departments"
    )
    departments = cur.fetchone()["total"]

    cur.execute(
        "SELECT COUNT(*) AS total FROM projects"
    )
    projects = cur.fetchone()["total"]

    cur.execute(
        "SELECT COUNT(*) AS total FROM attendance"
    )
    attendance = cur.fetchone()["total"]

    cur.close()
    conn.close()

    return {
        "employees": employees,
        "departments": departments,
        "projects": projects,
        "attendance": attendance
    }