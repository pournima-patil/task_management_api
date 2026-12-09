# Task Management REST API

A modular, production-structured RESTful backend API built with **Django** and **Django REST Framework (DRF)** for managing user accounts and tasks with JWT authentication, custom object-level permissions, search, filtering, ordering, pagination, and interactive Swagger/OpenAPI documentation.

---

## Tech Stack

- **Backend:** Python 3.x, Django, Django REST Framework (DRF)
- **Authentication:** JSON Web Tokens (JWT via `djangorestframework-simplejwt`)
- **Database:** SQLite / PostgreSQL / MySQL (configurable via environment variables)
- **API Documentation:** Swagger / OpenAPI (`drf-spectacular` / `drf-yasg`)
- **API Testing:** Postman

---

## Key Features

- **User Authentication (`accounts`):** User registration, login, and token refresh using JWT authentication.
- **Task Management (`tasks`):** Full CRUD operations (Create, Read, Update, Delete) for tasks.
- **Custom Permissions:** Users can only view, update, or delete their own tasks.
- **Search, Filtering & Ordering:** Filter tasks by status/priority, search by title/description, and sort results dynamically.
- **Pagination:** Structured paginated responses for large task lists.
- **Interactive API Docs:** Built-in Swagger UI and Redoc endpoints for live testing.

---

## Project Structure

```text
task_management_api/
├── accounts/              # User registration, login, and JWT authentication
├── tasks/                 # Task models, serializers, permissions, and CRUD views
├── task_management_api/   # Project settings, root URLs, and WSGI/ASGI config
├── manage.py
├── requirements.txt
└── README.md
```
Local Setup & Installation
Clone the repository

Bash
git clone [https://github.com/pournima-patil/task_management_api.git](https://github.com/pournima-patil/task_management_api.git)
cd task_management_api
Create and activate a virtual environment

Bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
Install dependencies

Bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-jose passlib[bcrypt]
Apply database migrations

Bash
python manage.py makemigrations
python manage.py migrate
Run the development server

Bash
python manage.py runserver
The API will be available at http://127.0.0.1:8000/.

