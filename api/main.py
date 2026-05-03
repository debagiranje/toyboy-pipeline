from fastapi import FastAPI
import psycopg2

app = FastAPI()

conn = psycopg2.connect(
    dbname="traffic",
    user="user",
    password="pass",
    host="localhost"
)

@app.get("/metrics/current")
def current():
    cur = conn.cursor()
    cur.execute("SELECT * FROM metrics ORDER BY created_at DESC LIMIT 1")
    return cur.fetchone()

@app.get("/metrics/history")
def history():
    cur = conn.cursor()
    cur.execute("SELECT * FROM metrics ORDER BY created_at DESC LIMIT 100")
    return cur.fetchall()