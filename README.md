# Turf

A turf booking platform with a Django REST Framework backend and a React/Vite frontend.

## Structure

- `backend/` — Django project (`config`) with apps: `accounts`, `turfs`, `bookings`, `payments`, `reviews`, `notifications`, `analytics`
- `frontend/` — React + Vite + Tailwind CSS app
- `docs/` — project documentation

## Backend setup

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in MySQL credentials
python manage.py migrate
python manage.py runserver
```

## Frontend setup

```bash
cd frontend
npm install
npm run dev
```
