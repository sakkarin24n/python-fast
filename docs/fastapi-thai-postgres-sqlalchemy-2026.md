# FastAPI Framework ภาษาไทยแบบละเอียดทีละขั้น พร้อม SQLAlchemy และ PostgreSQL

เอกสารนี้เป็นคู่มือ FastAPI ภาษาไทยแบบละเอียดมาก

เขียนให้เดินตามได้ทีละขั้น

เหมาะสำหรับปี 2026

เหมาะกับคนที่ต้องการสร้าง REST API จริง

เหมาะกับคนที่ต้องการใช้ PostgreSQL

เหมาะกับคนที่ต้องการใช้ SQLAlchemy

เหมาะกับคนที่ต้องการเข้าใจ FastAPI ตั้งแต่พื้นฐานจนถึงการจัดโครงสร้างโปรเจกต์จริง

เอกสารนี้จะพาคุณจากศูนย์ไปจนถึงการทำ API ครบชุด

มีทั้งแนวคิด

มีทั้งขั้นตอน

มีทั้งโค้ด

มีทั้งตัวอย่าง request และ response

และมีแนวทางแยกไฟล์แบบที่ใช้งานได้จริง

## สารบัญ

### ส่วนนำ

- [วิธีใช้เอกสารนี้](#วิธีใช้เอกสารนี้)
- [สิ่งที่คุณจะได้จากเอกสารนี้](#สิ่งที่คุณจะได้จากเอกสารนี้)
- [ภาพรวมเทคโนโลยีที่ใช้](#ภาพรวมเทคโนโลยีที่ใช้)
- [โครงสร้างโปรเจกต์ตัวอย่าง](#โครงสร้างโปรเจกต์ตัวอย่าง)

### บทที่ 1 ถึง 15

- [บทที่ 1 FastAPI คืออะไร](#บทที่-1-fastapi-คืออะไร)
- [บทที่ 2 เตรียมเครื่องมือและสภาพแวดล้อม](#บทที่-2-เตรียมเครื่องมือและสภาพแวดล้อม)
- [บทที่ 3 สร้างโปรเจกต์แรก](#บทที่-3-สร้างโปรเจกต์แรก)
- [บทที่ 4 รันเซิร์ฟเวอร์และทดสอบ endpoint แรก](#บทที่-4-รันเซิร์ฟเวอร์และทดสอบ-endpoint-แรก)
- [บทที่ 5 เข้าใจ path operation และ HTTP method](#บทที่-5-เข้าใจ-path-operation-และ-http-method)
- [บทที่ 6 Query parameter และ Path parameter](#บทที่-6-query-parameter-และ-path-parameter)
- [บทที่ 7 Request body ด้วย Pydantic](#บทที่-7-request-body-ด้วย-pydantic)
- [บทที่ 8 Response model และการควบคุมข้อมูลขาออก](#บทที่-8-response-model-และการควบคุมข้อมูลขาออก)
- [บทที่ 9 แยกไฟล์และจัดโครงสร้างแอป](#บทที่-9-แยกไฟล์และจัดโครงสร้างแอป)
- [บทที่ 10 ติดตั้งและเตรียม PostgreSQL](#บทที่-10-ติดตั้งและเตรียม-postgresql)
- [บทที่ 11 เชื่อมต่อฐานข้อมูลด้วย SQLAlchemy](#บทที่-11-เชื่อมต่อฐานข้อมูลด้วย-sqlalchemy)
- [บทที่ 12 สร้าง model ตาราง users](#บทที่-12-สร้าง-model-ตาราง-users)
- [บทที่ 13 สร้าง schema สำหรับ create update read](#บทที่-13-สร้าง-schema-สำหรับ-create-update-read)
- [บทที่ 14 Dependency injection สำหรับ database session](#บทที่-14-dependency-injection-สำหรับ-database-session)
- [บทที่ 15 เขียน CRUD แรกสำหรับ users](#บทที่-15-เขียน-crud-แรกสำหรับ-users)

### บทที่ 16 ถึง 30

- [บทที่ 16 แยก router service crud อย่างเป็นระบบ](#บทที่-16-แยก-router-service-crud-อย่างเป็นระบบ)
- [บทที่ 17 HTTP GET แบบต่าง ๆ](#บทที่-17-http-get-แบบต่าง-ๆ)
- [บทที่ 18 HTTP POST แบบต่าง ๆ](#บทที่-18-http-post-แบบต่าง-ๆ)
- [บทที่ 19 HTTP PUT และ PATCH](#บทที่-19-http-put-และ-patch)
- [บทที่ 20 HTTP DELETE](#บทที่-20-http-delete)
- [บทที่ 21 Status code และ HTTPException](#บทที่-21-status-code-และ-httpexception)
- [บทที่ 22 Validation เพิ่มเติมใน Pydantic](#บทที่-22-validation-เพิ่มเติมใน-pydantic)
- [บทที่ 23 จัดการ config ด้วย environment variable](#บทที่-23-จัดการ-config-ด้วย-environment-variable)
- [บทที่ 24 สร้างระบบ register และ login เบื้องต้น](#บทที่-24-สร้างระบบ-register-และ-login-เบื้องต้น)
- [บทที่ 25 hash password อย่างถูกต้อง](#บทที่-25-hash-password-อย่างถูกต้อง)
- [บทที่ 26 JWT authentication](#บทที่-26-jwt-authentication)
- [บทที่ 27 dependency สำหรับ current user](#บทที่-27-dependency-สำหรับ-current-user)
- [บทที่ 28 authorization แบบ role เบื้องต้น](#บทที่-28-authorization-แบบ-role-เบื้องต้น)
- [บทที่ 29 สร้าง resource ที่สองคือ posts](#บทที่-29-สร้าง-resource-ที่สองคือ-posts)
- [บทที่ 30 ความสัมพันธ์ระหว่าง users และ posts](#บทที่-30-ความสัมพันธ์ระหว่าง-users-และ-posts)

### บทที่ 31 ถึง 45

- [บทที่ 31 pagination sorting filtering](#บทที่-31-pagination-sorting-filtering)
- [บทที่ 32 search endpoint](#บทที่-32-search-endpoint)
- [บทที่ 33 response serialization และ orm mode](#บทที่-33-response-serialization-และ-orm-mode)
- [บทที่ 34 Middleware](#บทที่-34-middleware)
- [บทที่ 35 CORS](#บทที่-35-cors)
- [บทที่ 36 Background tasks](#บทที่-36-background-tasks)
- [บทที่ 37 File upload](#บทที่-37-file-upload)
- [บทที่ 38 Form data](#บทที่-38-form-data)
- [บทที่ 39 Static files และ templates ภาพรวม](#บทที่-39-static-files-และ-templates-ภาพรวม)
- [บทที่ 40 Logging ใน FastAPI](#บทที่-40-logging-ใน-fastapi)
- [บทที่ 41 จัดการ error กลางทั้งระบบ](#บทที่-41-จัดการ-error-กลางทั้งระบบ)
- [บทที่ 42 Testing ด้วย pytest และ TestClient](#บทที่-42-testing-ด้วย-pytest-และ-testclient)
- [บทที่ 43 แยกฐานข้อมูล test ออกจากฐานข้อมูลจริง](#บทที่-43-แยกฐานข้อมูล-test-ออกจากฐานข้อมูลจริง)
- [บทที่ 44 Alembic migration พื้นฐาน](#บทที่-44-alembic-migration-พื้นฐาน)
- [บทที่ 45 สร้าง CRUD ครบทั้ง users และ posts แบบ production style](#บทที่-45-สร้าง-crud-ครบทั้ง-users-และ-posts-แบบ-production-style)

### บทที่ 46 ถึง 60

- [บทที่ 46 Async route กับ Sync route ต่างกันอย่างไร](#บทที่-46-async-route-กับ-sync-route-ต่างกันอย่างไร)
- [บทที่ 47 SQLAlchemy session ที่ควรรู้](#บทที่-47-sqlalchemy-session-ที่ควรรู้)
- [บทที่ 48 Transaction และ rollback](#บทที่-48-transaction-และ-rollback)
- [บทที่ 49 Repository pattern แบบไม่ซับซ้อนเกินไป](#บทที่-49-repository-pattern-แบบไม่ซับซ้อนเกินไป)
- [บทที่ 50 Service layer](#บทที่-50-service-layer)
- [บทที่ 51 แยก business rule ออกจาก router](#บทที่-51-แยก-business-rule-ออกจาก-router)
- [บทที่ 52 Soft delete และ hard delete](#บทที่-52-soft-delete-และ-hard-delete)
- [บทที่ 53 Timestamp created_at updated_at](#บทที่-53-timestamp-created_at-updated_at)
- [บทที่ 54 Index และ unique constraint](#บทที่-54-index-และ-unique-constraint)
- [บทที่ 55 One-to-many และ foreign key](#บทที่-55-one-to-many-และ-foreign-key)
- [บทที่ 56 สร้าง comment resource เพิ่ม](#บทที่-56-สร้าง-comment-resource-เพิ่ม)
- [บทที่ 57 Nested response](#บทที่-57-nested-response)
- [บทที่ 58 API versioning เบื้องต้น](#บทที่-58-api-versioning-เบื้องต้น)
- [บทที่ 59 OpenAPI docs และการปรับ metadata](#บทที่-59-openapi-docs-และการปรับ-metadata)
- [บทที่ 60 Deployment checklist](#บทที่-60-deployment-checklist)

### บทที่ 61 ถึง 75

- [บทที่ 61 Docker Compose สำหรับ FastAPI และ PostgreSQL](#บทที่-61-docker-compose-สำหรับ-fastapi-และ-postgresql)
- [บทที่ 62 ตัวอย่างไฟล์ env และ settings](#บทที่-62-ตัวอย่างไฟล์-env-และ-settings)
- [บทที่ 63 Security checklist](#บทที่-63-security-checklist)
- [บทที่ 64 Rate limiting ภาพรวม](#บทที่-64-rate-limiting-ภาพรวม)
- [บทที่ 65 Health check endpoint](#บทที่-65-health-check-endpoint)
- [บทที่ 66 Readiness และ liveness แบบง่าย](#บทที่-66-readiness-และ-liveness-แบบง่าย)
- [บทที่ 67 Performance เบื้องต้น](#บทที่-67-performance-เบื้องต้น)
- [บทที่ 68 การเขียน README ให้โปรเจกต์ API](#บทที่-68-การเขียน-readme-ให้โปรเจกต์-api)
- [บทที่ 69 การใช้ curl ทดสอบทุก method](#บทที่-69-การใช้-curl-ทดสอบทุก-method)
- [บทที่ 70 การใช้ HTTPie หรือ Postman แนวคิดเดียวกัน](#บทที่-70-การใช้-httpie-หรือ-postman-แนวคิดเดียวกัน)
- [บทที่ 71 โจทย์ฝึกหัด users api](#บทที่-71-โจทย์ฝึกหัด-users-api)
- [บทที่ 72 โจทย์ฝึกหัด posts api](#บทที่-72-โจทย์ฝึกหัด-posts-api)
- [บทที่ 73 Mini project blog API](#บทที่-73-mini-project-blog-api)
- [บทที่ 74 สรุปโครงสร้างไฟล์สุดท้าย](#บทที่-74-สรุปโครงสร้างไฟล์สุดท้าย)
- [บทที่ 75 สรุปสุดท้ายและแนวทางต่อยอด](#บทที่-75-สรุปสุดท้ายและแนวทางต่อยอด)

### ภาคผนวก

- [ภาคผนวก A requirements ตัวอย่าง](#ภาคผนวก-a-requirements-ตัวอย่าง)
- [ภาคผนวก B pyproject.toml ตัวอย่าง](#ภาคผนวก-b-pyprojecttoml-ตัวอย่าง)
- [ภาคผนวก C โครงสร้างไฟล์รวม](#ภาคผนวก-c-โครงสร้างไฟล์รวม)
- [ภาคผนวก D โค้ดรวมเวอร์ชันย่อ](#ภาคผนวก-d-โค้ดรวมเวอร์ชันย่อ)
- [ภาคผนวก E ตาราง HTTP method](#ภาคผนวก-e-ตาราง-http-method)
- [ภาคผนวก F ตาราง status code](#ภาคผนวก-f-ตาราง-status-code)
- [ภาคผนวก G คำศัพท์สำคัญ](#ภาคผนวก-g-คำศัพท์สำคัญ)

## วิธีใช้เอกสารนี้

1. อ่านตามลำดับ
2. สร้างโปรเจกต์จริงตามไปพร้อมกัน
3. อย่าข้ามบทฐานข้อมูล
4. อย่าข้ามบท schema
5. อย่าข้ามบท auth ถ้าจะทำงานจริง
6. รันโค้ดทุกช่วง
7. ลองยิง API ทุก method ด้วยตัวเอง
8. เปรียบเทียบ request body และ response body ทุกครั้ง

## สิ่งที่คุณจะได้จากเอกสารนี้

- เข้าใจ FastAPI ตั้งแต่พื้นฐาน
- เข้าใจการสร้าง REST API
- ใช้ PostgreSQL กับ FastAPI ได้
- ใช้ SQLAlchemy ORM ได้
- เข้าใจ Pydantic schema
- ใช้ GET POST PUT PATCH DELETE ได้ครบ
- เข้าใจ auth และ JWT พื้นฐาน
- เขียน test ให้ API ได้
- แยกโครงสร้างโปรเจกต์แบบใช้งานจริงได้

## ภาพรวมเทคโนโลยีที่ใช้

### FastAPI

framework สำหรับสร้าง API ด้วย Python

### Uvicorn

ASGI server สำหรับรัน FastAPI

### SQLAlchemy

ORM สำหรับจัดการฐานข้อมูล

### PostgreSQL

ฐานข้อมูล relational ที่นิยมมาก

### Pydantic

ใช้ตรวจสอบและ serialize ข้อมูล

### Alembic

ใช้จัดการ migration ของฐานข้อมูล

### pytest

ใช้เขียน test

## โครงสร้างโปรเจกต์ตัวอย่าง

```text
fastapi-thai-app/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   └── comment.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   └── auth.py
│   ├── crud/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── post.py
│   │   └── comment.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── user_service.py
│   │   ├── auth_service.py
│   │   └── post_service.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── users.py
│   │   ├── posts.py
│   │   ├── auth.py
│   │   └── comments.py
│   ├── dependencies.py
│   ├── security.py
│   ├── middleware.py
│   └── exceptions.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_users.py
│   ├── test_posts.py
│   └── test_auth.py
├── alembic/
├── .env
├── .env.example
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## บทที่ 1 FastAPI คืออะไร

FastAPI คือ framework สำหรับสร้าง web API ด้วย Python

ชื่อของมันมาจากความเร็ว

ทั้งความเร็วในการเขียน

และความเร็วในการรัน

### จุดเด่น

1. เขียน route ง่าย
2. ใช้ type hint ได้ชัด
3. มี automatic docs
4. ทำ validation ได้ดี
5. เหมาะกับงาน API สมัยใหม่

### FastAPI เหมาะกับใคร

- backend developer
- Python developer
- คนที่ทำ internal API
- คนที่ทำ microservice
- คนที่ทำระบบ backend สำหรับ mobile และ frontend

### สิ่งที่ควรรู้ก่อนเรียน

1. Python พื้นฐาน
2. function
3. class
4. package
5. virtual environment
6. database พื้นฐาน
7. HTTP method พื้นฐาน

### FastAPI ทำงานบนแนวคิดอะไร

FastAPI ใช้แนวคิด ASGI

มี router

มี dependency injection

มี schema validation

และทำ OpenAPI docs ให้อัตโนมัติ

### เราจะทำอะไรในเอกสารนี้

1. สร้าง API สำหรับ users
2. สร้าง API สำหรับ posts
3. สร้าง API สำหรับ comments
4. ทำ auth ด้วย JWT
5. ใช้ PostgreSQL
6. ใช้ SQLAlchemy ORM
7. ทำ migration
8. ทำ test

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 2 เตรียมเครื่องมือและสภาพแวดล้อม

เริ่มจากการเตรียมเครื่องมือให้ถูกก่อน

เพราะถ้าพื้นฐานสภาพแวดล้อมไม่ดี

คุณจะเสียเวลามากกับปัญหาที่ไม่เกี่ยวกับ FastAPI เลย

### เครื่องมือที่ควรมี

1. Python
2. PostgreSQL
3. Terminal
4. Editor เช่น VS Code
5. Git

### สร้างโฟลเดอร์โปรเจกต์

```bash
mkdir fastapi-thai-app
cd fastapi-thai-app
```

### สร้าง virtual environment

```bash
python -m venv .venv
```

### เปิดใช้งาน

```bash
source .venv/bin/activate
```

### อัปเกรด pip

```bash
python -m pip install --upgrade pip
```

### ติดตั้ง package หลัก

```bash
python -m pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic pydantic-settings python-jose passlib[bcrypt] python-multipart alembic pytest httpx
```

### ทำไม package เหล่านี้สำคัญ

- `fastapi` คือ framework
- `uvicorn` คือ server
- `sqlalchemy` คือ ORM
- `psycopg2-binary` คือ PostgreSQL driver
- `pydantic` คือ schema validation
- `pydantic-settings` คือ settings management
- `python-jose` ใช้สร้างและตรวจ JWT
- `passlib[bcrypt]` ใช้ hash password
- `python-multipart` ใช้กับ form data และ file upload
- `alembic` ใช้ migration
- `pytest` ใช้ทดสอบ
- `httpx` ใช้ช่วยทดสอบ request

### สร้าง requirements

```bash
python -m pip freeze > requirements.txt
```

### แบบฝึกหัด

1. สร้าง virtual environment
2. ติดตั้ง package หลักให้ครบ
3. export requirements
4. ตรวจว่า `python -m pip list` แสดง package ที่ติดตั้งแล้ว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 3 สร้างโปรเจกต์แรก

ตอนนี้เราจะเริ่มจากแอป FastAPI แบบเล็กที่สุดก่อน

ยังไม่ใช้ฐานข้อมูล

ยังไม่แยกไฟล์มาก

เป้าหมายคือให้เห็นภาพเร็ว

### สร้างโฟลเดอร์แอป

```bash
mkdir -p app
touch app/__init__.py
touch app/main.py
```

### ใส่โค้ดแรกใน `app/main.py`

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "hello fastapi"}
```

### อธิบายโค้ด

- `FastAPI()` สร้างแอปหลัก
- `@app.get("/")` คือ route แบบ GET
- `read_root()` คือ handler
- return dict แล้ว FastAPI จะแปลงเป็น JSON ให้อัตโนมัติ

### รูปแบบ response

```json
{
  "message": "hello fastapi"
}
```

### สิ่งที่ควรสังเกต

1. คุณไม่ต้องสร้าง response object เองในเคสง่าย ๆ
2. dict ธรรมดาก็เพียงพอ
3. decorator บอกว่า route นี้ตอบสนองที่ path ใดและ method ใด

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 4 รันเซิร์ฟเวอร์และทดสอบ endpoint แรก

ตอนนี้เราจะรันแอปจริง

### คำสั่งรัน

```bash
uvicorn app.main:app --reload
```

### อธิบาย

- `app.main` คือ path ของโมดูล
- `:app` คือชื่อตัวแปร FastAPI instance
- `--reload` คือให้ reload เมื่อไฟล์เปลี่ยน

### URL ที่ควรรู้

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

### `/docs` คืออะไร

เป็น Swagger UI

คุณสามารถกดทดสอบ API ได้จากหน้าเว็บนี้เลย

### `/redoc` คืออะไร

เป็นหน้าเอกสารอีกแบบหนึ่ง

อ่านง่าย

แต่ไม่ได้เน้นกดทดลองเท่า Swagger UI

### ทดสอบด้วย curl

```bash
curl http://127.0.0.1:8000/
```

### ผลลัพธ์

```json
{"message":"hello fastapi"}
```

### แบบฝึกหัด

1. รันแอปให้ขึ้น
2. เปิด `/docs`
3. ยิง request ด้วย curl
4. เปลี่ยนข้อความ response แล้วลองใหม่

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 5 เข้าใจ path operation และ HTTP method

FastAPI จัด route ด้วย method decorator

เช่น

- `@app.get`
- `@app.post`
- `@app.put`
- `@app.patch`
- `@app.delete`

### ตัวอย่างรวมทุก method

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/items")
def list_items():
    return {"method": "GET", "action": "list"}


@app.post("/items")
def create_item():
    return {"method": "POST", "action": "create"}


@app.put("/items/1")
def replace_item():
    return {"method": "PUT", "action": "replace"}


@app.patch("/items/1")
def update_item():
    return {"method": "PATCH", "action": "partial update"}


@app.delete("/items/1")
def delete_item():
    return {"method": "DELETE", "action": "delete"}
```

### ความหมายของแต่ละ method

#### GET

ใช้ดึงข้อมูล

#### POST

ใช้สร้างข้อมูลใหม่

#### PUT

ใช้แทนค่าทั้งก้อน

#### PATCH

ใช้แก้บางส่วน

#### DELETE

ใช้ลบข้อมูล

### หลักคิดแบบ REST

1. resource ควรอยู่ในรูปคำนาม
2. method บอกการกระทำ
3. path ควรสม่ำเสมอ
4. status code ควรเหมาะสม

### ตัวอย่าง naming ที่ดี

- `GET /users`
- `GET /users/{user_id}`
- `POST /users`
- `PUT /users/{user_id}`
- `PATCH /users/{user_id}`
- `DELETE /users/{user_id}`

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 6 Query parameter และ Path parameter

สองอย่างนี้ใช้บ่อยมาก

### Path parameter

ใช้เป็นส่วนหนึ่งของ URL path

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

### Query parameter

ใช้ส่งค่าเพิ่มเติมท้าย URL

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/users")
def list_users(limit: int = 10, offset: int = 0):
    return {"limit": limit, "offset": offset}
```

### ตัวอย่าง request

```text
GET /users?limit=20&offset=40
```

### ใช้ร่วมกัน

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/posts/{post_id}")
def get_post(post_id: int, include_comments: bool = False):
    return {
        "post_id": post_id,
        "include_comments": include_comments,
    }
```

### จุดที่ดีของ FastAPI

FastAPI จะอ่าน type hint และช่วย validate ค่าให้

ถ้าส่ง `post_id` ที่ไม่ใช่ตัวเลขในตัวอย่างข้างบน

ระบบจะตอบ validation error

### แบบฝึกหัด

1. สร้าง route `GET /products/{product_id}`
2. สร้าง route `GET /products?limit=5`
3. ทดสอบส่งค่าผิดชนิด

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 7 Request body ด้วย Pydantic

FastAPI ใช้ Pydantic สำหรับตรวจสอบ request body ได้อย่างสะอาด

### ตัวอย่าง schema

```python
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: int


@app.post("/users")
def create_user(payload: UserCreate):
    return payload.model_dump()
```

### ตัวอย่าง request body

```json
{
  "name": "Nok",
  "email": "nok@example.com",
  "age": 20
}
```

### ตัวอย่าง response

```json
{
  "name": "Nok",
  "email": "nok@example.com",
  "age": 20
}
```

### ข้อดี

1. schema ชัด
2. docs ขึ้นอัตโนมัติ
3. validation อัตโนมัติ
4. editor ช่วยอ่านโค้ดได้ดี

### ถ้าส่ง email ไม่ถูกต้อง

FastAPI จะตอบ `422 Unprocessable Entity`

พร้อมบอกว่าฟิลด์ไหนผิด

### แบบฝึกหัด

1. เพิ่ม field `phone`
2. ทดสอบส่ง body ที่ไม่ครบ
3. ทดสอบส่ง email ผิดรูปแบบ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 8 Response model และการควบคุมข้อมูลขาออก

อย่าส่งข้อมูลออกแบบไม่คิด

โดยเฉพาะข้อมูลที่มี password หรือ internal field

### ตัวอย่าง schema แยก create กับ read

```python
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr


@app.post("/users", response_model=UserRead)
def create_user(payload: UserCreate):
    fake_user = {
        "id": 1,
        "name": payload.name,
        "email": payload.email,
        "password": payload.password,
    }
    return fake_user
```

### ผลลัพธ์ที่ดี

response จะไม่มี password

แม้ว่า dict ภายในจะมี field นี้อยู่

### หลักสำคัญ

1. request schema ไม่จำเป็นต้องเหมือน response schema
2. ซ่อนข้อมูลที่ไม่ควรส่งกลับ
3. ใช้ response model เพื่อทำให้ contract ชัด

### แบบฝึกหัด

1. สร้าง `PostCreate`
2. สร้าง `PostRead`
3. ทดลองซ่อน field ภายใน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 9 แยกไฟล์และจัดโครงสร้างแอป

ถ้าแอปเริ่มโต

อย่าเก็บทุกอย่างใน `main.py`

### โครงสร้างขั้นต่ำ

```text
app/
├── __init__.py
├── main.py
├── routers/
│   ├── __init__.py
│   └── users.py
└── schemas/
    ├── __init__.py
    └── user.py
```

### `app/schemas/user.py`

```python
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr
```

### `app/routers/users.py`

```python
from fastapi import APIRouter

from app.schemas.user import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead)
def create_user(payload: UserCreate):
    return {
        "id": 1,
        "name": payload.name,
        "email": payload.email,
    }
```

### `app/main.py`

```python
from fastapi import FastAPI

from app.routers.users import router as users_router

app = FastAPI(title="FastAPI Thai Tutorial")

app.include_router(users_router)
```

### ประโยชน์ของการแยกไฟล์

1. หาโค้ดง่าย
2. ขยายระบบง่าย
3. ทีมทำงานพร้อมกันง่าย
4. test แยกส่วนง่าย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 10 ติดตั้งและเตรียม PostgreSQL

บทนี้สำคัญมาก

เพราะหลายคนรีบเขียน API

แต่ฐานข้อมูลยังไม่พร้อม

### แนวคิด

เราจะใช้ PostgreSQL เป็นฐานข้อมูลหลัก

### สิ่งที่ต้องมี

1. PostgreSQL server
2. database ชื่อสำหรับโปรเจกต์
3. user และ password
4. connection string

### ตัวอย่างค่าที่ใช้

- database: `fastapi_thai_db`
- user: `postgres`
- password: `postgres`
- host: `localhost`
- port: `5432`

### ตัวอย่าง connection string

```text
postgresql://postgres:postgres@localhost:5432/fastapi_thai_db
```

### ทดสอบเชื่อมต่อเชิงแนวคิด

เมื่อฐานข้อมูลพร้อม

เราจะใช้ connection string นี้ใน SQLAlchemy

### คำแนะนำ

1. อย่า hardcode ลงทุกไฟล์
2. เก็บไว้ใน environment variable หรือ `.env`
3. แยกฐานข้อมูล dev กับ test

### แบบฝึกหัด

1. สร้างฐานข้อมูลใหม่
2. จด connection string
3. เตรียม `.env` สำหรับบทถัดไป

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 11 เชื่อมต่อฐานข้อมูลด้วย SQLAlchemy

ตอนนี้เราจะสร้างไฟล์ `database.py`

### `app/database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/fastapi_thai_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()
```

### อธิบาย

- `create_engine()` สร้างตัวเชื่อมต่อฐานข้อมูล
- `sessionmaker()` สร้าง factory สำหรับ session
- `Base` ใช้เป็นฐานของ model ORM

### ทำไมต้องมี session

session คือช่องทางหลักที่ ORM ใช้คุยกับฐานข้อมูล

เช่น

- query
- add
- commit
- refresh
- delete

### จุดที่ต้องเข้าใจ

1. engine ไม่ใช่ session
2. Base ไม่ใช่ table แต่เป็นฐานสำหรับ model
3. แต่ละ request ควรใช้ session ของตัวเอง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 12 สร้าง model ตาราง users

ตอนนี้เราจะสร้างตาราง `users`

### `app/models/user.py`

```python
from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
```

### อธิบาย field

- `id` เป็น primary key
- `name` เป็นชื่อผู้ใช้
- `email` ต้องไม่ซ้ำ
- `hashed_password` เก็บรหัสผ่านที่ hash แล้ว
- `is_active` เก็บสถานะการใช้งาน

### ไฟล์ `app/models/__init__.py`

```python
from app.models.user import User
```

### สร้างตารางแบบง่ายชั่วคราว

เราจะใช้วิธีนี้ก่อนเพื่อเรียน flow

ภายหลังจะย้ายไป Alembic

### แก้ `app/main.py`

```python
from fastapi import FastAPI

from app.database import Base, engine
from app.models import User

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    return {"message": "ready"}
```

### ข้อสังเกต

`Base.metadata.create_all()` เหมาะกับการเรียนหรือโปรเจกต์เล็ก

แต่โปรเจกต์จริงควรใช้ migration

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 13 สร้าง schema สำหรับ create update read

model ORM กับ schema API ไม่ใช่สิ่งเดียวกัน

อย่าสับสน

### `app/schemas/user.py`

```python
from pydantic import BaseModel, ConfigDict, EmailStr


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    is_active: bool | None = None


class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
```

### ทำไมต้องแยกหลาย schema

1. ตอน create ต้องมี password
2. ตอน read ไม่ควรส่ง password กลับ
3. ตอน update บางฟิลด์อาจไม่จำเป็น

### `from_attributes=True` คืออะไร

ช่วยให้ Pydantic แปลงจาก ORM object ได้

### แบบฝึกหัด

1. เพิ่ม field `full_name` ถ้าต้องการ
2. ลองสร้าง `UserRead` จาก object ORM

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 14 Dependency injection สำหรับ database session

บทนี้คือหัวใจของ FastAPI กับ SQLAlchemy

### `app/dependencies.py`

```python
from collections.abc import Generator

from sqlalchemy.orm import Session

from app.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### ทำไมต้องใช้ dependency

เพราะแต่ละ request ควรได้ session ที่ถูกเปิดและปิดอย่างถูกต้อง

### ใช้ใน route

```python
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db

router = APIRouter()


@router.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    return {"db_connected": db is not None}
```

### สิ่งที่ควรจำ

1. route ไม่ควรสร้าง `SessionLocal()` ตรง ๆ ทุกครั้งเอง
2. ใช้ dependency ช่วยให้โค้ดสะอาด
3. test override dependency ได้ง่าย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 15 เขียน CRUD แรกสำหรับ users

ตอนนี้เราจะเขียน CRUD แบบพื้นฐานก่อน

เพื่อให้ flow ครบ

### `app/routers/users.py`

```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == payload.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="email already exists")

    user = User(
        name=payload.name,
        email=payload.email,
        hashed_password=payload.password,
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("", response_model=list[UserRead])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    return user
```

### สิ่งที่โค้ดยังไม่ดี

1. ยังเก็บ password ดิบ
2. ยังไม่ได้แยก crud layer
3. ยังไม่มี update และ delete

แต่บทนี้ทำให้เราเห็น flow ก่อน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 16 แยก router service crud อย่างเป็นระบบ

เมื่อ route เริ่มยาว

ให้แยกความรับผิดชอบ

### แนวแบ่งชั้น

1. router รับ request และคืน response
2. service ถือ business logic
3. crud คุยกับฐานข้อมูล
4. model แทนตาราง
5. schema แทนรูปแบบข้อมูลเข้าออก

### ตัวอย่างโฟลว์

router -> service -> crud -> db

### `app/crud/user.py`

```python
from sqlalchemy.orm import Session

from app.models.user import User


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def get_users(db: Session, limit: int = 100, offset: int = 0) -> list[User]:
    return db.query(User).offset(offset).limit(limit).all()


def create_user(db: Session, *, name: str, email: str, hashed_password: str) -> User:
    user = User(name=name, email=email, hashed_password=hashed_password, is_active=True)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
```

### `app/services/user_service.py`

```python
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.crud import user as user_crud


def create_user(db: Session, *, name: str, email: str, hashed_password: str):
    existing_user = user_crud.get_user_by_email(db, email)
    if existing_user:
        raise HTTPException(status_code=400, detail="email already exists")
    return user_crud.create_user(
        db,
        name=name,
        email=email,
        hashed_password=hashed_password,
    )
```

### router จะบางลง

```python
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.user import UserCreate, UserRead
from app.services.user_service import create_user

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user_route(payload: UserCreate, db: Session = Depends(get_db)):
    return create_user(
        db,
        name=payload.name,
        email=payload.email,
        hashed_password=payload.password,
    )
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 17 HTTP GET แบบต่าง ๆ

GET ไม่ได้มีแค่ดึงรายการอย่างเดียว

เราต้องเข้าใจหลายรูปแบบ

### GET list

```python
@router.get("", response_model=list[UserRead])
def list_users(db: Session = Depends(get_db)):
    return user_crud.get_users(db)
```

### GET by id

```python
@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    return user
```

### GET with query parameter

```python
@router.get("/search", response_model=list[UserRead])
def search_users(keyword: str, db: Session = Depends(get_db)):
    return db.query(User).filter(User.name.ilike(f"%{keyword}%")).all()
```

### GET with pagination

```python
@router.get("/page", response_model=list[UserRead])
def page_users(limit: int = 10, offset: int = 0, db: Session = Depends(get_db)):
    return db.query(User).offset(offset).limit(limit).all()
```

### หลักการของ GET

1. ไม่ควรแก้ไขข้อมูล
2. ควรอ่านง่าย
3. ควรใช้ query parameter กับการ filter

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 18 HTTP POST แบบต่าง ๆ

POST ใช้สร้างข้อมูลใหม่เป็นหลัก

### POST create user

```python
@router.post("", response_model=UserRead, status_code=201)
def create_user_route(payload: UserCreate, db: Session = Depends(get_db)):
    return create_user(
        db,
        name=payload.name,
        email=payload.email,
        hashed_password=payload.password,
    )
```

### POST register

```python
@router.post("/register", response_model=UserRead, status_code=201)
def register_user(payload: UserCreate, db: Session = Depends(get_db)):
    return create_user(
        db,
        name=payload.name,
        email=payload.email,
        hashed_password=payload.password,
    )
```

### POST login

```python
from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str
```

POST บางครั้งใช้สำหรับ action

เช่น login

เพราะเป็นการส่งข้อมูลเพื่อให้ระบบทำงานอย่างหนึ่ง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 19 HTTP PUT และ PATCH

สอง method นี้ทำให้หลายคนสับสน

### PUT

ใช้แทนค่าทั้ง resource

### PATCH

ใช้แก้เฉพาะฟิลด์ที่ส่งมา

### ตัวอย่าง schema สำหรับ update

```python
class UserReplace(BaseModel):
    name: str
    email: EmailStr
    is_active: bool


class UserPatch(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    is_active: bool | None = None
```

### PUT ตัวอย่าง

```python
@router.put("/{user_id}", response_model=UserRead)
def replace_user(user_id: int, payload: UserReplace, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    user.name = payload.name
    user.email = payload.email
    user.is_active = payload.is_active
    db.commit()
    db.refresh(user)
    return user
```

### PATCH ตัวอย่าง

```python
@router.patch("/{user_id}", response_model=UserRead)
def patch_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    data = payload.model_dump(exclude_unset=True)

    if "name" in data:
        user.name = data["name"]
    if "email" in data:
        user.email = data["email"]
    if "is_active" in data:
        user.is_active = data["is_active"]

    db.commit()
    db.refresh(user)
    return user
```

### หลักคิด

1. ถ้าเป็น replace ทั้งก้อน ใช้ PUT
2. ถ้าเป็น partial update ใช้ PATCH
3. ถ้า schema ไม่ชัด โค้ดจะงง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 20 HTTP DELETE

DELETE เป็น method สำหรับลบ resource

### ตัวอย่าง

```python
@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    db.delete(user)
    db.commit()
    return None
```

### ทำไมใช้ 204

`204 No Content` เหมาะกับกรณีลบสำเร็จและไม่มีเนื้อหาส่งกลับ

### อีกทางเลือก

บางทีมส่ง JSON กลับ

```python
@router.delete("/{user_id}")
def delete_user_verbose(user_id: int, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    db.delete(user)
    db.commit()
    return {"message": "deleted"}
```

### คำแนะนำ

เลือก style เดียวทั้งโปรเจกต์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 21 Status code และ HTTPException

HTTP status code คือภาษากลางของ API

### status code ที่ใช้บ่อย

- `200 OK`
- `201 Created`
- `204 No Content`
- `400 Bad Request`
- `401 Unauthorized`
- `403 Forbidden`
- `404 Not Found`
- `409 Conflict`
- `422 Unprocessable Entity`
- `500 Internal Server Error`

### ตัวอย่าง

```python
from fastapi import HTTPException, status


def get_user_or_404(user):
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="user not found",
        )
```

### ใช้ `status` ดีกว่าใส่เลขลอย

โค้ดอ่านง่ายกว่า

### เคสที่ควรใช้แต่ละตัว

1. create สำเร็จ ใช้ 201
2. login ไม่ผ่าน ใช้ 401
3. ไม่มีสิทธิ์ ใช้ 403
4. หา record ไม่เจอ ใช้ 404
5. ข้อมูลชน unique constraint บางกรณีใช้ 409

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 22 Validation เพิ่มเติมใน Pydantic

schema ที่ดีช่วยลด bug

### ตัวอย่าง validation

```python
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
```

### ใช้ `Field`

ช่วยกำหนดข้อจำกัดเพิ่มได้

### custom validation แนวคิด

```python
from pydantic import BaseModel, field_validator


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("name must not be blank")
        return value
```

### หลักคิด

1. validate ใกล้ schema
2. business rule บางอย่างควรอยู่ service
3. อย่าโยน validation ทั้งหมดไปไว้ที่ router

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 23 จัดการ config ด้วย environment variable

เราจะเลิก hardcode connection string

### `.env`

```env
APP_NAME=FastAPI Thai App
APP_ENV=development
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/fastapi_thai_db
SECRET_KEY=super-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### `app/config.py`

```python
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "FastAPI Thai App"
    app_env: str = "development"
    database_url: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60


settings = Settings()
```

### แก้ `app/database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings

engine = create_engine(settings.database_url)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()
```

### ประโยชน์

1. เปลี่ยนค่าตาม environment ได้
2. ไม่ต้องแก้โค้ดเมื่อต้องย้ายเครื่อง
3. ปลอดภัยกว่า hardcode

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 24 สร้างระบบ register และ login เบื้องต้น

ก่อนจะทำ JWT

เราต้องเข้าใจ flow ก่อน

### flow

1. user ส่ง email และ password มา register
2. ระบบ hash password แล้วเก็บ
3. user ส่ง email และ password มา login
4. ระบบตรวจ password
5. ถ้าถูกต้องค่อยออก token

### schema auth

```python
from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
```

### ยังไม่ออก token จริงในบทนี้

เรายังทำแค่โครงก่อน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 25 hash password อย่างถูกต้อง

ห้ามเก็บ password ดิบ

### `app/security.py`

```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
```

### ใช้ใน register

```python
from app.security import get_password_hash

hashed_password = get_password_hash(payload.password)
```

### ใช้ใน login

```python
from app.security import verify_password

if not verify_password(payload.password, user.hashed_password):
    raise HTTPException(status_code=401, detail="invalid credentials")
```

### ข้อควรจำ

1. เก็บแต่ hashed password
2. เปรียบเทียบผ่าน function verify
3. อย่าเขียน logic hash กระจายหลายไฟล์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 26 JWT authentication

ตอนนี้เราจะสร้าง token จริง

### `app/security.py` เพิ่ม

```python
from datetime import datetime, timedelta, timezone

from jose import jwt

from app.config import settings


def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )
    to_encode = {
        "sub": subject,
        "exp": expire,
    }
    return jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
```

### login service

```python
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.crud.user import get_user_by_email
from app.security import create_access_token, verify_password


def login_user(db: Session, *, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=401, detail="invalid credentials")

    if not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="invalid credentials")

    token = create_access_token(str(user.id))
    return {"access_token": token, "token_type": "bearer"}
```

### router auth

```python
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.auth_service import login_user

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    return login_user(db, email=payload.email, password=payload.password)
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 27 dependency สำหรับ current user

การได้ current user จาก token คือของพื้นฐานมาก

### `app/dependencies.py` เพิ่ม

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.config import settings
from app.crud.user import get_user_by_id

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credentials",
    )

    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        subject = payload.get("sub")
        if subject is None:
            raise credentials_exception
        user_id = int(subject)
    except (JWTError, ValueError):
        raise credentials_exception

    user = get_user_by_id(db, user_id)
    if user is None:
        raise credentials_exception

    return user
```

### ตัวอย่าง route ที่ต้อง login

```python
@router.get("/me", response_model=UserRead)
def read_me(current_user = Depends(get_current_user)):
    return current_user
```

### หลักคิด

1. token decode ใน dependency
2. route ไม่ต้องเขียนซ้ำ
3. auth logic รวมศูนย์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 28 authorization แบบ role เบื้องต้น

authentication คือการรู้ว่าใคร

authorization คือการรู้ว่าเขามีสิทธิ์อะไร

### เพิ่ม role ใน model

```python
from sqlalchemy import String

role: Mapped[str] = mapped_column(String(50), default="member")
```

### dependency ตรวจ role

```python
from fastapi import Depends, HTTPException


def require_admin(current_user = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="forbidden")
    return current_user
```

### route สำหรับ admin

```python
@router.get("/admin/users")
def admin_list_users(admin_user = Depends(require_admin), db: Session = Depends(get_db)):
    return user_crud.get_users(db)
```

### คำแนะนำ

1. แยก auth กับ authorization
2. อย่ากระจาย rule แบบสุ่ม
3. ถ้า role ซับซ้อนขึ้น ควรมี policy layer

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 29 สร้าง resource ที่สองคือ posts

users อย่างเดียวไม่พอ

เราจะเพิ่ม posts เพื่อให้เห็นความสัมพันธ์

### model `app/models/post.py`

```python
from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    owner = relationship("User", back_populates="posts")
```

### แก้ `app/models/user.py`

```python
from sqlalchemy.orm import relationship

posts = relationship("Post", back_populates="owner", cascade="all, delete-orphan")
```

### schema `app/schemas/post.py`

```python
from pydantic import BaseModel, ConfigDict


class PostCreate(BaseModel):
    title: str
    content: str


class PostRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    owner_id: int
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 30 ความสัมพันธ์ระหว่าง users และ posts

บทนี้คือ one-to-many

user หนึ่งคนมีหลาย post ได้

### ความหมาย

- ฝั่ง `users.id` เป็น primary key
- ฝั่ง `posts.owner_id` เป็น foreign key

### create post route

```python
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.models.post import Post
from app.schemas.post import PostCreate, PostRead

router = APIRouter(prefix="/posts", tags=["posts"])


@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED)
def create_post(
    payload: PostCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    post = Post(
        title=payload.title,
        content=payload.content,
        owner_id=current_user.id,
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post
```

### list posts

```python
@router.get("", response_model=list[PostRead])
def list_posts(db: Session = Depends(get_db)):
    return db.query(Post).all()
```

### get post by id

```python
@router.get("/{post_id}", response_model=PostRead)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    return post
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 31 pagination sorting filtering

API จริงต้องดึงข้อมูลแบบควบคุมได้

### pagination

```python
@router.get("", response_model=list[PostRead])
def list_posts(
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    return db.query(Post).offset(offset).limit(limit).all()
```

### sorting

```python
from sqlalchemy import desc


@router.get("/sorted", response_model=list[PostRead])
def sorted_posts(db: Session = Depends(get_db)):
    return db.query(Post).order_by(desc(Post.id)).all()
```

### filtering

```python
@router.get("/by-owner/{owner_id}", response_model=list[PostRead])
def posts_by_owner(owner_id: int, db: Session = Depends(get_db)):
    return db.query(Post).filter(Post.owner_id == owner_id).all()
```

### คำแนะนำ

1. อย่าปล่อย list endpoint ดึงทั้งหมดแบบไม่จำกัดในระบบใหญ่
2. กำหนด `limit` สูงสุดถ้าจำเป็น
3. ออกแบบ query parameter ให้สม่ำเสมอ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 32 search endpoint

การค้นหาเป็นเรื่องปกติของ API

### ค้นหา post จาก title

```python
@router.get("/search", response_model=list[PostRead])
def search_posts(keyword: str, db: Session = Depends(get_db)):
    return db.query(Post).filter(Post.title.ilike(f"%{keyword}%")).all()
```

### หลักคิด

1. คำค้นควรเป็น query parameter
2. ใช้ `ilike` เพื่อไม่สนตัวพิมพ์เล็กใหญ่ใน PostgreSQL
3. ถ้า logic ซับซ้อนให้แยก service layer

### ตัวอย่าง request

```text
GET /posts/search?keyword=fastapi
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 33 response serialization และ orm mode

ใน Pydantic รุ่นใหม่ใช้ `from_attributes=True`

แนวคิดคือให้ schema อ่านค่าจาก ORM object ได้

### ตัวอย่าง schema

```python
from pydantic import BaseModel, ConfigDict


class PostRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    owner_id: int
```

### ถ้าไม่มี config นี้

อาจแปลง ORM object ไม่ได้ตามที่ต้องการ

### หลักคิด

1. model ORM เอาไว้คุยกับฐานข้อมูล
2. schema Pydantic เอาไว้คุยกับ API
3. FastAPI ใช้ schema เพื่อ serialize response

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 34 Middleware

middleware คือโค้ดที่ครอบ request และ response

### ตัวอย่างวัดเวลา request

```python
import time

from fastapi import FastAPI, Request

app = FastAPI()


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```

### ใช้ทำอะไรได้บ้าง

1. logging
2. timing
3. trace id
4. security header บางอย่าง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 35 CORS

ถ้า frontend กับ backend อยู่คนละ origin

มักต้องตั้งค่า CORS

### ตัวอย่าง

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### คำเตือน

อย่าปล่อย `allow_origins=["*"]` แบบไม่คิดใน production ถ้ามี credential

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 36 Background tasks

บางงานไม่ควรรอใน request หลัก

เช่น

- ส่ง email
- เขียน log เพิ่มเติม
- สร้างไฟล์รายงานอย่างง่าย

### ตัวอย่าง

```python
from fastapi import BackgroundTasks, FastAPI

app = FastAPI()


def write_log(message: str):
    with open("app.log", "a", encoding="utf-8") as file:
        file.write(message + "\n")


@app.post("/notify")
def notify(background_tasks: BackgroundTasks):
    background_tasks.add_task(write_log, "notification created")
    return {"message": "queued"}
```

### หลักคิด

background task เหมาะกับงานเบา

ถ้างานหนักมากควรใช้ queue จริง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 37 File upload

FastAPI รองรับ file upload ได้

### ตัวอย่าง

```python
from fastapi import APIRouter, File, UploadFile

router = APIRouter(prefix="/files", tags=["files"])


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(content),
    }
```

### สิ่งที่ควรระวัง

1. ไฟล์ใหญ่ไม่ควรอ่านเข้าหน่วยความจำหมด
2. ควรตรวจ content type
3. ควรจำกัดขนาดไฟล์

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 38 Form data

login บางระบบอาจใช้ form data

โดยเฉพาะ flow แบบ OAuth2 password

### ตัวอย่าง

```python
from fastapi import Form


@router.post("/login-form")
def login_form(username: str = Form(...), password: str = Form(...)):
    return {"username": username}
```

### ใช้เมื่อไร

1. รับค่าจาก form submit
2. ทำ integration กับเครื่องมือบางแบบ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 39 Static files และ templates ภาพรวม

FastAPI ใช้ทำ API เป็นหลัก

แต่ก็สามารถเสิร์ฟไฟล์ static หรือใช้ template ได้

### ตัวอย่างแนวคิด

```python
from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")
```

### หมายเหตุ

ในเอกสารนี้เราจะโฟกัส API มากกว่า

แต่ควรรู้ว่ามีความสามารถนี้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 40 Logging ใน FastAPI

ระบบจริงต้องมี logging

### ตัวอย่างง่าย

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logger = logging.getLogger(__name__)


def do_something():
    logger.info("doing something")
```

### ใช้ใน route

```python
@router.get("/logs-demo")
def logs_demo():
    logger.info("logs demo called")
    return {"message": "logged"}
```

### หลักคิด

1. ใช้ level ให้เหมาะ
2. อย่า log secret
3. ให้ log อ่านแล้วรู้บริบท

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 41 จัดการ error กลางทั้งระบบ

บางครั้งเราอยากให้ response error มีรูปแบบเดียวกัน

### ตัวอย่าง custom exception

```python
class AppException(Exception):
    def __init__(self, message: str, code: str = "app_error"):
        self.message = message
        self.code = code
```

### handler

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=400,
        content={
            "error": {
                "code": exc.code,
                "message": exc.message,
            }
        },
    )
```

### route ตัวอย่าง

```python
@app.get("/error-demo")
def error_demo():
    raise AppException("something went wrong")
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 42 Testing ด้วย pytest และ TestClient

API ที่ไม่มี test ดูแลยากมาก

### `tests/test_main.py`

```python
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "ready"}
```

### รัน

```bash
pytest
```

### ทดสอบ users create

```python
def test_create_user():
    response = client.post(
        "/users",
        json={
            "name": "Ann",
            "email": "ann@example.com",
            "password": "secret123",
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Ann"
    assert body["email"] == "ann@example.com"
```

### หมายเหตุ

ตัวอย่างนี้ยังพึ่งฐานข้อมูลจริง

บทถัดไปจะแยก test database

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 43 แยกฐานข้อมูล test ออกจากฐานข้อมูลจริง

การทดสอบไม่ควรยิงฐานข้อมูล production

แม้แต่ development database ก็ไม่ควรใช้ปนกันมั่ว

### แนวคิด

1. สร้าง test database แยก
2. override dependency `get_db`
3. setup และ teardown ตารางในการทดสอบ

### `tests/conftest.py`

```python
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.dependencies import get_db
from app.main import app

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/fastapi_thai_test_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
```

### ทดสอบด้วย fixture

```python
def test_create_user(client):
    response = client.post(
        "/users",
        json={
            "name": "Test",
            "email": "test@example.com",
            "password": "secret123",
        },
    )
    assert response.status_code == 201
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 44 Alembic migration พื้นฐาน

การใช้ `create_all()` ไม่เหมาะกับระบบจริงระยะยาว

Alembic ช่วยให้เราจัดการ schema change อย่างเป็นระบบ

### เริ่มต้น

```bash
alembic init alembic
```

### ตั้งค่าใน `alembic.ini`

```ini
sqlalchemy.url = postgresql://postgres:postgres@localhost:5432/fastapi_thai_db
```

### import metadata ใน `alembic/env.py`

```python
from app.database import Base
from app.models import User, Post

target_metadata = Base.metadata
```

### สร้าง revision

```bash
alembic revision --autogenerate -m "create users and posts tables"
```

### migrate

```bash
alembic upgrade head
```

### ประโยชน์

1. schema change ถูก track
2. ทีมทำงานร่วมกันได้
3. deploy ง่ายขึ้น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 45 สร้าง CRUD ครบทั้ง users และ posts แบบ production style

บทนี้รวมหลายสิ่งเข้าด้วยกัน

### users router ตัวอย่าง

```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.crud import user as user_crud
from app.dependencies import get_db
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.security import get_password_hash

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserRead])
def list_users(limit: int = 10, offset: int = 0, db: Session = Depends(get_db)):
    return user_crud.get_users(db, limit=limit, offset=offset)


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    return user


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    existing = user_crud.get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="email already exists")

    return user_crud.create_user(
        db,
        name=payload.name,
        email=payload.email,
        hashed_password=get_password_hash(payload.password),
    )


@router.patch("/{user_id}", response_model=UserRead)
def patch_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    data = payload.model_dump(exclude_unset=True)

    if "name" in data:
        user.name = data["name"]
    if "email" in data:
        user.email = data["email"]
    if "password" in data:
        user.hashed_password = get_password_hash(data["password"])
    if "is_active" in data:
        user.is_active = data["is_active"]

    db.commit()
    db.refresh(user)
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    db.delete(user)
    db.commit()
    return None
```

### posts router ตัวอย่าง

```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.models.post import Post
from app.schemas.post import PostCreate, PostRead, PostUpdate

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("", response_model=list[PostRead])
def list_posts(limit: int = 10, offset: int = 0, db: Session = Depends(get_db)):
    return db.query(Post).offset(offset).limit(limit).all()


@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED)
def create_post(
    payload: PostCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    post = Post(title=payload.title, content=payload.content, owner_id=current_user.id)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@router.get("/{post_id}", response_model=PostRead)
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    return post


@router.patch("/{post_id}", response_model=PostRead)
def patch_post(
    post_id: int,
    payload: PostUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="forbidden")

    data = payload.model_dump(exclude_unset=True)
    if "title" in data:
        post.title = data["title"]
    if "content" in data:
        post.content = data["content"]

    db.commit()
    db.refresh(post)
    return post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="forbidden")

    db.delete(post)
    db.commit()
    return None
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 46 Async route กับ Sync route ต่างกันอย่างไร

FastAPI รองรับทั้ง `def` และ `async def`

### sync route

```python
@app.get("/sync")
def sync_route():
    return {"type": "sync"}
```

### async route

```python
@app.get("/async")
async def async_route():
    return {"type": "async"}
```

### เลือกแบบไหนดี

ถ้าคุณใช้ SQLAlchemy แบบ sync ปกติ

การใช้ `def` ก็เพียงพอ

### อย่าสับสน

`async def` ไม่ได้ทำให้ทุกอย่างเร็วขึ้นอัตโนมัติ

ต้องดู stack ที่ใช้ด้วย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 47 SQLAlchemy session ที่ควรรู้

session คือ unit of work

### การใช้งานพื้นฐาน

```python
db.add(obj)
db.commit()
db.refresh(obj)
```

### ความหมาย

- `add` เพิ่ม object เข้า session
- `commit` ส่ง transaction ไปฐานข้อมูล
- `refresh` โหลดข้อมูลล่าสุดกลับมา

### query

```python
user = db.query(User).filter(User.id == 1).first()
```

### ระวังอะไร

1. อย่าใช้ session ข้าม request
2. ปิด session ให้ถูก
3. ถ้า transaction ล้มเหลว บางกรณีต้อง rollback

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 48 Transaction และ rollback

เมื่อ commit fail

เราควร rollback

### ตัวอย่าง

```python
from sqlalchemy.exc import IntegrityError


def create_user_safe(db: Session, user: User):
    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        raise
```

### ทำไม rollback สำคัญ

session จะอยู่ในสถานะผิดพลาดหลัง commit fail

ถ้าไม่ rollback อาจใช้งานต่อไม่ได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 49 Repository pattern แบบไม่ซับซ้อนเกินไป

บางทีมชอบ repository pattern

แต่ไม่ควรทำให้โปรเจกต์ซับซ้อนเกินเหตุ

### ตัวอย่าง repository ง่าย

```python
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> User | None:
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_email(self, email: str) -> User | None:
        return self.db.query(User).filter(User.email == email).first()

    def list(self, limit: int = 10, offset: int = 0) -> list[User]:
        return self.db.query(User).offset(offset).limit(limit).all()
```

### ใช้เมื่อไร

1. อยากห่อ database access ให้เป็นวัตถุ
2. มีหลาย implementation
3. อยาก test/mock บางชั้นง่ายขึ้น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 50 Service layer

service layer ช่วยเก็บ business rule

### ตัวอย่าง

```python
from fastapi import HTTPException


class UserService:
    def __init__(self, repo):
        self.repo = repo

    def register_user(self, *, name: str, email: str, hashed_password: str):
        existing = self.repo.get_by_email(email)
        if existing:
            raise HTTPException(status_code=400, detail="email already exists")
        return self.repo.create(name=name, email=email, hashed_password=hashed_password)
```

### ประโยชน์

1. rule ไม่กระจายอยู่ route
2. test logic ง่ายขึ้น
3. เปลี่ยน database layer ได้ง่ายขึ้น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 51 แยก business rule ออกจาก router

router ควรบาง

### router ที่ดี

```python
@router.post("/register", response_model=UserRead, status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    return register_user_service(db, payload)
```

### router ที่ไม่ดี

ใส่ทุกอย่างในฟังก์ชันเดียว

- validate
- hash
- เช็ก duplicate
- commit
- สร้าง token
- log

### หลักคิด

แยกสิ่งที่เปลี่ยนด้วยเหตุผลต่างกันออกจากกัน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 52 Soft delete และ hard delete

บางระบบไม่อยากลบจริง

### hard delete

ลบแถวจริงจากฐานข้อมูล

### soft delete

แค่ mark ว่าถูกลบแล้ว

### ตัวอย่าง soft delete field

```python
from sqlalchemy import Boolean

is_deleted: Mapped[bool] = mapped_column(Boolean, default=False)
```

### soft delete route

```python
@router.delete("/{user_id}")
def soft_delete_user(user_id: int, db: Session = Depends(get_db)):
    user = user_crud.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    user.is_deleted = True
    db.commit()
    return {"message": "soft deleted"}
```

### คำแนะนำ

ถ้าใช้ soft delete

ต้องระวัง query ทุกจุดให้กรอง record ที่ลบแล้วด้วย

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 53 Timestamp created_at updated_at

ข้อมูลจริงมักต้องมีเวลาสร้างและเวลาแก้ไขล่าสุด

### ตัวอย่าง

```python
from datetime import datetime

from sqlalchemy import DateTime, func

created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
updated_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    server_default=func.now(),
    onupdate=func.now(),
)
```

### ประโยชน์

1. debug ได้ง่าย
2. audit ได้ง่าย
3. เรียงข้อมูลตามเวลาได้

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 54 Index และ unique constraint

ฐานข้อมูลที่ดีต้องคิดเรื่อง performance และ data integrity

### ตัวอย่าง

```python
email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
```

### index ช่วยอะไร

ช่วยให้ค้นหาเร็วขึ้นในคอลัมน์ที่ query บ่อย

### unique ช่วยอะไร

ป้องกันข้อมูลซ้ำในระดับฐานข้อมูล

### หลักคิด

1. validation ในแอปอย่างเดียวไม่พอ
2. unique constraint ใน DB สำคัญ
3. index มากเกินไปก็มีต้นทุนตอนเขียนข้อมูล

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 55 One-to-many และ foreign key

เราจะสรุปความสัมพันธ์อีกครั้ง

### ตัวอย่าง

```python
owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
owner = relationship("User", back_populates="posts")
```

### ฝั่ง user

```python
posts = relationship("Post", back_populates="owner", cascade="all, delete-orphan")
```

### ผลที่ได้

1. เข้าถึง `post.owner` ได้
2. เข้าถึง `user.posts` ได้
3. ORM ช่วยจัดการ object relation

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 56 สร้าง comment resource เพิ่ม

เพื่อให้ API ครบขึ้น

เราจะเพิ่ม comments

### model `comment.py`

```python
from sqlalchemy import ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey("posts.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    post = relationship("Post", back_populates="comments")
    user = relationship("User")
```

### เพิ่มใน `post.py`

```python
comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
```

### schema

```python
from pydantic import BaseModel, ConfigDict


class CommentCreate(BaseModel):
    content: str


class CommentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    content: str
    post_id: int
    user_id: int
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 57 Nested response

บางครั้งเราอยากได้ owner หรือ comments มาพร้อม post

### schema nested

```python
from pydantic import BaseModel, ConfigDict


class UserMini(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str


class CommentMini(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    content: str
    user_id: int


class PostDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    owner: UserMini
    comments: list[CommentMini]
```

### route

```python
@router.get("/{post_id}/detail", response_model=PostDetail)
def get_post_detail(post_id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    return post
```

### ข้อควรระวัง

1. nested response มากเกินไปอาจหนัก
2. ควรคิดเรื่อง eager loading ถ้าจำเป็น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 58 API versioning เบื้องต้น

ถ้าระบบโต

การ version API จะสำคัญ

### ตัวอย่าง

```python
api_v1 = APIRouter(prefix="/api/v1")

api_v1.include_router(users_router)
api_v1.include_router(posts_router)

app.include_router(api_v1)
```

### ประโยชน์

1. เปลี่ยน API โดยไม่ทำลาย client เก่า
2. จัดการการเปลี่ยนแปลงได้เป็นระบบ

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 59 OpenAPI docs และการปรับ metadata

FastAPI generate docs ให้โดยอัตโนมัติ

### ตัวอย่าง

```python
app = FastAPI(
    title="FastAPI Thai Tutorial",
    description="API tutorial with PostgreSQL and SQLAlchemy",
    version="1.0.0",
)
```

### กำหนด tags metadata

```python
tags_metadata = [
    {"name": "users", "description": "Operations with users"},
    {"name": "posts", "description": "Operations with posts"},
    {"name": "auth", "description": "Authentication endpoints"},
]

app = FastAPI(openapi_tags=tags_metadata)
```

### ประโยชน์

1. docs อ่านง่าย
2. ทีม frontend ใช้งานง่าย
3. contract ชัดขึ้น

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 60 Deployment checklist

ก่อน deploy ต้องคิดมากกว่าแค่รันได้

### checklist

1. ปิด debug mode
2. ตั้ง secret key จริง
3. แยก environment ให้ถูก
4. ใช้ migration
5. ตั้งค่า CORS ให้พอดี
6. ไม่ log secret
7. เปิด health endpoint
8. ตรวจ connection pool
9. มี backup database
10. มี monitoring ขั้นพื้นฐาน

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 61 Docker Compose สำหรับ FastAPI และ PostgreSQL

บทนี้ช่วยให้คุณรันระบบได้ง่ายขึ้น

### `docker-compose.yml`

```yaml
version: "3.9"

services:
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: fastapi_thai_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  api:
    build: .
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    volumes:
      - .:/app
    ports:
      - "8000:8000"
    depends_on:
      - db
    environment:
      DATABASE_URL: postgresql://postgres:postgres@db:5432/fastapi_thai_db

volumes:
  postgres_data:
```

### ประโยชน์

1. ทีมเปิดใช้งานง่าย
2. สภาพแวดล้อมสม่ำเสมอ
3. พึ่ง local setup น้อยลง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 62 ตัวอย่างไฟล์ env และ settings

### `.env.example`

```env
APP_NAME=FastAPI Thai App
APP_ENV=development
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/fastapi_thai_db
SECRET_KEY=change-me
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### แนวคิด

1. ใส่ตัวอย่างแต่ไม่ใส่ secret จริง
2. ให้คนอื่น clone แล้วเริ่มได้เร็ว

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 63 Security checklist

### รายการสำคัญ

1. hash password
2. ใช้ HTTPS ใน production
3. จำกัด CORS
4. ไม่เปิดเผย stack trace ต่อ client
5. จัดการ token หมดอายุ
6. แยก role และ permission
7. ตรวจ input
8. ใช้ parameterized query ผ่าน ORM
9. อัปเดต dependency

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 64 Rate limiting ภาพรวม

FastAPI เองไม่ได้ให้ rate limiting เต็มรูปแบบมาในแกนหลัก

แต่แนวคิดสำคัญคือ

1. ป้องกัน abuse
2. ป้องกัน brute force login
3. ป้องกัน resource exhaustion

### วิธีทำเชิงแนวคิด

- ทำผ่าน reverse proxy
- ทำผ่าน API gateway
- ทำผ่าน middleware หรือ package เฉพาะทาง

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 65 Health check endpoint

health endpoint สำคัญสำหรับระบบจริง

### ตัวอย่าง

```python
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health():
    return {"status": "ok"}
```

### health พร้อม database

```python
from sqlalchemy import text


@router.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 66 Readiness และ liveness แบบง่าย

แนวคิดนี้มาจากการ deploy และ orchestration

### liveness

บอกว่าแอปยังไม่ตาย

### readiness

บอกว่าแอปรับงานได้หรือยัง

### ตัวอย่าง

```python
@router.get("/live")
def live():
    return {"status": "alive"}


@router.get("/ready")
def ready(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ready"}
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 67 Performance เบื้องต้น

เรื่อง performance ต้องดูจากข้อมูลจริง

แต่หลักพื้นฐานมีดังนี้

1. ใส่ index ให้คอลัมน์ที่ query บ่อย
2. จำกัด response size
3. ใช้ pagination
4. อย่า nested response หนักเกินจำเป็น
5. ระวัง N+1 query
6. ทำ profiling ก่อน optimize

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 68 การเขียน README ให้โปรเจกต์ API

README ที่ดีช่วยคนในทีมมาก

### ควรมีอะไร

1. ภาพรวมโปรเจกต์
2. วิธีติดตั้ง
3. วิธีตั้งค่า `.env`
4. วิธีรัน
5. วิธี migrate
6. วิธีทดสอบ
7. URL docs

### ตัวอย่างหัวข้อ

```md
# FastAPI Thai App

## Setup
## Run
## Database
## Migrations
## Testing
## API Docs
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 69 การใช้ curl ทดสอบทุก method

บทนี้จะรวมตัวอย่างยิง request จริง

### GET root

```bash
curl http://127.0.0.1:8000/
```

### POST create user

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ann",
    "email": "ann@example.com",
    "password": "secret123"
  }'
```

### POST login

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "ann@example.com",
    "password": "secret123"
  }'
```

### GET me

```bash
curl http://127.0.0.1:8000/users/me \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### POST create post

```bash
curl -X POST http://127.0.0.1:8000/posts \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "First Post",
    "content": "Hello FastAPI"
  }'
```

### GET list posts

```bash
curl http://127.0.0.1:8000/posts
```

### GET post by id

```bash
curl http://127.0.0.1:8000/posts/1
```

### PUT replace user

```bash
curl -X PUT http://127.0.0.1:8000/users/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ann Updated",
    "email": "ann.updated@example.com",
    "is_active": true
  }'
```

### PATCH update post

```bash
curl -X PATCH http://127.0.0.1:8000/posts/1 \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Patched Title"
  }'
```

### DELETE post

```bash
curl -X DELETE http://127.0.0.1:8000/posts/1 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 70 การใช้ HTTPie หรือ Postman แนวคิดเดียวกัน

เครื่องมือเปลี่ยนได้

แต่แนวคิดไม่เปลี่ยน

### สิ่งที่ต้องส่งให้ถูก

1. method
2. URL
3. headers
4. body
5. token

### สิ่งที่ต้องดูจาก response

1. status code
2. body
3. headers
4. error message

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 71 โจทย์ฝึกหัด users api

1. เพิ่ม endpoint `GET /users/search?keyword=...`
2. เพิ่ม endpoint `PATCH /users/{id}/deactivate`
3. เพิ่ม role field
4. เพิ่ม route เฉพาะ admin
5. เพิ่ม validation ให้ password ขั้นต่ำ 10 ตัวอักษร

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 72 โจทย์ฝึกหัด posts api

1. เพิ่ม `GET /posts/search`
2. เพิ่ม `GET /posts/by-owner/{owner_id}`
3. เพิ่ม `PATCH /posts/{id}` ที่แก้ได้เฉพาะเจ้าของ
4. เพิ่ม comments endpoint
5. เพิ่ม nested response ของ post detail

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 73 Mini project blog API

ตอนนี้เราจะสรุปภาพรวมของ API ที่คุณควรทำได้

### feature

1. register
2. login
3. me
4. create user
5. list users
6. get user
7. update user
8. delete user
9. create post
10. list posts
11. get post
12. patch post
13. delete post
14. create comment
15. list comments by post

### ลำดับการทำ

1. ตั้งค่า config
2. ตั้ง database
3. สร้าง models
4. สร้าง schemas
5. สร้าง dependencies
6. สร้าง auth
7. สร้าง users routes
8. สร้าง posts routes
9. สร้าง comments routes
10. เพิ่ม tests

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 74 สรุปโครงสร้างไฟล์สุดท้าย

```text
app/
├── main.py
├── config.py
├── database.py
├── dependencies.py
├── security.py
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── post.py
│   └── comment.py
├── schemas/
│   ├── __init__.py
│   ├── user.py
│   ├── post.py
│   ├── comment.py
│   └── auth.py
├── crud/
│   ├── __init__.py
│   ├── user.py
│   ├── post.py
│   └── comment.py
├── services/
│   ├── __init__.py
│   ├── auth_service.py
│   ├── user_service.py
│   └── post_service.py
└── routers/
    ├── __init__.py
    ├── users.py
    ├── posts.py
    ├── auth.py
    ├── comments.py
    └── health.py
```

### หลักการจัดไฟล์

1. model แยกจาก schema
2. router แยกตาม resource
3. service เก็บ business rule
4. crud เก็บ database access

[กลับไปสารบัญ](#สารบัญ)

---

## บทที่ 75 สรุปสุดท้ายและแนวทางต่อยอด

ถ้าคุณเดินตามมาถึงตรงนี้

คุณควรเข้าใจ flow หลักของ FastAPI แล้ว

### สิ่งที่คุณทำได้หลังจบเอกสารนี้

1. สร้าง FastAPI app
2. ใช้ PostgreSQL
3. ใช้ SQLAlchemy ORM
4. เขียน GET POST PUT PATCH DELETE
5. สร้าง auth ด้วย JWT
6. แยกโครงสร้างโปรเจกต์
7. เขียน test เบื้องต้น
8. ใช้ migration

### สิ่งที่ควรเรียนต่อ

1. async SQLAlchemy
2. redis
3. celery หรือ queue
4. observability
5. advanced security
6. advanced testing
7. CI/CD

### คำสรุปสำคัญ

- FastAPI เขียนง่าย แต่ระบบจริงต้องคิดเรื่องโครงสร้าง
- SQLAlchemy ช่วยจัดการฐานข้อมูล แต่ต้องเข้าใจ session และ transaction
- PostgreSQL เป็นฐานที่ดีสำหรับ API จริง
- request schema และ response schema ต้องแยกให้ชัด

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก A requirements ตัวอย่าง

```text
fastapi
uvicorn
sqlalchemy
psycopg2-binary
pydantic
pydantic-settings
python-jose
passlib[bcrypt]
python-multipart
alembic
pytest
httpx
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก B pyproject.toml ตัวอย่าง

```toml
[project]
name = "fastapi-thai-app"
version = "0.1.0"
description = "FastAPI tutorial with PostgreSQL and SQLAlchemy"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
  "fastapi",
  "uvicorn",
  "sqlalchemy",
  "psycopg2-binary",
  "pydantic",
  "pydantic-settings",
  "python-jose",
  "passlib[bcrypt]",
  "python-multipart",
  "alembic",
  "pytest",
  "httpx",
]
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก C โครงสร้างไฟล์รวม

```text
fastapi-thai-app/
├── app/
├── tests/
├── alembic/
├── .env
├── .env.example
├── requirements.txt
├── pyproject.toml
└── README.md
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก D โค้ดรวมเวอร์ชันย่อ

```python
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, ConfigDict, EmailStr
from sqlalchemy import Boolean, ForeignKey, Integer, String, Text, create_engine
from sqlalchemy.orm import Mapped, Session, declarative_base, mapped_column, relationship, sessionmaker

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/fastapi_thai_db"
SECRET_KEY = "secret"
ALGORITHM = "HS256"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    posts = relationship("Post", back_populates="owner")


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    owner = relationship("User", back_populates="posts")


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    is_active: bool


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.post("/users", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    user = User(
        name=payload.name,
        email=payload.email,
        hashed_password=pwd_context.hash(payload.password),
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
```

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก E ตาราง HTTP method

| Method | ใช้ทำอะไร |
| --- | --- |
| GET | ดึงข้อมูล |
| POST | สร้างข้อมูล |
| PUT | แทนค่าทั้งก้อน |
| PATCH | แก้บางส่วน |
| DELETE | ลบข้อมูล |

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก F ตาราง status code

| Code | ความหมาย |
| --- | --- |
| 200 | สำเร็จ |
| 201 | สร้างสำเร็จ |
| 204 | สำเร็จแต่ไม่มีข้อมูลกลับ |
| 400 | request ผิด |
| 401 | ยังไม่ยืนยันตัวตน |
| 403 | ไม่มีสิทธิ์ |
| 404 | ไม่พบข้อมูล |
| 422 | validation error |
| 500 | server error |

[กลับไปสารบัญ](#สารบัญ)

---

## ภาคผนวก G คำศัพท์สำคัญ

### route

เส้นทางของ API

### path parameter

ค่าที่อยู่ใน path

### query parameter

ค่าที่อยู่ท้าย URL

### schema

รูปแบบข้อมูล

### ORM

การแมป object กับตารางฐานข้อมูล

### migration

การจัดการการเปลี่ยนแปลง schema

### authentication

การยืนยันตัวตน

### authorization

การตรวจสอบสิทธิ์

[กลับไปสารบัญ](#สารบัญ)

เอกสารนี้จบตรงนี้

แต่ถ้าจะใช้งานจริง

ให้คุณทำโปรเจกต์จากศูนย์อีกครั้งด้วยตัวเอง

เพราะทักษะ API จะชัดขึ้นเมื่อคุณแก้ปัญหาจริง
