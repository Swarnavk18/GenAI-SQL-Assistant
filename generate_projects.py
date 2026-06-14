import psycopg2
import random
from datetime import date

conn = psycopg2.connect(
    host="localhost",
    database="company_db",
    user="postgres",
    password="postgres123"
)

cur = conn.cursor()

for project_id in range(1, 501):

    project_name = f"Project_{project_id}"

    department_id = random.randint(1, 10)

    cur.execute("""
        INSERT INTO projects
        (
            project_id,
            project_name,
            start_date,
            end_date,
            department_id
        )
        VALUES (%s,%s,%s,%s,%s)
    """,
    (
        project_id,
        project_name,
        date(2024,1,1),
        date(2026,12,31),
        department_id
    ))

conn.commit()

cur.close()
conn.close()

print("500 Projects Inserted")