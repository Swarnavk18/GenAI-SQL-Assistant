def is_database_question(question):

    question = question.lower()

    keywords = [
        "employee",
        "employees",
        "department",
        "departments",
        "salary",
        "attendance",
        "attendence",
        "project",
        "projects",
        "manager",
        "budget",
        "hire",
        "hired",
        "department_id",
        "employee_id",

        "it",
        "hr",
        "finance",
        "marketing",
        "sales",
        "operations",
        "engineering",
        "legal",
        "research",
        "support"
    ]

    return any(
        keyword in question
        for keyword in keywords
    )