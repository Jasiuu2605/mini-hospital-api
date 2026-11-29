# Mini Hospital API

A small educational hospital request management application built with **FastAPI, Jinja2, SQLModel, and PostgreSQL**.

The project was created to explore Python backend development, server-side rendering, database migrations, and automated API testing.

## Tech Stack

- **Backend:** Python, FastAPI
- **Frontend:** Jinja2, HTML, CSS, JavaScript
- **Database:** PostgreSQL, SQLModel
- **Migrations:** Alembic
- **Testing:** pytest, FastAPI TestClient

## Features

- View hospital supply requests
- Create new requests using an HTML form
- Retrieve requests through REST API endpoints
- Approve requests asynchronously using JavaScript Fetch API
- Store and retrieve data from PostgreSQL
- Manage database schema changes with Alembic
- Validate API inputs and handle HTTP errors
- Run automated API tests with a separate test database

## Project Structure

```text
mini-hospital-api/
├── alembic/          # Database migrations
├── routers/          # FastAPI endpoints
├── services/         # Database operations
├── static/           # CSS and JavaScript
├── templates/        # Jinja2 templates
├── tests/            # Automated tests
├── database.py       # Database configuration
├── main.py           # Application entry point
└── models.py         # SQLModel models
```

## Getting Started

**1. Create a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**2. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**3. Configure PostgreSQL**

Create a local PostgreSQL database named `mini_hospital`.

By default, the application connects using:

```text
postgresql+psycopg:///mini_hospital
```

The connection can be overridden using the `DATABASE_URL` environment variable.

**4. Apply database migrations**

```bash
alembic upgrade head
```

**5. Run the application**

```bash
fastapi dev main.py
```

Open:

- Application: http://127.0.0.1:8000/requests/view
- API documentation: http://127.0.0.1:8000/docs

## Testing

Automated tests are written with pytest.

Create a separate PostgreSQL database named `mini_hospital_test` before running them.

```bash
python -m pytest -v
```

Tests cover basic API responses, input validation, and HTTP error handling.

## Project Status

**Completed — educational project.**

This application is a learning exercise, not a production-ready hospital information system.

## License

No license has been specified.