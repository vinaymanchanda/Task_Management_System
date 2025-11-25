# Task Management System - FastAPI

A FastAPI-based Task Management System with PostgreSQL database, Alembic migrations, and RBAC support.

## Setup Instructions

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Create `.env` file with: `DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/taskdb`
6. Run migrations: `alembic upgrade head`
7. Start server: `uvicorn app.main:app --reload`
8. Visit: http://127.0.0.1:8000/docs

## API Endpoints

- POST /tasks/ - Create task
- GET /tasks/ - Get all tasks (paginated)
- GET /tasks/{task_id} - Get single task
- PUT /tasks/{task_id} - Update task
- DELETE /tasks/{task_id} - Delete task
- GET /health - Health check
