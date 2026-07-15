# SMHA E-Commerce Platform

A modern e-commerce backend built with **FastAPI** and **MySQL**.

## Tech Stack

- **Framework:** FastAPI
- **Database:** MySQL + SQLAlchemy ORM
- **Auth:** JWT (python-jose) + bcrypt password hashing
- **Validation:** Pydantic v2

## Project Structure

```
SMHA-Ecom/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py             # Settings from .env
│   ├── database.py           # SQLAlchemy engine & session
│   ├── core/
│   │   └── security.py       # Password hashing, JWT, auth dependency
│   ├── models/
│   │   └── user.py           # User SQLAlchemy model
│   ├── schemas/
│   │   └── user.py           # Pydantic request/response schemas
│   ├── services/
│   │   └── user_service.py   # Business logic layer
│   └── routes/
│       └── auth.py           # Auth API endpoints
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

1. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate       # Windows
   source venv/bin/activate    # macOS/Linux
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Create MySQL database:**
   ```sql
   CREATE DATABASE smha_ecom;
   ```

4. **Configure environment:**
   ```bash
   copy .env.example .env
   # Edit .env with your MySQL credentials
   ```

5. **Run the server:**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Open API docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

## API Endpoints (Phase 1)

| Method | Endpoint             | Description              | Auth     |
|--------|----------------------|--------------------------|----------|
| POST   | `/api/v1/auth/signup`| Register a new user      | No       |
| POST   | `/api/v1/auth/login` | Login & get JWT token    | No       |
| GET    | `/api/v1/auth/me`    | Get current user profile | Bearer   |
| GET    | `/health`            | Health check             | No       |
