# Movie API

A RESTful backend service built with FastAPI and SQLAlchemy. Manages a movie database with full CRUD operations, automatic data validation via Pydantic, and an auto-generated interactive API documentation interface.

This project was built as the first phase of a self-directed summer roadmap focused on AI integration development.

---

## Features

- **GET** `/movies` — list all movies
- **GET** `/movies/top?limit=N` — top N movies sorted by rating (defaults to 5)
- **GET** `/movies/{title}` — search for a movie by title (case-insensitive partial match)
- **POST** `/movies` — add a new movie
- **PUT** `/movies/{movie_id}` — update a movie's rating
- **DELETE** `/movies/{movie_id}` — remove a movie

Interactive Swagger UI available at `/docs` when the server is running.

---

## Tech Stack

- **FastAPI** — modern Python web framework
- **Uvicorn** — ASGI server
- **SQLAlchemy** — ORM for database operations
- **Pydantic** — request/response data validation
- **SQLite** — lightweight file-based database

---

## Setup

Clone the repo and navigate to the project folder:

```bash
git clone <your-repo-url>
cd movie-api
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy
```

Run the server:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000` and the interactive docs at `http://127.0.0.1:8000/docs`.

---

## Example Usage

**Add a movie:**

```bash
curl -X POST "http://127.0.0.1:8000/movies" \
  -H "Content-Type: application/json" \
  -d '{"title": "Inception", "year": 2010, "director": "Christopher Nolan", "rating": 8.8}'
```

**Get top 3 movies:**

```bash
curl "http://127.0.0.1:8000/movies/top?limit=3"
```

**Update a movie's rating:**

```bash
curl -X PUT "http://127.0.0.1:8000/movies/1" \
  -H "Content-Type: application/json" \
  -d '{"rating": 9.5}'
```

---

## Project Status

✅ Phase 1 complete. Next: prompt engineering with LangChain & Gemini, then RAG with vector databases.

