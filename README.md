# Task Manager API

A REST API for managing tasks, built with FastAPI and Pydantic. Requests are validated automatically, and errors return proper HTTP status codes. Data is stored in memory.

## Tech
- Python
- FastAPI
- Pydantic
- Uvicorn

## Setup

```bash
git clone https://github.com/RaghavSharma-1109/Task-manager-api.git
cd task-manager-api
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

## Run

```bash
python -m uvicorn app:app --reload
```

The API runs at `http://127.0.0.1:8000`. FastAPI also generates interactive docs at `http://127.0.0.1:8000/docs`.

## Endpoints

| Method | Path | Description | Success |
|---|---|---|---|
| POST | `/tasks` | Create a task | 201 |
| GET | `/tasks` | List all tasks | 200 |
| GET | `/tasks/{task_id}` | Get one task by id | 200 |

### Create a task

```bash
curl -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d @sample_task.json
```

Response (201):

```json
{"id": 1, "title": "buy milk", "done": false}
```

### List tasks

```bash
curl http://127.0.0.1:8000/tasks
```

Response (200):

```json
[{"id": 1, "title": "buy milk", "done": false}]
```

### Get one task

```bash
curl http://127.0.0.1:8000/tasks/1
```

If the id doesn't exist, the API returns 404:

```json
{"detail": "No task found"}
```

A non-integer id such as `/tasks/abc` returns 422.

## Validation rules
- `title` is required and must be a string of 1 to 100 characters.
- Leading and trailing whitespace is trimmed, so a whitespace-only title is rejected.
- Extra fields (for example `done` or `id`) are rejected with 422. The server assigns `id` and always sets `done` to `false`.

## Limitations
Tasks are stored in memory, so all data is lost when the server restarts. This includes the automatic restarts that `--reload` does when you save a file.

## Roadmap (planned)
- [ ] Update and delete routes
- [ ] Persistent storage with SQLAlchemy
- [ ] Automated tests with pytest
- [ ] Authentication