import os
import psycopg2
from fastapi import FastAPI

app = FastAPI()

db_host = os.getenv("POSTGRES_HOST", "postgres")
db_port = os.getenv("POSTGRES_PORT", "5432")
db_name = os.getenv("POSTGRES_DB", "traffic")
db_user = os.getenv("POSTGRES_USER", "user")
db_password = os.getenv("POSTGRES_PASSWORD", "pass")

def get_conn():
    return psycopg2.connect(
        host=db_host,
        port=db_port,
        dbname=db_name,
        user=db_user,
        password=db_password
    )

@app.get("/metrics/current")
def current():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, avg_speed, congestion, created_at FROM metrics ORDER BY created_at DESC LIMIT 1")
    row = cur.fetchone()
    cur.close()
    conn.close()
    return {"data": row}

@app.get("/metrics/history")
def history():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, avg_speed, congestion, created_at FROM metrics ORDER BY created_at DESC LIMIT 100")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {"data": rows}