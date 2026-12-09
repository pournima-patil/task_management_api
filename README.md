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
