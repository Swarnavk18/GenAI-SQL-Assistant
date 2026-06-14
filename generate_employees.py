from faker import Faker
import random
import psycopg2

fake = Faker()

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="company_db",
    user="postgres",
    password="postgres123"
)

cur = conn.cursor()

print("Generating employees...")

for emp_id in range(1, 10001):

    first_name = fake.first_name()
    last_name = fake.last_name()

    gender = random.choice(["Male", "Female"])

    email = (
        f"{first_name.lower()}."
        f"{last_name.lower()}"
        f"{emp_id}@company.com"
    )

    phone = fake.phone_number()[:20]

    hire_date = fake.date_between(
        start_date="-10y",
        end_date="today"
    )

    salary = random.randint(30000, 200000)

    department_id = random.randint(1, 10)

    manager_id = (
        random.randint(1, emp_id - 1)
        if emp_id > 1
        else None
    )

    cur.execute("""
        INSERT INTO employees (
            employee_id,
            first_name,
            last_name,
            gender,
            email,
            phone,
            hire_date,
            salary,
            department_id,
            manager_id
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        emp_id,
        first_name,
        last_name,
        gender,
        email,
        phone,
        hire_date,
        salary,
        department_id,
        manager_id
    ))

    # Commit every 1000 rows
    if emp_id % 1000 == 0:
        conn.commit()
        print(f"{emp_id} employees inserted")

conn.commit()

cur.close()
conn.close()

print("Successfully inserted 10,000 employees!")