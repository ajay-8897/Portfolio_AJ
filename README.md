# Ajay Rathore — Portfolio

A responsive personal portfolio with a standalone frontend and a small FastAPI backend for the contact form.

## Project layout

- `frontend/` — responsive HTML, CSS, and JavaScript portfolio, including the three resume projects and eight additional projects.
- `backend/` — FastAPI health check and contact-message endpoint.
- `PHOTO/` and `RESUME/` — original portrait and resume provided for the portfolio.

## Run locally

1. Start the backend in a terminal:

   ```powershell
   cd backend
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

2. In a second terminal, start the frontend from the project root:

   ```powershell
   python -m http.server 5500
   ```

3. Open `http://localhost:5500/frontend/`.

The contact form sends messages to `http://localhost:8000/api/contact`. Submitted messages are appended to `backend/data/messages.jsonl`; keep that file private and out of version control. The backend API documentation is available at `http://localhost:8000/docs`.

The visual theme pairs deep navy feature sections with soft neutral page backgrounds, white project cards, and blue accents. The project gallery adapts to screen size: three columns on wide desktop displays, two on tablets and smaller laptops, and a single column on mobile phones.
