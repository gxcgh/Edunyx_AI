# Edunyx AI - Video Generation Platform

A scalable web application that automatically generates educational videos and playlists from topics using AI.

## Project Structure
- `backend/`: FastAPI + SQLModel + Celery
- `frontend/`: React + Vite + Framer Motion

## Quick Start
1. **Initialize Backend**:
   ```bash
   cd backend
   export PYTHONPATH=.
   python3 init_db.py
   ```
2. **Start Services**:
   - Redis: Port 6379 (Should be running)
   - Celery: `cd backend && export PYTHONPATH=. && celery -A app.tasks.celery_app worker --loglevel=info`
   - API: `cd backend && export PYTHONPATH=. && uvicorn app.main:app --reload --port 8001`
   - Frontend: `cd frontend && npm run dev -- --port 3000`

3. **Configure AI**:
   Add `GEMINI_API_KEY` to `backend/.env`.
