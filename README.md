# FastAPI Project Setup

A step-by-step guide to setting up a FastAPI project with authentication, image handling, and database migrations.

---

## Prerequisites

- Python 3.11+ installed
- `uv` CLI installed globally
- SQLite or other database for testing
- Git (optional for version control)

---

## Project Initialization

```bash
# Install uv globally if not installed
uv global setup

# Initialize a new project
uv init .




# Installing Dependencies
```

uv add fastapi

uv add python-dotenv

uv add "fastapi-users[sqlalchemy]"

uv add imagekitio

uv add unicorn[standard]

uv add aiosqlite

uv pip install "python-jose[cryptography]"

uv add "passlib[bcrypt]"

```

```

### Database Migrations (Alembic)

```
uv run alembic init alembic
uv run alembic revision --autogenerate -m "update users table"
uv run alembic upgrade head

```

uv run unicorn main:app --reload

# Or run main.py directly

uv run main.py
