# FastAPI Async + asyncpg + SQLAlchemy 2.x ภาษาไทยแบบละเอียดทีละขั้น

เอกสารนี้เป็นคู่มือ FastAPI สาย async โดยเฉพาะ

ไม่ปนกับ SQLAlchemy แบบ sync

ไม่ปนกับ driver แบบ `psycopg2`

โฟกัสเฉพาะ stack นี้

- FastAPI
- PostgreSQL
- asyncpg
- SQLAlchemy 2.x
- AsyncSession
- pytest แบบ async

คู่มือนี้ออกแบบให้ใช้ร่วมกับโค้ดตัวอย่างในโฟลเดอร์ `app/` และ `tests/`

ดังนั้นคุณจะไม่ได้อ่านแค่แนวคิด

แต่จะเห็นโครงสร้างโปรเจกต์ที่ใช้งานได้จริง

## สารบัญ

### ส่วนนำ

- [วิธีใช้เอกสารนี้](#วิธีใช้เอกสารนี้)
- [สิ่งที่คุณจะได้จากเอกสารนี้](#สิ่งที่คุณจะได้จากเอกสารนี้)
- [ทำไมต้องแยก async guide ออกจาก sync guide](#ทำไมต้องแยก-async-guide-ออกจาก-sync-guide)
- [ภาพรวมโปรเจกต์ตัวอย่าง](#ภาพรวมโปรเจกต์ตัวอย่าง)

### บทที่ 1 ถึง 15

- [บทที่ 1 FastAPI Async คืออะไร](#บทที่-1-fastapi-async-คืออะไร)
- [บทที่ 2 asyncpg คืออะไร](#บทที่-2-asyncpg-คืออะไร)
- [บทที่ 3 SQLAlchemy 2.x async stack ทำงานอย่างไร](#บทที่-3-sqlalchemy-2x-async-stack-ทำงานอย่างไร)
- [บทที่ 4 เตรียมเครื่องมือ](#บทที่-4-เตรียมเครื่องมือ)
- [บทที่ 5 สร้างโปรเจกต์และติดตั้ง dependency](#บทที่-5-สร้างโปรเจกต์และติดตั้ง-dependency)
- [บทที่ 6 โครงสร้างโฟลเดอร์ที่เราจะใช้](#บทที่-6-โครงสร้างโฟลเดอร์ที่เราจะใช้)
- [บทที่ 7 ตั้งค่า environment variables](#บทที่-7-ตั้งค่า-environment-variables)
- [บทที่ 8 ตั้งค่า Settings ด้วย pydantic-settings](#บทที่-8-ตั้งค่า-settings-ด้วย-pydantic-settings)
- [บทที่ 9 สร้าง async engine](#บทที่-9-สร้าง-async-engine)
- [บทที่ 10 สร้าง AsyncSessionLocal](#บทที่-10-สร้าง-asyncsessionlocal)
- [บทที่ 11 สร้าง Declarative Base](#บทที่-11-สร้าง-declarative-base)
- [บทที่ 12 สร้าง model users](#บทที่-12-สร้าง-model-users)
- [บทที่ 13 สร้าง model posts](#บทที่-13-สร้าง-model-posts)
- [บทที่ 14 สร้าง model comments](#บทที่-14-สร้าง-model-comments)
- [บทที่ 15 init_db และ lifespan](#บทที่-15-init_db-และ-lifespan)

### บทที่ 16 ถึง 30

- [บทที่ 16 สร้าง schema user](#บทที่-16-สร้าง-schema-user)
- [บทที่ 17 สร้าง schema post](#บทที่-17-สร้าง-schema-post)
- [บทที่ 18 สร้าง schema comment](#บทที่-18-สร้าง-schema-comment)
- [บทที่ 19 ทำไม schema กับ model ต้องแยกกัน](#บทที่-19-ทำไม-schema-กับ-model-ต้องแยกกัน)
- [บทที่ 20 dependency get_db_session แบบ async](#บทที่-20-dependency-get_db_session-แบบ-async)
- [บทที่ 21 OAuth2PasswordBearer และ token flow](#บทที่-21-oauth2passwordbearer-และ-token-flow)
- [บทที่ 22 hash password และ verify password](#บทที่-22-hash-password-และ-verify-password)
- [บทที่ 23 create_access_token](#บทที่-23-create_access_token)
- [บทที่ 24 get_current_user](#บทที่-24-get_current_user)
- [บทที่ 25 require_admin](#บทที่-25-require_admin)
- [บทที่ 26 CRUD layer สำหรับ users](#บทที่-26-crud-layer-สำหรับ-users)
- [บทที่ 27 CRUD layer สำหรับ posts](#บทที่-27-crud-layer-สำหรับ-posts)
- [บทที่ 28 CRUD layer สำหรับ comments](#บทที่-28-crud-layer-สำหรับ-comments)
- [บทที่ 29 service layer สำหรับ users และ auth](#บทที่-29-service-layer-สำหรับ-users-และ-auth)
- [บทที่ 30 service layer สำหรับ posts และ comments](#บทที่-30-service-layer-สำหรับ-posts-และ-comments)

### บทที่ 31 ถึง 45

- [บทที่ 31 router auth](#บทที่-31-router-auth)
- [บทที่ 32 router users](#บทที่-32-router-users)
- [บทที่ 33 router posts](#บทที่-33-router-posts)
- [บทที่ 34 router comments](#บทที่-34-router-comments)
- [บทที่ 35 router health](#บทที่-35-router-health)
- [บทที่ 36 main.py และ include_router](#บทที่-36-mainpy-และ-include_router)
- [บทที่ 37 รันแอปด้วย uvicorn](#บทที่-37-รันแอปด้วย-uvicorn)
- [บทที่ 38 ทดลองผ่าน docs](#บทที่-38-ทดลองผ่าน-docs)
- [บทที่ 39 GET, POST, PUT, PATCH, DELETE ในโปรเจกต์นี้](#บทที่-39-get-post-put-patch-delete-ในโปรเจกต์นี้)
- [บทที่ 40 pagination owner filter search](#บทที่-40-pagination-owner-filter-search)
- [บทที่ 41 nested response และ PostDetail](#บทที่-41-nested-response-และ-postdetail)
- [บทที่ 42 transaction commit refresh rollback](#บทที่-42-transaction-commit-refresh-rollback)
- [บทที่ 43 ข้อผิดพลาดที่พบบ่อยใน async stack](#บทที่-43-ข้อผิดพลาดที่พบบ่อยใน-async-stack)
- [บทที่ 44 pytest-asyncio และ AsyncClient](#บทที่-44-pytest-asyncio-และ-asyncclient)
- [บทที่ 45 override dependency สำหรับ tests](#บทที่-45-override-dependency-สำหรับ-tests)

### บทที่ 46 ถึง 60

- [บทที่ 46 test register และ login](#บทที่-46-test-register-และ-login)
- [บทที่ 47 test users](#บทที่-47-test-users)
- [บทที่ 48 test posts](#บทที่-48-test-posts)
- [บทที่ 49 test comments](#บทที่-49-test-comments)
- [บทที่ 50 tests ของโปรเจกต์นี้ใช้ PostgreSQL asyncpg](#บทที่-50-tests-ของโปรเจกต์นี้ใช้-postgresql-asyncpg)
- [บทที่ 51 ถ้าจะรัน tests ผ่าน Docker หรือ local ต้องทำอย่างไร](#บทที่-51-ถ้าจะรัน-tests-ผ่าน-docker-หรือ-local-ต้องทำอย่างไร)
- [บทที่ 52 security checklist](#บทที่-52-security-checklist)
- [บทที่ 53 performance checklist](#บทที่-53-performance-checklist)
- [บทที่ 54 migration ด้วย Alembic สำหรับ async project](#บทที่-54-migration-ด้วย-alembic-สำหรับ-async-project)
- [บทที่ 55 Docker และ docker-compose แนวคิด](#บทที่-55-docker-และ-docker-compose-แนวคิด)
- [บทที่ 56 deployment checklist](#บทที่-56-deployment-checklist)
- [บทที่ 57 แนวทางขยายระบบต่อ](#บทที่-57-แนวทางขยายระบบต่อ)
- [บทที่ 58 สรุปไฟล์สำคัญใน app](#บทที่-58-สรุปไฟล์สำคัญใน-app)
- [บทที่ 59 สรุปไฟล์สำคัญใน tests](#บทที่-59-สรุปไฟล์สำคัญใน-tests)
- [บทที่ 60 สรุปสุดท้าย](#บทที่-60-สรุปสุดท้าย)

### ภาคผนวก

- [ภาคผนวก A คำสั่งติดตั้งทั้งหมด](#ภาคผนวก-a-คำสั่งติดตั้งทั้งหมด)
- [ภาคผนวก B ตัวอย่าง .env.example](#ภาคผนวก-b-ตัวอย่าง-envexample)
- [ภาคผนวก C ตัวอย่าง curl ครบชุด](#ภาคผนวก-c-ตัวอย่าง-curl-ครบชุด)
- [ภาคผนวก D แผนการฝึก 7 วัน](#ภาคผนวก-d-แผนการฝึก-7-วัน)
- [ภาคผนวก E คำศัพท์สำคัญ](#ภาคผนวก-e-คำศัพท์สำคัญ)

## วิธีใช้เอกสารนี้

1. อ่านตามลำดับ
2. เปิดดูโค้ดใน `app/` ไปพร้อมกัน
3. เปิดดู test ใน `tests/` ไปพร้อมกัน
4. อย่าข้ามบทฐานข้อมูล
5. อย่าข้ามบท dependency และ auth
6. พิมพ์ request ทดลองทุก method ด้วยตัวเอง

## สิ่งที่คุณจะได้จากเอกสารนี้

- เข้าใจความต่างระหว่าง sync stack และ async stack
- เข้าใจ `postgresql+asyncpg://`
- เข้าใจ `create_async_engine()`
- เข้าใจ `async_sessionmaker()`
- เข้าใจ `AsyncSession`
- เข้าใจ route แบบ `async def`
- สร้าง API users, posts, comments ได้
- ทำ auth ด้วย JWT ได้
- เขียน async tests ได้

## ทำไมต้องแยก async guide ออกจาก sync guide

เพราะถ้าคุณเอาทั้งสองแบบมาปนกัน

มือใหม่จะงงทันทีว่า

เมื่อไรต้องใช้ `Session`

เมื่อไรต้องใช้ `AsyncSession`

เมื่อไรต้อง `await`

เมื่อไรไม่ต้อง `await`

เมื่อไรใช้ `postgresql://`

เมื่อไรใช้ `postgresql+asyncpg://`

ดังนั้นเอกสารนี้จะชัดเจนมาก

ทุกตัวอย่างในเอกสารนี้ยึด stack async เท่านั้น

## ภาพรวมโปรเจกต์ตัวอย่าง

โปรเจกต์ที่สร้างใน workspace นี้มีไฟล์หลักดังนี้

```text
app/
├── config.py
├── database.py
├── dependencies.py
├── main.py
├── security.py
├── crud/
├── models/
├── routers/
├── schemas/
└── services/

tests/
├── conftest.py
├── test_auth.py
├── test_comments.py
├── test_health.py
├── test_posts.py
└── test_users.py
```

---

## บทที่ 1 FastAPI Async คืออะไร

FastAPI รองรับทั้ง route แบบ sync และ async

แต่ในเอกสารนี้

เราจะใช้ route แบบ `async def`

เพราะฐานข้อมูลของเราจะเป็นแบบ async

### ตัวอย่าง route แบบ async

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {"message": "hello async fastapi"}
```

### จุดสำคัญ

1. route ใช้ `async def`
2. เมื่อคุยกับ async database เราจะ `await` การทำงาน
3. โค้ดในสายนี้ต้องสม่ำเสมอ

### สิ่งที่ไม่ควรทำ

อย่าเอา code แบบ sync มาใช้ปนกับ code แบบ async แบบไม่เข้าใจ

เช่น

ใช้ `Session` ใน route `async def`

หรือสร้าง sync engine แล้วเรียกเหมือน async

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 2 asyncpg คืออะไร

`asyncpg` คือ PostgreSQL driver แบบ async

มันถูกออกแบบมาให้ทำงานกับ event loop ได้

### ต่างจาก psycopg2 อย่างไร

`psycopg2` เป็น driver แบบ sync

`asyncpg` เป็น driver แบบ async

### connection string ของ asyncpg

```text
postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_db
```

### ส่วนประกอบ

- `postgresql+asyncpg`
- username
- password
- host
- port
- database name

### สิ่งที่ควรจำ

ถ้าคุณใช้ SQLAlchemy async

driver ต้องสอดคล้อง

ดังนั้นในเอกสารนี้

เราจะใช้ `asyncpg`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 3 SQLAlchemy 2.x async stack ทำงานอย่างไร

ในสาย async

องค์ประกอบหลักคือ

1. `create_async_engine()`
2. `async_sessionmaker()`
3. `AsyncSession`
4. `await session.execute(...)`

### ภาพรวม flow

request เข้า FastAPI

จากนั้น dependency ให้ `AsyncSession`

router เรียก service

service เรียก crud

crud ใช้ `await db.execute(...)`

ฐานข้อมูลตอบกลับ

แล้ว FastAPI serialize response

### จุดที่มือใหม่พลาด

1. ลืม `await`
2. ใช้ `create_engine()` แทน `create_async_engine()`
3. ใช้ `sessionmaker()` แทน `async_sessionmaker()`
4. ใช้ driver ไม่ตรงกับ async stack

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 4 เตรียมเครื่องมือ

เครื่องมือที่ควรมี

1. Python 3.11 หรือใหม่กว่า
2. PostgreSQL
3. virtual environment
4. editor
5. terminal

### ตรวจสอบ Python

```bash
python --version
```

### สร้าง virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### อัปเกรด pip

```bash
python -m pip install --upgrade pip
```

### ติดตั้ง package

```bash
python -m pip install -r requirements.txt
```

### package ที่สำคัญ

- `fastapi`
- `uvicorn`
- `sqlalchemy`
- `asyncpg`
- `pydantic-settings`
- `python-jose`
- `passlib[bcrypt]`
- `pytest-asyncio`
- `httpx`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 5 สร้างโปรเจกต์และติดตั้ง dependency

ใน workspace นี้เราเตรียมไฟล์ให้แล้ว

แต่ถ้าคุณเริ่มเองจากศูนย์

ลำดับจะเป็นแบบนี้

```bash
mkdir fastapi-async-thai-app
cd fastapi-async-thai-app
python -m venv .venv
source .venv/bin/activate
python -m pip install fastapi uvicorn sqlalchemy asyncpg pydantic pydantic-settings email-validator python-jose passlib[bcrypt] python-multipart alembic pytest pytest-asyncio httpx aiosqlite
```

### ทำไมมี `aiosqlite`

เพราะ test สามารถใช้ sqlite async ได้เพื่อความสะดวก

แม้แอปจริงจะใช้ PostgreSQL + asyncpg

### ทำไมมี `email-validator`

เพราะ `EmailStr` ของ Pydantic ต้องการ package นี้ตอน runtime

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 6 โครงสร้างโฟลเดอร์ที่เราจะใช้

```text
app/
├── config.py
├── database.py
├── dependencies.py
├── main.py
├── security.py
├── crud/
├── models/
├── routers/
├── schemas/
└── services/
```

### ความหมายของแต่ละส่วน

#### `config.py`

อ่านค่าจาก environment

#### `database.py`

สร้าง async engine และ async session

#### `models/`

เก็บ SQLAlchemy ORM models

#### `schemas/`

เก็บ Pydantic schemas

#### `crud/`

เก็บ database access function

#### `services/`

เก็บ business logic

#### `routers/`

เก็บ API endpoints

### ทำไมต้องแยก

เพราะถ้าทุกอย่างอยู่ไฟล์เดียว

คุณจะดูแลระบบยากมากเมื่อโปรเจกต์โต

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 7 ตั้งค่า environment variables

### ไฟล์ `.env.example`

ในโปรเจกต์นี้เรามีไฟล์

[`/home/fluke/python-docs/.env.example`](/home/fluke/python-docs/.env.example)

ตัวอย่างภายใน

```env
APP_NAME=FastAPI Async Thai App
APP_ENV=development
APP_DEBUG=true
APP_HOST=127.0.0.1
APP_PORT=8000
API_V1_PREFIX=/api/v1
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_db
TEST_DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_test_db
AUTO_CREATE_TABLES=false
SECRET_KEY=change-me
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### จุดสำคัญ

1. `DATABASE_URL` ใช้ `postgresql+asyncpg://`
2. `TEST_DATABASE_URL` แยกสำหรับ tests
3. `SECRET_KEY` ต้องเปลี่ยนใน production

### คำแนะนำ

1. อย่า commit `.env` ที่มี secret จริง
2. commit แค่ `.env.example`
3. ให้คนในทีม copy จาก `.env.example`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 8 ตั้งค่า Settings ด้วย pydantic-settings

ไฟล์จริงของเราอยู่ที่

[`/home/fluke/python-docs/app/config.py`](/home/fluke/python-docs/app/config.py)

### โค้ด

```python
from functools import lru_cache

from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "FastAPI Async Thai App"
    app_env: str = "development"
    app_debug: bool = True
    app_host: str = "127.0.0.1"
    app_port: int = 8000
    api_v1_prefix: str = "/api/v1"
    database_url: str
    test_database_url: str
    auto_create_tables: bool = True
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    @computed_field
    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
```

### อธิบายทีละจุด

1. `BaseSettings` อ่านค่าจาก environment
2. `SettingsConfigDict` กำหนดไฟล์ `.env`
3. `@lru_cache` ช่วยไม่ให้สร้าง settings ใหม่ซ้ำ ๆ
4. `cors_origin_list` ช่วยแปลง string เป็น list

### ทำไมใช้ settings object

เพื่อให้จุดอ้างอิง config มีที่เดียว

โค้ดจะไม่ hardcode ค่ากระจัดกระจาย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 9 สร้าง async engine

ไฟล์จริงอยู่ที่

[`/home/fluke/python-docs/app/database.py`](/home/fluke/python-docs/app/database.py)

### ส่วนสำคัญ

```python
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(
    settings.database_url,
    echo=settings.app_debug,
    future=True,
)
```

### ทำไมต้องใช้ `create_async_engine`

เพราะเราใช้ async driver

ถ้าไปใช้ `create_engine`

จะเป็นคนละ stack

### ค่า `echo`

ใช้เปิด SQL log

เหมาะใน development

แต่ไม่ควรเปิดมั่วใน production

### `future=True`

ช่วยให้ใช้รูปแบบใหม่ของ SQLAlchemy

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 10 สร้าง AsyncSessionLocal

ต่อจาก async engine

เราต้องมี session factory

### โค้ด

```python
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False,
)
```

### อธิบาย

#### `async_sessionmaker`

ใช้สร้าง session แบบ async

#### `class_=AsyncSession`

ระบุว่าต้องการ session ชนิด async

#### `autoflush=False`

ช่วยควบคุมการ flush ให้ชัดขึ้น

#### `expire_on_commit=False`

ช่วยให้ object ยังอ่านค่าได้หลัง commit

### ทำไมชื่อนี้ลงท้ายด้วย Local

เป็น convention ที่หลายคนใช้

หมายถึง session factory ประจำแอป

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 11 สร้าง Declarative Base

### โค้ด

```python
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
```

### ทำไมต้องมี Base

model ORM ทุกตัวจะสืบทอดจาก Base

เช่น `User`, `Post`, `Comment`

### ประโยชน์

1. รวม metadata ของทุกตาราง
2. ใช้กับ `Base.metadata.create_all`
3. ใช้กับ Alembic ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 12 สร้าง model users

ไฟล์จริงอยู่ที่

[`/home/fluke/python-docs/app/models/user.py`](/home/fluke/python-docs/app/models/user.py)

### โค้ดหลัก

```python
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(50), default="member", nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
```

### field ที่สำคัญ

#### `id`

primary key

#### `email`

unique และ index

#### `hashed_password`

เก็บรหัสผ่านที่ hash แล้ว

ห้ามเก็บ password ดิบ

#### `role`

ใช้สำหรับ authorization

#### `is_active`

ใช้ปิดการใช้งานบัญชีโดยไม่ต้องลบทันที

### timestamp

```python
created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True), server_default=func.now(), nullable=False
)
updated_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    onupdate=func.now(),
    nullable=False,
)
```

### relationship

```python
posts = relationship("Post", back_populates="owner", cascade="all, delete-orphan")
comments = relationship("Comment", back_populates="user", cascade="all, delete-orphan")
```

### สิ่งที่ควรจำ

1. ORM model แทนตาราง
2. column กำหนด constraint และ type
3. relationship ใช้แทนความสัมพันธ์เชิง object

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 13 สร้าง model posts

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/models/post.py`](/home/fluke/python-docs/app/models/post.py)

### โค้ดหลัก

```python
class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
```

### ทำไม `owner_id` สำคัญ

เพราะมันเชื่อม post ไปยัง user เจ้าของโพสต์

### relationship ฝั่ง post

```python
owner = relationship("User", back_populates="posts")
comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
```

### จุดสำคัญ

1. `ForeignKey("users.id")` สร้างความสัมพันธ์ระดับฐานข้อมูล
2. `relationship()` ทำให้ ORM ใช้งานความสัมพันธ์ง่ายขึ้น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 14 สร้าง model comments

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/models/comment.py`](/home/fluke/python-docs/app/models/comment.py)

### โค้ดหลัก

```python
class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id"), nullable=False, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)
```

### ทำไมมีสอง foreign key

เพราะ comment ต้องรู้ทั้ง

1. อยู่ใต้ post ไหน
2. ถูกสร้างโดย user คนไหน

### relationship

```python
post = relationship("Post", back_populates="comments")
user = relationship("User", back_populates="comments")
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 15 init_db และ lifespan

ในโปรเจกต์นี้เราใช้ lifespan เพื่อ init ตารางตอนเริ่มแอป

### ใน `app/database.py`

```python
async def init_db() -> None:
    if not settings.auto_create_tables:
        return

    async with engine.begin() as conn:
        from app.models import comment, post, user  # noqa: F401

        await conn.run_sync(Base.metadata.create_all)
```

### ใน `app/main.py`

```python
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield
```

### ทำไมใช้ `engine.begin()`

เพื่อเปิด async connection context

แล้วใช้ `run_sync()` ให้ metadata ทำงานสร้างตาราง

### คำเตือน

วิธีนี้เหมาะกับการเรียนและ dev

ระบบจริงควรใช้ Alembic migration

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 16 สร้าง schema user

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/schemas/user.py`](/home/fluke/python-docs/app/schemas/user.py)

### โครงสร้าง schema

```python
class UserBase(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    email: EmailStr


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserReplace(UserBase):
    is_active: bool
    role: str = "member"


class UserPatch(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    is_active: bool | None = None
    role: str | None = None
```

### ทำไมต้องมีหลาย schema

เพราะรูปแบบข้อมูลแต่ละ operation ต่างกัน

#### create

ต้องมี password

#### replace

ควรส่งค่าครบ

#### patch

ส่งบางฟิลด์ได้

#### read

ต้องไม่มี password

### schema สำหรับ response

```python
class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
```

### `from_attributes=True`

ช่วยให้แปลง ORM object เป็น Pydantic schema ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 17 สร้าง schema post

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/schemas/post.py`](/home/fluke/python-docs/app/schemas/post.py)

### ตัวอย่าง

```python
class PostCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    content: str = Field(min_length=1)


class PostUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
```

### response model

```python
class PostRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    owner_id: int
    created_at: datetime
    updated_at: datetime
```

### nested response

```python
class PostDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    owner_id: int
    created_at: datetime
    updated_at: datetime
    owner: UserMini
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 18 สร้าง schema comment

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/schemas/comment.py`](/home/fluke/python-docs/app/schemas/comment.py)

### ตัวอย่าง

```python
class CommentCreate(BaseModel):
    content: str = Field(min_length=1)


class CommentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    content: str
    post_id: int
    user_id: int
    created_at: datetime
```

### nested response

```python
class CommentDetail(CommentRead):
    user: UserMini
```

### แนวคิด

comment list ของเราอยากส่ง user มาด้วย

จึงมี `CommentDetail`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 19 ทำไม schema กับ model ต้องแยกกัน

หลายคนเริ่มต้นแล้วพยายามใช้ model ORM เป็น response ตรง ๆ

ซึ่งไม่ดี

### เหตุผล

1. model ORM ผูกกับฐานข้อมูล
2. response ควรผูกกับ contract ของ API
3. บางฟิลด์ไม่ควรส่งกลับ
4. บางฟิลด์ใน request ไม่มีใน table ตรง ๆ

### ตัวอย่างชัด ๆ

`UserCreate` มี `password`

แต่ model `User` ไม่มี field `password`

เพราะเราเก็บเป็น `hashed_password`

### บทสรุป

model คือโลกของ database

schema คือโลกของ API

อย่ารวมสองโลกนี้แบบมั่ว ๆ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 20 dependency get_db_session แบบ async

ไฟล์จริงอยู่ที่

[`/home/fluke/python-docs/app/database.py`](/home/fluke/python-docs/app/database.py)

### โค้ด

```python
async def get_db_session() -> AsyncIterator[AsyncSession]:
    async with AsyncSessionLocal() as session:
        yield session
```

### ใช้อย่างไร

ใน `app/dependencies.py` เราทำ alias

```python
DbSession = Annotated[AsyncSession, Depends(get_db_session)]
```

### แล้วเอาไปใช้ใน route

```python
async def list_posts(db: DbSession):
    ...
```

### ข้อดี

1. เขียนสั้น
2. type hint ชัด
3. route อ่านง่าย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 21 OAuth2PasswordBearer และ token flow

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/dependencies.py`](/home/fluke/python-docs/app/dependencies.py)

### โค้ด

```python
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")
```

### มันทำอะไร

มันจะอ่าน header แบบนี้

```text
Authorization: Bearer <token>
```

แล้วส่ง token string เข้ามาให้ dependency ถัดไป

### tokenUrl ใช้ทำอะไร

ใช้บอก docs ว่า endpoint ไหนคือ endpoint login

เพื่อให้ Swagger UI เข้าใจ flow

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 22 hash password และ verify password

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/security.py`](/home/fluke/python-docs/app/security.py)

### โค้ด

```python
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
```

### หลักการ

1. ห้ามเก็บ password ดิบ
2. ตอน register ต้อง hash ก่อนเก็บ
3. ตอน login ต้อง verify ไม่ใช่เทียบ string ตรง ๆ

### ทำไมใช้ function กลาง

เพื่อรวม logic security ไว้ที่เดียว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 23 create_access_token

ใน `security.py` เรามี

```python
def create_access_token(subject: str) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )
    payload = {"sub": subject, "exp": expires_at}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)
```

### อธิบาย

#### `sub`

เราใช้เก็บ user id

#### `exp`

วันหมดอายุ token

#### `secret_key`

ใช้เซ็น token

### ข้อควรระวัง

1. เปลี่ยน secret key ใน production
2. อย่า commit secret จริง
3. ตรวจ token หมดอายุทุกครั้งตอน decode

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 24 get_current_user

dependency นี้สำคัญมาก

### โค้ดสรุป

```python
async def get_current_user(
    db: DbSession,
    token: Annotated[str, Depends(oauth2_scheme)],
):
    payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
    subject = payload.get("sub")
    user_id = int(subject)
    user = await get_user_by_id(db, user_id)
    return user
```

### flow

1. อ่าน token จาก header
2. decode token
3. ดึง `sub`
4. แปลงเป็น user id
5. query user จากฐานข้อมูล

### route ใช้อย่างไร

```python
@router.get("/me")
async def get_me(current_user=Depends(get_current_user)):
    return current_user
```

### ข้อดี

ทุก route ที่ต้องการ user ปัจจุบันใช้ dependency เดียวกันได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 25 require_admin

authentication คือรู้ว่าเป็นใคร

authorization คือรู้ว่าเขาทำอะไรได้

### โค้ด

```python
async def require_admin(current_user=Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="forbidden")
    return current_user
```

### route ที่ใช้ admin เท่านั้น

```python
@router.get("", response_model=list[UserRead])
async def list_users(db: DbSession, _: object = Depends(require_admin)):
    ...
```

### หลักคิด

1. แยก permission logic ออกจาก route ให้ชัด
2. ไม่ต้องเขียน if role ซ้ำทุก endpoint ถ้ามี abstraction ที่พอดี

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 26 CRUD layer สำหรับ users

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/crud/user.py`](/home/fluke/python-docs/app/crud/user.py)

### ทำไมต้องมี CRUD layer

เพื่อรวม database access

### ตัวอย่าง `get_user_by_email`

```python
async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()
```

### ทำไมใช้ `await db.execute(...)`

เพราะ session เป็น async

### ตัวอย่าง list

```python
async def list_users(db: AsyncSession, *, limit: int = 20, offset: int = 0) -> list[User]:
    result = await db.execute(select(User).offset(offset).limit(limit).order_by(User.id))
    return list(result.scalars().all())
```

### create user

```python
async def create_user(db: AsyncSession, *, name: str, email: str, hashed_password: str) -> User:
    user = User(name=name, email=email, hashed_password=hashed_password, role="member", is_active=True)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
```

### จุดสำคัญ

1. `db.add()` ไม่ต้อง await
2. `db.commit()` ต้อง await
3. `db.refresh()` ต้อง await

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 27 CRUD layer สำหรับ posts

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/crud/post.py`](/home/fluke/python-docs/app/crud/post.py)

### get post by id

```python
async def get_post_by_id(db: AsyncSession, post_id: int) -> Post | None:
    result = await db.execute(select(Post).where(Post.id == post_id))
    return result.scalar_one_or_none()
```

### list posts พร้อม filter

```python
async def list_posts(
    db: AsyncSession,
    *,
    limit: int = 20,
    offset: int = 0,
    owner_id: int | None = None,
    search: str | None = None,
) -> list[Post]:
    stmt = select(Post).order_by(Post.id.desc()).offset(offset).limit(limit)
    if owner_id is not None:
        stmt = stmt.where(Post.owner_id == owner_id)
    if search:
        stmt = stmt.where(Post.title.ilike(f"%{search}%"))
```

### ทำไม build statement ก่อน

เพราะช่วยให้ filter หลายเงื่อนไขได้สะอาด

### get detail พร้อม relationship

```python
select(Post).options(selectinload(Post.owner), selectinload(Post.comments))
```

### `selectinload` ใช้ทำอะไร

ช่วยโหลด relationship แบบมีประสิทธิภาพกว่าการ lazy load ง่าย ๆ ในหลายกรณี

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 28 CRUD layer สำหรับ comments

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/crud/comment.py`](/home/fluke/python-docs/app/crud/comment.py)

### list comments by post

```python
async def list_comments_by_post(db: AsyncSession, post_id: int) -> list[Comment]:
    result = await db.execute(
        select(Comment)
        .options(selectinload(Comment.user))
        .where(Comment.post_id == post_id)
        .order_by(Comment.id.asc())
    )
    return list(result.scalars().all())
```

### create comment

```python
async def create_comment(
    db: AsyncSession,
    *,
    content: str,
    post_id: int,
    user_id: int,
) -> Comment:
    comment = Comment(content=content, post_id=post_id, user_id=user_id)
    db.add(comment)
    await db.commit()
    await db.refresh(comment)
    return comment
```

### จุดสำคัญ

comment ผูกกับทั้ง post และ user

ดังนั้น service layer ควรตรวจว่า post มีจริงก่อน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 29 service layer สำหรับ users และ auth

ไฟล์จริงคือ

- [`/home/fluke/python-docs/app/services/user_service.py`](/home/fluke/python-docs/app/services/user_service.py)
- [`/home/fluke/python-docs/app/services/auth_service.py`](/home/fluke/python-docs/app/services/auth_service.py)

### register_user

```python
async def register_user(db: AsyncSession, *, name: str, email: str, password: str) -> User:
    existing = await user_crud.get_user_by_email(db, email)
    if existing:
        raise HTTPException(status_code=400, detail="email already exists")
    return await user_crud.create_user(
        db,
        name=name,
        email=email,
        hashed_password=hash_password(password),
    )
```

### ทำไม business rule อยู่ตรงนี้

เพราะการเช็ก duplicate email

การ hash password

เป็น logic ระดับธุรกิจ

ไม่ใช่แค่ database access อย่างเดียว

### login_user

```python
async def login_user(db: AsyncSession, *, email: str, password: str) -> dict[str, str]:
    user = await get_user_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="invalid credentials")

    return {
        "access_token": create_access_token(str(user.id)),
        "token_type": "bearer",
    }
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 30 service layer สำหรับ posts และ comments

ไฟล์จริงคือ

- [`/home/fluke/python-docs/app/services/post_service.py`](/home/fluke/python-docs/app/services/post_service.py)
- [`/home/fluke/python-docs/app/services/comment_service.py`](/home/fluke/python-docs/app/services/comment_service.py)

### patch_post

```python
async def patch_post(db: AsyncSession, *, post: Post, payload: PostUpdate, current_user: User) -> Post:
    if post.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="forbidden")

    data = payload.model_dump(exclude_unset=True)
    if "title" in data:
        post.title = data["title"]
    if "content" in data:
        post.content = data["content"]

    await db.commit()
    await db.refresh(post)
    return post
```

### create_comment_for_post

```python
async def create_comment_for_post(
    db: AsyncSession,
    *,
    content: str,
    post_id: int,
    current_user: User,
) -> Comment:
    post = await post_crud.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    return await comment_crud.create_comment(
        db,
        content=content,
        post_id=post_id,
        user_id=current_user.id,
    )
```

### จุดที่ควรสังเกต

authorization ของ post ถูกเก็บใน service

ไม่กระจายทุก router

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 31 router auth

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/routers/auth.py`](/home/fluke/python-docs/app/routers/auth.py)

### โค้ด

```python
router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(payload: UserCreate, db: DbSession):
    return await register_user(
        db,
        name=payload.name,
        email=payload.email,
        password=payload.password,
    )


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest, db: DbSession):
    return await login_user(db, email=payload.email, password=payload.password)
```

### หลักคิด

router ควรบาง

รับ request

เรียก service

ส่ง response

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 32 router users

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/routers/users.py`](/home/fluke/python-docs/app/routers/users.py)

### endpoint สำคัญ

- `GET /users`
- `GET /users/me`
- `GET /users/{user_id}`
- `PUT /users/{user_id}`
- `PATCH /users/{user_id}`
- `DELETE /users/{user_id}`

### ตัวอย่าง `GET /users/me`

```python
@router.get("/me", response_model=UserRead)
async def get_me(current_user=Depends(get_current_user)):
    return current_user
```

### ตัวอย่าง `PATCH /users/{user_id}`

```python
@router.patch("/{user_id}", response_model=UserRead)
async def patch_user_route(
    user_id: int,
    payload: UserPatch,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    user = await user_crud.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="user not found")
    if current_user.id != user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="forbidden")
    return await patch_user(db, user=user, payload=payload)
```

### สิ่งที่ route นี้ทำ

1. โหลด user เป้าหมาย
2. ถ้าไม่เจอให้ 404
3. ตรวจสิทธิ์ว่าเป็นเจ้าตัวหรือ admin
4. ค่อยเรียก service patch

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 33 router posts

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/routers/posts.py`](/home/fluke/python-docs/app/routers/posts.py)

### endpoint สำคัญ

- `GET /posts`
- `POST /posts`
- `GET /posts/{post_id}`
- `GET /posts/{post_id}/detail`
- `PUT /posts/{post_id}`
- `PATCH /posts/{post_id}`
- `DELETE /posts/{post_id}`

### list posts

```python
@router.get("", response_model=list[PostRead])
async def list_posts(
    db: DbSession,
    limit: int = 20,
    offset: int = 0,
    owner_id: int | None = None,
    search: str | None = None,
):
    return await post_crud.list_posts(
        db,
        limit=limit,
        offset=offset,
        owner_id=owner_id,
        search=search,
    )
```

### create post

```python
@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED)
async def create_post(
    payload: PostCreate,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    return await post_crud.create_post(
        db,
        title=payload.title,
        content=payload.content,
        owner_id=current_user.id,
    )
```

### ทำไม create post ต้อง login

เพราะต้องรู้ว่า post นี้เป็นของใคร

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 34 router comments

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/routers/comments.py`](/home/fluke/python-docs/app/routers/comments.py)

### path ที่ใช้

เราเลือกใช้ nested resource

```text
/posts/{post_id}/comments
```

### list comments

```python
@router.get("", response_model=list[CommentDetail])
async def list_comments(post_id: int, db: DbSession):
    post = await post_crud.get_post_by_id(db, post_id)
    if post is None:
        raise HTTPException(status_code=404, detail="post not found")
    return await comment_crud.list_comments_by_post(db, post_id)
```

### create comment

```python
@router.post("", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
async def create_comment(
    post_id: int,
    payload: CommentCreate,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    return await create_comment_for_post(
        db,
        content=payload.content,
        post_id=post_id,
        current_user=current_user,
    )
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 35 router health

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/routers/health.py`](/home/fluke/python-docs/app/routers/health.py)

### endpoint

```python
@router.get("")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/db")
async def health_db(db: DbSession) -> dict[str, str]:
    await db.execute(text("SELECT 1"))
    return {"status": "ok"}
```

### ทำไม health endpoint สำคัญ

1. ใช้ตรวจว่าแอปยังทำงาน
2. ใช้ตรวจการเชื่อมต่อ database
3. ใช้ใน deployment และ monitoring ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 36 main.py และ include_router

ไฟล์จริงคือ

[`/home/fluke/python-docs/app/main.py`](/home/fluke/python-docs/app/main.py)

### โค้ดหลัก

```python
app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    debug=settings.app_debug,
    lifespan=lifespan,
)

app.include_router(health_router, prefix=settings.api_v1_prefix)
app.include_router(auth_router, prefix=settings.api_v1_prefix)
app.include_router(users_router, prefix=settings.api_v1_prefix)
app.include_router(posts_router, prefix=settings.api_v1_prefix)
app.include_router(comments_router, prefix=settings.api_v1_prefix)
```

### ทำไมใช้ prefix กลาง

เพราะช่วยรวมทุก route ไว้ใต้ `/api/v1`

เช่น

- `/api/v1/auth/login`
- `/api/v1/users/me`
- `/api/v1/posts`

### root endpoint

```python
@app.get("/")
async def read_root() -> dict[str, str]:
    return {"message": "FastAPI async app is ready"}
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 37 รันแอปด้วย uvicorn

### คำสั่ง

```bash
uvicorn app.main:app --reload
```

### อธิบาย

- `app.main` คือโมดูล
- `:app` คือ FastAPI instance
- `--reload` เหมาะกับ development

### URL ที่ควรรู้

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 38 ทดลองผ่าน docs

Swagger UI จะช่วยคุณมาก

### ลำดับการทดลองที่แนะนำ

1. เปิด `/docs`
2. ทดลอง `POST /api/v1/auth/register`
3. ทดลอง `POST /api/v1/auth/login`
4. copy token
5. กดปุ่ม Authorize
6. ทดลอง `POST /api/v1/posts`
7. ทดลอง `GET /api/v1/posts`

### ข้อดีของ docs

1. เห็น request model
2. เห็น response model
3. กดลองได้ทันที

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 39 GET, POST, PUT, PATCH, DELETE ในโปรเจกต์นี้

### GET

ใช้ดึงข้อมูล

เช่น

- `GET /api/v1/posts`
- `GET /api/v1/users/me`

### POST

ใช้สร้างข้อมูล

เช่น

- `POST /api/v1/auth/register`
- `POST /api/v1/posts`
- `POST /api/v1/posts/{post_id}/comments`

### PUT

ใช้แทนค่าทั้งก้อน

เช่น

- `PUT /api/v1/users/{user_id}`
- `PUT /api/v1/posts/{post_id}`

### PATCH

ใช้แก้บางฟิลด์

เช่น

- `PATCH /api/v1/users/{user_id}`
- `PATCH /api/v1/posts/{post_id}`

### DELETE

ใช้ลบข้อมูล

เช่น

- `DELETE /api/v1/users/{user_id}`
- `DELETE /api/v1/posts/{post_id}`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 40 pagination owner filter search

route `GET /api/v1/posts` รองรับหลาย parameter

### ตัวอย่าง

```text
/api/v1/posts?limit=10&offset=0
/api/v1/posts?owner_id=1
/api/v1/posts?search=fastapi
```

### ประโยชน์

1. ไม่ต้องสร้าง route เยอะเกินไป
2. query เดียวรองรับหลายมุมมอง
3. frontend ใช้งานง่าย

### ข้อควรระวัง

1. อย่าปล่อย `limit` สูงเกินไป
2. ถ้า search หนักมาก ควรคิดเรื่อง index หรือ full text search

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 41 nested response และ PostDetail

บาง endpoint ไม่พอแค่ส่ง post เปล่า

เราอยากได้ owner มาด้วย

### schema

```python
class PostDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    owner_id: int
    created_at: datetime
    updated_at: datetime
    owner: UserMini
```

### route

```python
@router.get("/{post_id}/detail", response_model=PostDetail)
async def get_post_detail(post_id: int, db: DbSession):
    post = await post_crud.get_post_detail(db, post_id)
    if post is None:
        raise HTTPException(status_code=404, detail="post not found")
    return post
```

### ทำไมต้อง `selectinload(Post.owner)`

เพื่อโหลด owner มาพร้อมกันอย่างเหมาะสม

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 42 transaction commit refresh rollback

ใน async stack แนวคิด transaction ไม่ได้หายไป

### create flow

```python
db.add(user)
await db.commit()
await db.refresh(user)
```

### ถ้า commit fail

โดยเฉพาะ unique constraint ชน

คุณควร `rollback`

### ตัวอย่างแนวคิด

```python
try:
    db.add(user)
    await db.commit()
except Exception:
    await db.rollback()
    raise
```

### ทำไม rollback สำคัญ

เพราะ session อาจอยู่ในสถานะเสียหลังจาก transaction ล้มเหลว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 43 ข้อผิดพลาดที่พบบ่อยใน async stack

### 1. ลืม `await`

```python
result = db.execute(select(User))
```

โค้ดนี้ผิด

ต้องเป็น

```python
result = await db.execute(select(User))
```

### 2. ใช้ driver ผิด

```text
postgresql://...
```

สำหรับเอกสารนี้ไม่พอ

เราต้องใช้

```text
postgresql+asyncpg://...
```

### 3. ใช้ `create_engine()` แทน `create_async_engine()`

### 4. ใช้ `Session` แทน `AsyncSession`

### 5. ใช้ TestClient แบบ sync แล้วคาดหวัง async behavior โดยไม่เข้าใจ

### 6. ใช้ lazy loading กับ object หลัง session ปิดแล้ว

### 7. ลืมติดตั้ง `email-validator`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 44 pytest-asyncio และ AsyncClient

ในโปรเจกต์นี้เราใช้

- `pytest`
- `pytest-asyncio`
- `httpx.AsyncClient`

### ทำไมไม่ใช้ TestClient อย่างเดียว

เพราะเราต้องการทดสอบ flow async ให้ตรงกับ stack

### fixture client

อยู่ที่

[`/home/fluke/python-docs/tests/conftest.py`](/home/fluke/python-docs/tests/conftest.py)

```python
transport = ASGITransport(app=app)
async with AsyncClient(transport=transport, base_url="http://testserver") as test_client:
    yield test_client
```

### จุดดี

1. ไม่ต้องเปิด server จริง
2. ยิงเข้า ASGI app ตรง ๆ
3. ทดสอบได้เร็ว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 45 override dependency สำหรับ tests

หัวใจของการทดสอบ FastAPI คือ override dependency

### ใน `tests/conftest.py`

```python
app.dependency_overrides[get_db_session] = override_get_db
```

### ความหมาย

เวลา route ไหนก็ตามเรียก `Depends(get_db_session)`

FastAPI จะใช้ `override_get_db` แทน

### ประโยชน์

1. แยก test database ได้
2. ควบคุม environment ได้
3. test ไม่ไปแตะ database จริง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 46 test register และ login

ไฟล์จริงคือ

[`/home/fluke/python-docs/tests/test_auth.py`](/home/fluke/python-docs/tests/test_auth.py)

### โค้ด

```python
@pytest.mark.asyncio
async def test_register_and_login(client):
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "name": "Ann",
            "email": "ann@example.com",
            "password": "secret123",
        },
    )
    assert register_response.status_code == 201

    login_response = await client.post(
        "/api/v1/auth/login",
        json={
            "email": "ann@example.com",
            "password": "secret123",
        },
    )
    assert login_response.status_code == 200
```

### สิ่งที่ test นี้พิสูจน์

1. register route ทำงาน
2. password ถูก hash และ verify ได้
3. login route ออก token ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 47 test users

ไฟล์จริงคือ

[`/home/fluke/python-docs/tests/test_users.py`](/home/fluke/python-docs/tests/test_users.py)

### อ่าน current user

```python
@pytest.mark.asyncio
async def test_read_current_user(client, auth_headers):
    response = await client.get("/api/v1/users/me", headers=auth_headers)
    assert response.status_code == 200
```

### patch user

```python
@pytest.mark.asyncio
async def test_patch_current_user(client, auth_headers):
    me_response = await client.get("/api/v1/users/me", headers=auth_headers)
    user_id = me_response.json()["id"]

    patch_response = await client.patch(
        f"/api/v1/users/{user_id}",
        headers=auth_headers,
        json={"name": "Tester Updated"},
    )
    assert patch_response.status_code == 200
```

### ทำไม test นี้สำคัญ

เพราะมันเช็กทั้ง

1. auth header
2. dependency get_current_user
3. patch flow

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 48 test posts

ไฟล์จริงคือ

[`/home/fluke/python-docs/tests/test_posts.py`](/home/fluke/python-docs/tests/test_posts.py)

### create และ get post

```python
create_response = await client.post(
    "/api/v1/posts",
    headers=auth_headers,
    json={"title": "First Post", "content": "Hello Async FastAPI"},
)
```

### patch post

```python
patch_response = await client.patch(
    f"/api/v1/posts/{post_id}",
    headers=auth_headers,
    json={"title": "Published"},
)
```

### delete post

```python
delete_response = await client.delete(f"/api/v1/posts/{post_id}", headers=auth_headers)
assert delete_response.status_code == 204
```

### สิ่งที่ได้จาก test ชุดนี้

1. post route ทำงานครบ flow
2. owner-based auth ทำงาน
3. CRUD หลักของ posts ใช้งานได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 49 test comments

ไฟล์จริงคือ

[`/home/fluke/python-docs/tests/test_comments.py`](/home/fluke/python-docs/tests/test_comments.py)

### flow

1. create post ก่อน
2. create comment ใต้ post นั้น
3. list comments

### ตัวอย่าง

```python
comment_response = await client.post(
    f"/api/v1/posts/{post_id}/comments",
    headers=auth_headers,
    json={"content": "Nice article"},
)
assert comment_response.status_code == 201
```

### สิ่งที่พิสูจน์

1. nested route ทำงาน
2. dependency auth ทำงาน
3. post existence check ทำงาน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 50 tests ของโปรเจกต์นี้ใช้ PostgreSQL asyncpg

ตอนนี้ใน `tests/conftest.py`

ค่า default ของ test ถูกตั้งเป็น PostgreSQL asyncpg จริง

```text
postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_test_db
```

### ทำไมเปลี่ยนมาใช้แบบนี้

1. ให้ test stack ตรงกับ app stack มากขึ้น
2. จับปัญหา dialect เฉพาะของ PostgreSQL ได้
3. ลดความต่างระหว่าง development, test, และ production

### สิ่งที่ต้องมี

1. PostgreSQL ต้องพร้อมใช้งาน
2. ต้องมีฐานข้อมูล `fastapi_async_thai_test_db`
3. user ต้องมีสิทธิ์สร้างและลบตาราง

### ผลลัพธ์

test harness ของโปรเจกต์นี้ไม่ใช้ sqlite fallback แล้ว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 51 ถ้าจะรัน tests ผ่าน Docker หรือ local ต้องทำอย่างไร

### local machine

ให้ตั้งค่า

```bash
export TEST_DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_test_db
pytest
```

### ผ่าน Docker Compose

ใช้ `docker compose up -d db`

จากนั้นรัน tests จากเครื่องหรือจาก container ที่มี dependencies ครบ

### สิ่งที่ compose ทำให้แล้ว

1. สร้าง database หลัก
2. สร้าง database test
3. รอให้ PostgreSQL พร้อมก่อน app start

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 52 security checklist

### รายการสำคัญ

1. hash password เสมอ
2. เปลี่ยน `SECRET_KEY`
3. กำหนด token expire
4. อย่า log token
5. อย่า log password
6. จำกัด CORS
7. ใช้ HTTPS ใน production
8. แยก role และ permission
9. ตรวจ validation ทุก input

### สิ่งที่โปรเจกต์ตัวอย่างนี้ทำแล้ว

1. hash password
2. ใช้ JWT
3. แยก admin dependency
4. ใช้ Pydantic validation

### สิ่งที่คุณอาจเพิ่มต่อ

1. refresh token
2. revoke token
3. audit log
4. rate limiting

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 53 performance checklist

### รายการพื้นฐาน

1. ใช้ pagination
2. ใส่ index ในคอลัมน์สำคัญ
3. อย่าโหลด nested relation เกินจำเป็น
4. ระวัง N+1 query
5. วัดก่อน optimize

### ในโปรเจกต์นี้เราใช้แล้ว

1. index บน `users.email`
2. index บน `posts.title`
3. pagination ใน list endpoints
4. `selectinload` ใน detail บางจุด

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 54 migration ด้วย Alembic สำหรับ async project

แม้แอปจะเป็น async

Alembic ก็ยังสำคัญ

### ขั้นตอนพื้นฐาน

```bash
alembic init alembic
```

### กำหนด URL

```ini
sqlalchemy.url = postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_db
```

### import metadata

```python
from app.database import Base
from app.models import User, Post, Comment

target_metadata = Base.metadata
```

### generate revision

```bash
alembic revision --autogenerate -m "create users posts comments"
```

### upgrade

```bash
alembic upgrade head
```

### คำแนะนำ

เมื่อเริ่มใช้ Alembic จริง

ให้ปิด `AUTO_CREATE_TABLES`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 55 Docker และ docker-compose แนวคิด

สำหรับทีม

Docker ช่วยให้สภาพแวดล้อมสม่ำเสมอ

### แนวคิด

1. container หนึ่งสำหรับ app
2. container หนึ่งสำหรับ PostgreSQL
3. app ใช้ `DATABASE_URL` ที่ชี้ไป service name ของ db

### ตัวอย่างค่าภายใน container

```text
postgresql+asyncpg://postgres:postgres@db:5432/fastapi_async_thai_db
```

### ประโยชน์

1. onboarding ง่าย
2. CI ใช้ง่าย
3. ลดปัญหาเครื่องใครเครื่องมัน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 56 deployment checklist

ก่อนปล่อยระบบจริง

ให้เช็กอย่างน้อยดังนี้

1. ตั้งค่า `APP_DEBUG=false`
2. ใช้ secret key จริง
3. ใช้ PostgreSQL จริง
4. ใช้ Alembic migration
5. เปิด health endpoint
6. มี logging
7. มี backup database
8. แยก environment
9. จำกัด CORS
10. ใช้ HTTPS

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 57 แนวทางขยายระบบต่อ

หลังจาก users posts comments

คุณอาจต่อยอดได้อีก

1. tags
2. categories
3. file upload
4. search ขั้นสูง
5. refresh token
6. email verification
7. background tasks
8. Redis cache

### หลักคิดตอนขยายระบบ

1. รักษาโครงสร้างชั้น `router -> service -> crud`
2. อย่าปล่อย business rule ไปปะปนใน router
3. เพิ่ม test ไปพร้อมฟีเจอร์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 58 สรุปไฟล์สำคัญใน app

### [`config.py`](/home/fluke/python-docs/app/config.py)

เก็บ settings

### [`database.py`](/home/fluke/python-docs/app/database.py)

สร้าง engine และ session

### [`dependencies.py`](/home/fluke/python-docs/app/dependencies.py)

เก็บ `DbSession`, `get_current_user`, `require_admin`

### [`security.py`](/home/fluke/python-docs/app/security.py)

เก็บ hash password และ JWT

### [`routers/`](/home/fluke/python-docs/app/routers)

เก็บ endpoints

### [`services/`](/home/fluke/python-docs/app/services)

เก็บ business logic

### [`crud/`](/home/fluke/python-docs/app/crud)

เก็บ database access

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 59 สรุปไฟล์สำคัญใน tests

### [`tests/conftest.py`](/home/fluke/python-docs/tests/conftest.py)

มี database override

มี fixture client

มี fixture auth_headers

### [`tests/test_auth.py`](/home/fluke/python-docs/tests/test_auth.py)

ทดสอบ register และ login

### [`tests/test_users.py`](/home/fluke/python-docs/tests/test_users.py)

ทดสอบ current user และ patch user

### [`tests/test_posts.py`](/home/fluke/python-docs/tests/test_posts.py)

ทดสอบ create, list, patch, delete post

### [`tests/test_comments.py`](/home/fluke/python-docs/tests/test_comments.py)

ทดสอบ create และ list comments

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 60 สรุปสุดท้าย

ถ้าคุณอ่านมาถึงตรงนี้

คุณควรเข้าใจว่า async stack ไม่ใช่แค่เอา `async def` มาวาง

แต่คือการเลือก stack ให้ถูกทั้งชุด

### สิ่งที่ต้องจำให้แม่น

1. ใช้ `postgresql+asyncpg://`
2. ใช้ `create_async_engine()`
3. ใช้ `async_sessionmaker()`
4. ใช้ `AsyncSession`
5. ใช้ `await db.execute(...)`
6. ใช้ dependency สำหรับ session
7. ใช้ service layer สำหรับ business logic
8. ใช้ async tests ให้สอดคล้องกับ stack

### สรุปจริง ๆ

FastAPI + asyncpg + SQLAlchemy 2.x เป็น stack ที่ดีมาก

แต่ต้องเขียนอย่างมีวินัย

ถ้าคุณสลับ sync กับ async มั่ว

ระบบจะงงและดูแลยาก

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก A คำสั่งติดตั้งทั้งหมด

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install fastapi uvicorn sqlalchemy asyncpg pydantic pydantic-settings email-validator python-jose passlib[bcrypt] python-multipart alembic pytest pytest-asyncio httpx aiosqlite
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก B ตัวอย่าง .env.example

```env
APP_NAME=FastAPI Async Thai App
APP_ENV=development
APP_DEBUG=true
APP_HOST=127.0.0.1
APP_PORT=8000
API_V1_PREFIX=/api/v1
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_db
TEST_DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/fastapi_async_thai_test_db
AUTO_CREATE_TABLES=false
SECRET_KEY=change-me
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก C ตัวอย่าง curl ครบชุด

### register

```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Nok",
    "email": "nok@example.com",
    "password": "secret123"
  }'
```

### login

```bash
curl -X POST http://127.0.0.1:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "nok@example.com",
    "password": "secret123"
  }'
```

### me

```bash
curl http://127.0.0.1:8000/api/v1/users/me \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### create post

```bash
curl -X POST http://127.0.0.1:8000/api/v1/posts \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Async Post",
    "content": "Hello async world"
  }'
```

### list posts

```bash
curl http://127.0.0.1:8000/api/v1/posts
```

### patch post

```bash
curl -X PATCH http://127.0.0.1:8000/api/v1/posts/1 \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Async Post"
  }'
```

### delete post

```bash
curl -X DELETE http://127.0.0.1:8000/api/v1/posts/1 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก D แผนการฝึก 7 วัน

### วัน 1

ติดตั้งเครื่องมือ

เข้าใจ config และ database

### วัน 2

อ่าน models และ schemas

### วัน 3

อ่าน dependencies และ security

### วัน 4

อ่าน CRUD และ services

### วัน 5

รัน routes ทั้งหมด

### วัน 6

อ่าน tests และลองเพิ่ม test ใหม่

### วัน 7

แตกโปรเจกต์ใหม่ของตัวเอง

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก E คำศัพท์สำคัญ

### async engine

engine สำหรับเชื่อมต่อฐานข้อมูลแบบ async

### AsyncSession

session แบบ async ของ SQLAlchemy

### asyncpg

driver PostgreSQL แบบ async

### dependency override

การแทน dependency เดิมด้วย dependency ใหม่ใน tests

### ORM

การแมป object กับตารางฐานข้อมูล

### schema

รูปแบบข้อมูลเข้าออกของ API

### service layer

ชั้นเก็บ business logic

### CRUD layer

ชั้นเก็บ database access

[กลับไปสารบัญ](#สารบัญ)

จบเอกสาร

ขั้นต่อไปที่ดีที่สุดคือ

เปิดโค้ดใน `app/` และ `tests/`

รันเอง

แล้วแก้ไขเองอีกหนึ่งรอบ
