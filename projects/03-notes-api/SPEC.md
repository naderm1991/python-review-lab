# Project 03: notes REST API with FastAPI

**Time:** about 1 week of evenings (this is item 1 of the learning plan) · **You write all the code yourself.**

## What to build

A small REST API for notes, with users and tags.

| Method | Path | What it does |
|---|---|---|
| POST | `/users` | Create a user |
| POST | `/notes` | Create a note (title, body, tags) |
| GET | `/notes?tag=work&page=1&per_page=20` | List notes with a filter and pagination |
| GET | `/notes/{id}` | Get one note, 404 if not found |
| PATCH | `/notes/{id}` | Update some fields |
| DELETE | `/notes/{id}` | Delete, 204 |

## Requirements

- FastAPI + Pydantic models for requests and responses; SQLite with SQLAlchemy.
- A simple API key header for auth; a user can only see their own notes.
- Validation errors return 422 with a clear message.
- `pytest` + FastAPI `TestClient`: one test per endpoint, plus "user A can't read user B's note".
- A `README` with how to run, and the auto-generated docs at `/docs`.
- A GitHub Actions workflow that runs the tests on every PR.

## Setup

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install fastapi uvicorn sqlalchemy pytest httpx
```
