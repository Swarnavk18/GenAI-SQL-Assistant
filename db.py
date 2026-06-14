import psycopg2
from psycopg2.extras import RealDictCursor

def get_connection():

    return psycopg2.connect(
        host="localhost",
        database="company_db",
        user="postgres",
        password="postgres123",
        cursor_factory=RealDictCursor
    )