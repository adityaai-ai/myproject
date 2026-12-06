# Northstar Commerce API

A FastAPI starter with a responsive server-rendered store dashboard, PostgreSQL persistence, and versioned API endpoints.

## Run with Docker

From this directory, start the API and PostgreSQL:

```bash
docker compose up --build -d
```

The API container waits for PostgreSQL, runs the Alembic migration, then starts the app.

- Dashboard: <http://localhost:8081/>
- API docs: <http://localhost:8081/docs>
- Health check: <http://localhost:8081/health>

Stop the containers with `docker compose down`. The `postgres_data` volume preserves database data; use `docker compose down -v` only when you intend to delete that data.

The Compose file uses development-only credentials. Change them and provide a secret through environment variables before deploying anywhere beyond a local development machine.

## API

- `GET /api/v1/users/` and `POST /api/v1/users/`
- `GET /api/v1/products/` and `POST /api/v1/products/`

The dashboard uses these endpoints to create and list records. User email addresses are unique. Product prices are stored as decimal values with two digits after the decimal point.

## Run locally

Install dependencies with `pip install -r requirements.txt`, start PostgreSQL, set `DATABASE_URL`, then run:

```bash
alembic upgrade head
uvicorn app.main:app --reload
```

Run tests with `python -m pytest`.
