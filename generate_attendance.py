import psycopg2
import random
from datetime import date, timedelta

conn = psycopg2.connect(
    host="localhost",
    database="company_db",
    user="postgres",
    password="postgres123"
)

cur = conn.cursor()

attendance_id = 1

for emp_id in range(1,10001):

    for day in range(30):

        attendance_date = (
            date.today() -
            timedelta(days=day)
        )

        status = random.choices(
            ["Present","Absent","WFH","Leave"],
            weights=[80,5,10,5]
        )[0]

        cur.execute("""
            INSERT INTO attendance
            (
                attendance_id,
                employee_id,
                attendance_date,
                status
            )
            VALUES (%s,%s,%s,%s)
        """,
        (
            attendance_id,
            emp_id,
            attendance_date,
            status
        ))

        attendance_id += 1

    if emp_id % 1000 == 0:
        conn.commit()
        print(f"{emp_id} employees processed")

conn.commit()

cur.close()
conn.close()

print("Attendance Inserted")