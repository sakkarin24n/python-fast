# FastAPI Async Thai App

ตัวอย่างโปรเจกต์ `FastAPI + SQLAlchemy 2.x + asyncpg + PostgreSQL`

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

สร้างฐานข้อมูล PostgreSQL ชื่อ `fastapi_async_thai_db` และ `fastapi_async_thai_test_db`

## Run

```bash
alembic upgrade head
uvicorn app.main:app --reload
```

## API Docs

- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

## Test

```bash
pytest
```

tests ใช้ PostgreSQL แบบ async ผ่าน `asyncpg` โดยค่าเริ่มต้น

ต้องตั้ง `TEST_DATABASE_URL=postgresql+asyncpg://...` ให้ชี้ไปที่ฐานข้อมูล test ที่แยกจากฐานข้อมูลหลัก

## Docker

```bash
docker compose up --build
```

service `db` จะสร้างทั้งฐานข้อมูล `fastapi_async_thai_db` และ `fastapi_async_thai_test_db` ให้ตั้งแต่เริ่มต้น

## Migrations

```bash
alembic upgrade head
alembic downgrade -1
```

## Main Features

- async FastAPI routes
- SQLAlchemy 2.x async session
- PostgreSQL via `asyncpg`
- JWT auth
- users, posts, comments resources
- async tests with dependency override
