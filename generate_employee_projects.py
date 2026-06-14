import psycopg2
import random

conn = psycopg2.connect(
    host="localhost",
    database="company_db",
    user="postgres",
    password="postgres123"
)

cur = conn.cursor()

roles = [
    "Developer",
    "Tester",
    "Analyst",
    "Manager",
    "Consultant"
]

count = 0

for emp_id in range(1, 10001):

    projects = random.sample(
        range(1, 501),
        random.randint(1, 5)
    )

    for proj_id in projects:

        cur.execute("""
            INSERT INTO employee_projects
            (
                employee_id,
                project_id,
                role,
                assigned_date
            )
            VALUES (%s,%s,%s,CURRENT_DATE)
        """,
        (
            emp_id,
            proj_id,
            random.choice(roles)
        ))

        count += 1

        if count % 5000 == 0:
            conn.commit()
            print(f"{count} assignments inserted")

conn.commit()

cur.close()
conn.close()

print(f"Inserted {count} assignments")