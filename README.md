# DRF SOLID (Django REST + Celery + Redis + RabbitMQ)

An educational project to demonstrate **OOP/SOLID principles**, **asynchronous task processing with Celery**,  
**Redis caching**, **RabbitMQ broker**, simple **algorithmic endpoints** (Fibonacci / Palindrome / Sort), and **CI** with GitHub Actions.

---

## 🚀 Run with Docker Compose

```bash
docker compose up --build
# Django API: http://localhost:8000
# RabbitMQ UI: http://localhost:15672 (guest/guest)
# Redis: localhost:6379
```

---

## 💻 Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run Django server
python manage.py runserver

# Start Celery worker (Windows requires solo/threads pool)
celery -A drf_solid.celery worker -l info -P solo
# or: celery -A drf_solid.celery worker -l info -P threads --concurrency 8
```

---

## 🔗 API Endpoints

- `GET /api/v1/algos/fibonacci?n=35&mode=sync|async`
- `GET /api/v1/algos/fibonacci/status/<task_id>`
- `POST /api/v1/algos/palindrome` → JSON: `{ "text": "Madam" }`
- `GET /api/v1/algos/sort?numbers=3,1,2`

### Example usage (cURL)

```bash
curl "http://localhost:8000/api/v1/algos/fibonacci?n=10&mode=sync"
curl "http://localhost:8000/api/v1/algos/fibonacci?n=35&mode=async"
curl "http://localhost:8000/api/v1/algos/fibonacci/status/<task_id>"
```

---

## 🧩 OOP & SOLID Principles

- **Strategy pattern**: implemented in `algos/services/algorithms.py` (Fibonacci/Palindrome/Sort share a common interface).
- **SRP (Single Responsibility Principle)**: each class has one responsibility.
- **OCP (Open/Closed Principle)**: add new algorithms without modifying existing ones.
- **LSP (Liskov Substitution Principle)**: any algorithm can replace another via the shared protocol.
- **ISP (Interface Segregation Principle)**: small, focused interfaces (Protocol).
- **DIP (Dependency Inversion Principle)**: views depend on abstraction (Algorithm), not concrete implementations.

---

## 📬 Why RabbitMQ here?

This demo uses **RabbitMQ** (via **Celery**) as a reliable task queue:
- Durable queues, acknowledgements, retries/backoff
- Simple routing with exchanges → queues
- Great fit for background jobs (send email, process data, run algorithms)
- Easy local setup with Docker (`rabbitmq:3-management` image + UI)

---

## ⚙️ Technologies

- Django REST Framework  
- Celery  
- RabbitMQ  
- Redis  
- Docker Compose  
- Pytest + GitHub Actions CI  

---

## 🔄 CI/CD

GitHub Actions workflow (`.github/workflows/ci.yml`) runs **pytest** automatically on every push or pull request.

---

## 🗄️ Architecture (Simplified)

```
Client → Django API → Celery → RabbitMQ Queue → Worker → Redis (Result/Cache)
```

---

## 📝 Notes

- Default database is **SQLite** for simplicity.  
- Switch brokers/backends using environment variables (see `docker-compose.yml`):

```bash
CELERY_BROKER_URL=amqp://guest:guest@rabbit:5672//
CELERY_RESULT_BACKEND=redis://redis:6379/1
```

---

## 📜 License

MIT
