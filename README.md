# LaVadamii Fullstack (Quiz 2)

React frontend + Django REST backend in a single repo. The API exposes list/detail routes for products and an API route index. Environment variables are used on both backend and frontend.

## Stack
- Backend: Django, Django REST Framework, django-cors-headers, python-dotenv
- Frontend: React (CRA), React Bootstrap, Axios

## Quick start
1. Clone the repo.
2. Backend setup
   - `cd backend`
   - Copy env template: `cp .env.example .env` (adjust secrets/origins)
   - Install deps: `pip install -r ../requirements.txt` (use your virtualenv)
   - Run migrations (product model + seed data): `python manage.py migrate`
   - Start API: `python manage.py runserver`
3. Frontend setup
   - `cd frontend`
   - Copy env template: `cp .env.example .env`
   - Install deps: `npm install`
   - Start dev server: `npm start`

## Environment variables
Backend (`backend/.env`):
```
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```
Frontend (`frontend/.env`):
```
REACT_APP_API_BASE_URL=http://127.0.0.1:8000
```

## API
- Routes index: `/` (GET)
- Products list: `/products/` (GET)
- Product detail: `/products/<id>/` (GET)

## Data model
`Product` fields: `id`, `name`, `description`, `price`, `rating`, `created_at`, `updated_at`. Seed data is loaded via migration and included in `backend/db.sqlite3`.

## Notes
- CORS uses explicit `CORS_ALLOWED_ORIGINS`; wildcard is not allowed.
- `db.sqlite3` is committed per quiz requirements.
- Virtualenv directories are ignored via `.gitignore`.
