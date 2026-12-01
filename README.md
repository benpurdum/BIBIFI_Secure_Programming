# BIBIFI_Secure_Programming
Build It, Break It, Fix It project for Kent State Secure Programming, Fall 2026.

**Team Members:** Ben Purdum & Zoe Eigenbrod

This is built like an art gallery. Users can move between rooms to view different pictures. They can also view events happening in the gallery. Employees can make events and see where people move, and admins can make users, rooms, and view session history.

(All photos on the application were taken by Ben Purdum)

## How to Run the Program
in the root directory, create a file called ".env"

In the terminal, run ```python -c "import secrets; print(secrets.token_hex(32))```

In the .env file, add ```FLASK_SECRET_KEY=the_output_from_the_previous_command```

```docker compose up --build```

`database.db` is already initialized with `scheme.sql` and `seed.sql`, so you don't have to modify that.

## Tech Stack
Python 3.12, Flask, SQLite, Werkzeug, Pytest, Docker

## Architecture
Browser → Flask routes → SQL stored procedures → SQLite database

## Database
SQLite is used for the database, and has tables including:
* users
* persons
* rooms
* galleryEvents
* sessions
* auditLogs

## Roles
* Guest: Can browse galleries and view events
* Employee: Can create events and view movement log
* Admin: Can create rooms, users, and has access to all logs

## API Endpoints
* /login
* /login/logout
* /home
* /move_room
* /event_history
* /create_event
* /log
* /users
* /create_user
* /create_room
* /audit_log

## Testing
``python -m pytest tests/functional/test_routes.py``
``python -m pytest tests/security/test_security.py``

## Security Controls 
* Passwords are hashed
* SQL queries parameterized
* Routes check user roles
* User input is validated
* Audit logs
* Sessions are reset when a user logs in





