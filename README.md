# Backend - Event Registration System

REST API that allows users to create accounts, view events, and register for or cancel event registrations.

## Features

- User registration and JWT authentication
- User management with organizer and participant roles
- Event creation, retrieval, update, and deletion
- Registration, cancellation, and registration tracking
- Available capacity control
- Django administration interface
- REST API built with Django REST Framework

## Backend technologies

- Python 3.12
- Django 5.2
- Django REST Framework
- Django REST Framework Simple JWT
- SQLite

## Project structure

```text
.
|-- manage.py
|-- db.sqlite3
|-- System_inscription/
|   |-- settings.py
|   |-- urls.py
|   |-- wsgi.py
|   `-- asgi.py
|-- users/
|-- Events/
|-- Registration/
|-- requirements.txt
`-- README.md
```

## Installation

1. Install Python 3.12 or a compatible version.

2. Open the project directory:

```bash
cd c:\Users\bakar\Desktop\stage\System_inscription
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

4. Install the backend dependencies:

```bash
pip install -r requirements.txt
```

5. Apply database migrations:

```bash
python manage.py migrate
```

6. Create a superuser:

```bash
python manage.py createsuperuser
```

7. Start the development server:

```bash
python manage.py runserver
```

The backend is available at `http://127.0.0.1:8000/`.

## JWT authentication

### Registration

`POST /api/users/register/`

```json
{
  "username": "participant",
  "email": "participant@example.com",
  "password": "securepassword123",
  "is_organizer": false
}
```

### Login

`POST /api/users/login/`

```json
{
  "username": "participant",
  "password": "securepassword123"
}
```

The response contains `access` and `refresh` JWT tokens.

### Refresh token

`POST /api/users/token/refresh/`

```json
{
  "refresh": "JWT_REFRESH_TOKEN"
}
```

Send the access token in the HTTP authorization header:

```text
Authorization: Bearer JWT_ACCESS_TOKEN
```

## Main endpoints

### Users

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/users/register/` | Create an account |
| POST | `/api/users/login/` | Obtain JWT tokens |
| POST | `/api/users/token/refresh/` | Refresh the access token |
| GET | `/api/users/me/` | Retrieve the authenticated user profile |

### Events

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/events/` | List events |
| POST | `/api/events/` | Create an event (organizer only) |
| GET | `/api/events/{id}/` | Retrieve event details |
| PUT/PATCH | `/api/events/{id}/` | Update an event |
| DELETE | `/api/events/{id}/` | Delete an event |

### Registrations

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/registrations/` | List the authenticated user's registrations |
| POST | `/api/registrations/` | Register the authenticated user for an event |
| GET | `/api/registrations/{id}/` | Retrieve registration details |
| DELETE | `/api/registrations/{id}/` | Delete a registration |
| POST | `/api/registrations/{id}/cancel/` | Cancel a registration |

## Administration

The Django administration interface is available at:

`http://127.0.0.1:8000/admin/`

## Tests

Run the test suite:

```bash
python manage.py test
```

## Production notes

Before deploying to production:

1. Replace `SECRET_KEY` with a secure environment variable.
2. Set `DEBUG=False`.
3. Add authorized domain names to `ALLOWED_HOSTS`.
4. Configure a production-ready database.
5. Configure static files and HTTPS.
