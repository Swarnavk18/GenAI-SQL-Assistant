from llm import generate
from utils import clean_sql


def correct_sql(
    original_sql,
    error_message,
    schema
):

    prompt = f"""
You are a PostgreSQL expert.

Database Schema:
{schema}

SQL Query:
{original_sql}

Error:
{error_message}

Fix the SQL query.

Rules:
1. Return ONLY SQL.
2. PostgreSQL syntax only.
3. Do not explain.
"""

    response = generate(prompt)

    return clean_sql(response)