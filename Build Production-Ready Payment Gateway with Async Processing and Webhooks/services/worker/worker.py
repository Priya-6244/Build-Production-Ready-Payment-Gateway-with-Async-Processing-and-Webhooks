
import redis, os, json, time, requests, hmac, hashlib, psycopg2

r = redis.Redis.from_url(os.getenv("REDIS_URL"))
db = psycopg2.connect(os.getenv("DATABASE_URL"))
secret = os.getenv("HMAC_SECRET","secret")

def send_webhook(payload):
    url = "http://example.com/webhook"
    body = json.dumps(payload).encode()
    signature = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    headers = {"X-Signature": signature}
    try:
        requests.post(url, data=body, headers=headers, timeout=5)
        status = "sent"
    except:
        status = "failed"
    cur = db.cursor()
    cur.execute("INSERT INTO webhook_logs(url,payload,status) VALUES(%s,%s,%s)",
                (url,json.dumps(payload),status))
    db.commit()

while True:
    job = r.rpop("payments_queue")
    if job:
        payload = json.loads(job)
        time.sleep(2)
        send_webhook(payload)
    else:
        time.sleep(1)
