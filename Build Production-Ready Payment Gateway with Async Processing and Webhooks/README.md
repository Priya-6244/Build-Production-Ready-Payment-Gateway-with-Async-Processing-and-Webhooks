
# Production Safe Async Payment Gateway

## Features
- FastAPI Payment API
- PostgreSQL Database (refunds, webhook_logs, idempotency_keys)
- Redis Queue
- Worker Service
- Webhook Delivery with HMAC
- Idempotency Protection
- Refund Processing
- SDK
- Dashboard + Checkout placeholders (with test IDs)

## Start
cp .env.example .env
docker-compose up --build -d

## Services
API: 8000
Dashboard: 3000
Checkout: 3001
Redis: 6379
Postgres: 5432
