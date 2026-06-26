# Intelligent Document Processing Backend

This is the FastAPI backend foundation for the Intelligent Document Processing & Contract Intelligence Platform.

## Architecture

The architecture follows a modular, production-ready structure:

- `app/api/`: Contains API routers and WebSocket manager.
- `app/core/`: Application core settings, logging, middleware, and exceptions.
- `app/db/`: Database configuration (SQLAlchemy, Engine, Session dependency).
- `app/models/`: SQLAlchemy database models.
- `app/schemas/`: Pydantic validation schemas.
- `app/services/`: Business logic and processing services (categorized).
- `app/utils/`: Utility functions.

## Setup Instructions

1. **Environment Variables**
   Copy `.env.example` to `.env` and adjust variables.
   ```bash
   cp .env.example .env
   ```

2. **Install Dependencies**
   It's recommended to use a virtual environment.
   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate
   # Linux/Mac: source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Database Setup**
   Alembic is configured for async database migrations. (Tables yet to be created).

4. **Run Server**
   Start the FastAPI development server:
   ```bash
   uvicorn app.main:app --reload
   ```
