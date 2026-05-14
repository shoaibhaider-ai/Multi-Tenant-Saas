# Multi-Tenant SaaS Backend

This is a scalable, multi-tenant SaaS backend architecture built with **FastAPI, PostgreSQL, Redis, and Celery**.

## Features
*   **Tenant Isolation**: Implemented using a shared-database, shared-schema approach with a `tenant_id` column.
*   **Authentication & Authorization**: Secure JWT authentication and Role-Based Access Control (RBAC).
*   **Asynchronous Tasks**: Celery and Redis integration for background processing.
*   **Database Migrations**: Alembic for managing database schema changes.

## Prerequisites
*   Python 3.10+
*   Docker & Docker Compose (or local PostgreSQL and Redis servers)

## Setup Instructions

1.  **Start Services**: Start PostgreSQL and Redis using Docker Compose:
    ```bash
    docker-compose up -d
    ```

2.  **Environment Setup**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # Or `venv\Scripts\activate` on Windows
    pip install -r requirements.txt
    ```

3.  **Run Migrations**:
    ```bash
    alembic upgrade head
    ```

4.  **Start the Application**:
    ```bash
    uvicorn app.main:app --reload
    ```

5.  **Start Celery Worker**:
    ```bash
    celery -A app.worker.tasks worker --loglevel=info
    ```

## API Documentation
Once the server is running, you can access the interactive API documentation at:
*   Swagger UI: http://127.0.0.1:8000/api/v1/openapi.json (or `/docs` if enabled)
