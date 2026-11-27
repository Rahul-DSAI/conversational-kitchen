<p align="center">
  <img src="assets/project-banner.svg" alt="Conversational Kitchen Demo" width="100%">
</p>

# Conversational Kitchen Demo

A fully synthetic portfolio project demonstrating how a conversational food-planning assistant could be structured. It includes a small FastAPI backend, an in-memory recipe and pantry service, a mock chat endpoint, and a simple intent-routing experiment.

**This repository is a clean-room demo implementation.** It does not contain source code, configuration, credentials, data, infrastructure identifiers, deployment scripts, or proprietary materials from the original client project. All names and records are fictional.

## Features

- REST API for listing recipes and pantry items.
- Demo shopping-list generation from selected recipes.
- Mock conversational endpoint with deterministic responses.
- Lightweight intent classification using simple keyword rules.
- In-memory sample data; no external database or cloud account required.
- Unit tests for the demo API and service logic.

## Architecture

```mermaid
flowchart TD
    User[Demo Client] --> API[FastAPI]
    API --> Recipe[Recipe Service]
    API --> Pantry[Pantry Service]
    API --> Chat[Mock Chat Service]
    Chat --> Intent[Intent Router]
    Recipe --> Memory[(In-memory demo data)]
    Pantry --> Memory
```

## Project structure

```text
.
├── app/
│   ├── api/                 # HTTP routes
│   ├── models/              # Request/response schemas
│   ├── services/            # Synthetic business logic
│   └── main.py
├── assistant/               # Mock conversational endpoint
├── experiments/
│   └── intent-routing/      # Standalone routing demo
├── tests/
├── assets/
├── .env.example
├── .gitignore
└── requirements.txt
```

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to explore the API.

## Example requests

```bash
curl http://127.0.0.1:8000/recipes
curl http://127.0.0.1:8000/pantry/demo-user
```

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id":"demo-user","message":"Suggest a quick dinner"}'
```

## Run tests

```bash
pytest -q
```

## Scope and safety

- All recipes, users, identifiers, and pantry records are invented examples.
- Data is stored only in process memory and resets when the server restarts.
- There are no API keys, external service connections, cloud project identifiers, real user records, or deployment integrations.
- This is an educational scaffold, not a production-ready application.

## Suggested extensions

Add a database adapter, authentication, a real language model provider, observability, and deployment automation only with independently designed code and credentials you are authorized to use.
