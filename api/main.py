import os
import psycopg2
import time
from fastapi import FastAPI, Request
from fastapi.responses import Response
from prometheus_client import Counter, Histogram, generate_latest

app = FastAPI()

# ---------------- METRICS ----------------

api_requests = Counter(
    "api_requests_total",
    "Total API requests"
)

http_requests = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["endpoint"]
)

http_latency = Histogram(
    "http_request_latency_seconds",
    "Request latency"
)

http_errors = Counter(
    "http_errors_total",
    "HTTP errors"
)

# ---------------- MIDDLEWARE ----------------

@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start = time.time()
    endpoint = request.url.path

    api_requests.inc()
    http_requests.labels(endpoint=endpoint).inc()

    try:
        response = await call_next(request)
        return response
    except Exception:
        http_errors.inc()
        raise
    finally:
        http_latency.observe(time.time() - start)

# ---------------- PROMETHEUS ENDPOINT ----------------

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

# ---------------- DB CONFIG ----------------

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

# ---------------- API ----------------

@app.get("/metrics/current")
def current():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, avg_speed, congestion, created_at
        FROM metrics
        ORDER BY created_at DESC
        LIMIT 1
    """)

    row = cur.fetchone()

    cur.close()
    conn.close()

    return {"data": row}


@app.get("/metrics/history")
def history():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, avg_speed, congestion, created_at
        FROM metrics
        ORDER BY created_at DESC
        LIMIT 100
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return {"data": rows}