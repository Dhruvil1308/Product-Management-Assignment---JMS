# ProManage PRO – Advanced Product Hub

ProManage PRO is a role-aware inventory portal built with Django. It gives admins
a complete CRUD workflow (with multi-image galleries, featured spotlights, and
stock analytics) while end-users get a polished discovery experience with
search, filters, and responsive glassmorphism UI.

---

## Feature Highlights
- **Role-based experience**
  - Admins get insight cards, CRUD, gallery controls, and featured curation.
  - Authenticated users explore products in read-only mode with search/filter.
- **Smart discovery**
  - Full-text search on name and description plus category pills.
  - Featured spotlight surfaces hand-picked products with badges and stats.
- **Modern media handling**
  - Each product supports a cover photo and unlimited gallery images.
  - Gallery manager in the form enables bulk uploads/removals.
- **Inventory intelligence**
  - Per-product `stock_threshold` triggers low-stock alerts.
  - Automatic stock badges (In/Low/Out) with consistent coloring.
- **Premium UX**
  - Glassmorphism gradients, subtle animations, toast messaging,
    and responsive layouts down to mobile.

---

## Project Layout
```
product_management/
├── core/                 # Django project settings, URLs, WSGI/ASGI
├── products/             # Models, forms, views, URLs, admin
├── static/               # Global CSS/JS/assets
├── templates/            # Base + app templates
├── media/                # Uploaded media (created at runtime)
├── setup_demo_data.py    # Helper script to seed demo content
└── manage.py
```

---

## Getting Started

### 1. Prerequisites
- Python 3.11+ (other 3.x versions should work)
- pip / virtualenv
- SQLite (bundled with Python)

### 2. Installation & Run
```bash
cd product_management

# Optional virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

pip install django pillow     # or pip install -r requirements.txt

# Database migrations
python manage.py migrate

# Optional: seed demo users + products
python setup_demo_data.py

# Create a superuser if you skipped the script
python manage.py createsuperuser

# Launch the dev server
python manage.py runserver
```
Visit `http://127.0.0.1:8000/`.

### 3. Roles
- **Admin**: `is_staff=True` user. Full CRUD access + dashboard.
- **User**: regular authenticated account. Read-only experience.
- **Guest**: can browse but not modify anything.

---

## Managing Product Media
1. Attach a **cover image** via the `image` field.
2. Upload **gallery images** with the “Additional images” control (multi-select).
3. Remove gallery photos by checking them in the “Existing Gallery” grid while
   editing.
4. Detail pages automatically show a hero image plus thumbnail rail; list cards
   fall back to the first gallery image if no cover exists.

All media is written under `media/products/` (cover) and
`media/products/gallery/` (gallery). Make sure the `media/` directory is
writable in your environment.

---

## Quality Checks & Tests
There are no automated tests yet, but Django’s built-in checks keep the project
healthy:
```bash
python manage.py check
python manage.py makemigrations --check --dry-run
```
Add tests for search/filter logic or gallery syncing as you extend the app.

---

## Helpful Commands
| Action | Command |
| --- | --- |
| Start dev server | `python manage.py runserver` |
| Create superuser | `python manage.py createsuperuser` |
| Load demo data | `python setup_demo_data.py` |
| Collect static (deploy) | `python manage.py collectstatic` |

---

## Deployment Notes
- Set `DEBUG=False`, configure `ALLOWED_HOSTS`, and point `STATIC_ROOT` /
  `MEDIA_ROOT` to persistent storage.
- Serve static/media files via your web server (Nginx, etc.).
- Use Gunicorn/Uvicorn behind a reverse proxy for production.
- Swap SQLite for PostgreSQL/MySQL for multi-user deployments.

---