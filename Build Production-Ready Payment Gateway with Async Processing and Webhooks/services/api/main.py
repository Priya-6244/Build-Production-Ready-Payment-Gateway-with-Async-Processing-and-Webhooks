
from fastapi import FastAPI, Header, HTTPException
import redis, os, json, psycopg2, hmac, hashlib

app = FastAPI()
r = redis.Redis.from_url(os.getenv("REDIS_URL"))
db = psycopg2.connect(os.getenv("DATABASE_URL"))
secret = os.getenv("HMAC_SECRET", "secret")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/payments")
def create_payment(data: dict, idempotency_key: str = Header(None)):
    cur = db.cursor()
    if idempotency_key:
        cur.execute("SELECT response FROM idempotency_keys WHERE idempotency_key=%s",(idempotency_key,))
        row = cur.fetchone()
        if row:
            return row[0]
    r.lpush("payments_queue", json.dumps(data))
    response = {"status":"queued"}
    if idempotency_key:
        cur.execute("INSERT INTO idempotency_keys(idempotency_key,response) VALUES(%s,%s)",
                    (idempotency_key,json.dumps(response)))
        db.commit()
    return response

@app.post("/refunds")
def refund(data: dict):
    cur = db.cursor()
    cur.execute("INSERT INTO refunds(payment_id,amount,status) VALUES(%s,%s,%s)",
                (data["payment_id"], data["amount"], "processed"))
    db.commit()
    return {"status":"refund_processed"}

@app.get("/jobs/status")
def job_status():
    return {"queue_length": r.llen("payments_queue")}
