# GenAI SQL Assistant

AI-powered Natural Language to SQL Assistant using:

- PostgreSQL
- FastAPI
- Streamlit
- Ollama
- Qwen2.5

## Features

- Natural Language → SQL
- SQL Safety Validation
- SQL Auto-Correction
- Query Logging
- Dashboard Analytics
- Conversation History
- Local LLM using Ollama

## Database

Tables:

- employees
- departments
- projects
- employee_projects
- attendance

## Run FastAPI

```bash
python -m uvicorn api:app --reload
```

## Run Streamlit

```bash
python -m streamlit run streamlit_app.py
```

## Example Questions

- How many employees are there?
- Which department has highest budget?
- Top 5 highest paid employees.
- Average salary in IT department.