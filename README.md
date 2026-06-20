# Advanced RAG System

Advanced RAG (Retrieval-Augmented Generation) system integrating Text2SQL, Core semantic vector search, Caching, LLM Security (Guardrails), and LangGraph orchestrating agent state.

## Core Features

- **Hybrid RAG & Text2SQL**: Integrated search combining structured database queries (via PostgreSQL) and semantic retrieval (via Qdrant vector database).
- **LLM Guardrails / Security**: Prompt injection detection, input validation, and toxicity filtering.
- **Hierarchical Caching**: Advanced caching strategy powered by Upstash Redis to cache embedding vectors, SQL query results, and generated answers.
- **Robust Orchestration**: Structured routing and error correction workflows managed via LangGraph agents.
- **Performance Evaluation**: Comprehensive evaluation framework utilizing Ragas.

---

## Architecture Components

1. **FastAPI Backend (App)**: Listens on port `8000` (within container and published to host).
2. **PostgreSQL**: Internal DB on port `5432` (accessible on host at port `5433` to prevent local conflicts).
3. **Qdrant Vector Database**: Listens on ports `6333` and `6334`.
4. **Upstash Redis**: Used as the remote distributed cache provider.
5. **Streamlit UI**: Interacts with the FastAPI endpoints (exposed on port `8501`).

---

## Getting Started

### 1. Requirements
Ensure you are running **macOS** or **Linux** and have the following tools installed:
- Docker Desktop or Docker Engine
- `uv` Python package manager (recommended)
- Python 3.12

### 2. Configuration (`.env`)
Create a `.env` file in the root directory. This file is excluded from git history. Sample contents:

```env
# Database & Vector DB
DATABASE_URL=postgresql://postgres:postgres@localhost:5433/adv_rag
QDRANT_URL=http://localhost:6333

# Cache (Upstash Redis)
UPSTASH_REDIS_URL=https://your-redis-url.upstash.io
UPSTASH_REDIS_TOKEN=your_token

# LLM Providers & Keys
OPENAI_API_KEY=sk-proj-your-key-here
TAVILY_API_KEY=tvly-your-key-here

# Security
JWT_SECRET=your_jwt_private_secret_key
LOG_LEVEL=INFO
```

### 3. Spin Up Services
Deploy PostgreSQL and Qdrant in the background:
```bash
docker compose up -d
```

### 4. Setup Python Environment and Install Dependencies
Activate and configure the local environment with `uv` and `make`:
```bash
make install
```

### 5. Seed the Database & Run Migrations
Run schema migrations and populate demo users (`agent@demo.local` and `admin@demo.local`):
```bash
make seed
```

---

## Make Commands Reference

| Command | Action |
| :--- | :--- |
| `make install` | Pin Python 3.12, create virtual environment (`.venv`), and install all dependencies |
| `make sync` | Sync dependencies in virtual environment with changes in `pyproject.toml` |
| `make seed` | Prepare schema migrations and seed the user/operations tables |
| `make api` | Spin up the local FastAPI development server on port `8000` with hot-reload |
| `make streamlit` | Start the dashboard UI on port `8501` |
| `make test` | Run pytest suite |
| `make lint` | Run code quality checks |
| `make format` | Apply automatic formatting formatting |

---

## Endpoints

- **FastAPI Documentation (Swagger)**: http://localhost:8000/docs
- **Admin Health Check**: http://localhost:8000/admin/health
