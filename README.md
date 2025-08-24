# DRF SOLID Demo (Django REST + Celery + Redis + RabbitMQ)

Educational project to showcase **OOP/SOLID**, **async processing with Celery**, **Redis caching**,
**RabbitMQ broker**, simple **algorithmic endpoints** (Fibonacci / Palindrome / Sort), and **CI** via GitHub Actions.

## Run (Docker Compose)
```bash
docker compose up --build
# Web: http://localhost:8000
# RabbitMQ UI: http://localhost:15672 (guest/guest)
# Redis: localhost:6379
```

## API
- `GET /api/v1/algos/fibonacci?n=35&mode=sync|async`
- `GET /api/v1/algos/fibonacci/status/<task_id>`
- `POST /api/v1/algos/palindrome`   JSON: { "text": "Madam" }
- `GET /api/v1/algos/sort?numbers=3,1,2`

## OOP & SOLID
- **Strategy pattern** in `algos/services/algorithms.py` (Fibonacci/Palindrome/Sort implement same interface).
- **SRP**: each class has one responsibility.
- **OCP**: add new algorithms without modifying existing ones.
- **LSP**: any algorithm can replace another via the shared protocol.
- **ISP**: small, focused interfaces (Protocol).
- **DIP**: views depend on abstraction (Algorithm), not concrete implementations.

## RabbitMQ vs Kafka (quick)
- **RabbitMQ**: message broker, ACKs, routing (exchanges/queues), task queues, per-message semantics.
- **Kafka**: distributed log/stream platform, partitions/offsets, replay, high-throughput event streaming, consumer groups.
This demo uses **RabbitMQ** via **Celery** for background jobs.

## CI
`.github/workflows/ci.yml` runs pytest on every push/PR.

## Notes
- Default DB is sqlite for simplicity.
- Switch brokers/backends via env vars (see docker-compose.yml).
```
CELERY_BROKER_URL=amqp://guest:guest@rabbit:5672//
CELERY_RESULT_BACKEND=redis://redis:6379/1
```
