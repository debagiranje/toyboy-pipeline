CREATE TABLE IF NOT EXISTS metrics (
    id SERIAL PRIMARY KEY,
    avg_speed FLOAT,
    congestion FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);