
# IS601 Final Project – Calculation Statistics Dashboard

## Overview

This project extends the Module 14 authenticated calculation
application by introducing a user-specific statistics dashboard.

The application uses FastAPI, SQLAlchemy, PostgreSQL, and JWT
authentication. Users can register, log in, manage calculations,
and view statistics generated from their calculation history.

## Final Project Feature

The new Calculation Statistics Dashboard provides:

- Total number of saved calculations
- Average calculation result
- Most frequently used operation
- Number of unique operations used
- Calculation breakdown by operation
- Automatic updates after adding, editing, or deleting calculations
- Responsive dashboard design
- Empty history and server error handling

Statistics are generated from the authenticated user's calculation
history. Users cannot access statistics belonging to other accounts.

## Existing Features

- User registration and login
- JWT authentication
- Secure password hashing using Argon2
- BREAD (Browse, Read, Edit, Add, Delete) functionality
- PostgreSQL database persistence
- Client-side and server-side validation
- Docker containerization
- Automated testing and CI/CD
- Trivy vulnerability scanning

## Technologies

- Python 3.12
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- HTML, CSS, and JavaScript
- JWT
- Pytest
- Playwright
- Docker and Docker Compose
- GitHub Actions
- Trivy

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /register | Register a user |
| POST | /login | Authenticate and receive JWT |
| GET | /me | Retrieve authenticated user |
| GET | /calculations | Browse calculations |
| GET | /calculations/statistics | Retrieve calculation statistics |
| GET | /calculations/{id} | Read a calculation |
| POST | /calculations | Add a calculation |
| PUT | /calculations/{id} | Edit a calculation |
| DELETE | /calculations/{id} | Delete a calculation |

All calculation endpoints listed above require JWT authentication
and enforce user-specific data access.

## Example Statistics Response

```json
{
    "total_calculations": 3,
    "average_result": 20.0,
    "operation_counts": {
        "add": 2,
        "subtract": 0,
        "multiply": 1,
        "divide": 0
    },
    "most_used_operation": "add",
    "unique_operations": 2
}
```

For an empty calculation history, the total and operation counts
are zero, while the average result and most used operation are null.

## Project Structure

```text
IS601_Final/
├── .github/
│   └── workflows/
│       └── test.yml
├── app/
│   ├── operations/
│   ├── calculation_factory.py
│   ├── database.py
│   ├── init_db.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   └── statistics.py
├── templates/
│   ├── dashboard.html
│   ├── index.html
│   ├── login.html
│   └── register.html
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Run Locally

Prerequisites:

- Git
- Docker
- Docker Compose
- Python 3

Clone the repository:

```bash
git clone https://github.com/fzheng04/IS601_Final.git
cd IS601_Final
```

Generate a JWT secret:

```bash
python3 -c "import secrets; print('JWT_SECRET_KEY=' + secrets.token_hex(32))" > .env
```

Build and start the application:

```bash
docker compose up -d --build
```

## Application URLs

- Homepage: http://localhost:8000
- Registration: http://localhost:8000/register
- Login: http://localhost:8000/login
- Dashboard: http://localhost:8000/dashboard
- Swagger API Documentation: http://localhost:8000/docs
- pgAdmin: http://localhost:5050

## Using the Statistics Dashboard

1. Register a new account.
2. Log in using your email and password.
3. Navigate to the calculation dashboard.
4. Add calculations using the available operations.
5. View the automatically updated statistics.
6. Edit or delete calculations to see statistics update.

## Database

The application uses PostgreSQL and SQLAlchemy.

The statistics feature utilizes the existing Calculation model
and generates summaries dynamically from saved calculations.

No additional database tables or Alembic migrations are required.

## Testing

The final project introduces 23 additional automated tests
alongside the existing Module 14 test suite.

| Test Category | New Tests |
|---|---:|
| Unit Tests | 7 |
| Integration Tests | 7 |
| Playwright E2E Tests | 9 |
| Total | 23 |

### Unit Tests

Test statistics aggregation, empty history, missing results,
negative numbers, non-finite results, and operation ties.

```bash
docker compose run --rm web python -m pytest tests/unit/ -v -o addopts=""
```

### Integration Tests

Test API responses, database interaction, authentication,
user isolation, and statistics following calculation changes.

```bash
docker compose run --rm web python -m pytest tests/integration/ -v -o addopts=""
```

### Playwright End-to-End Tests

Test dashboard functionality, persistence, automatic updates,
invalid inputs, server error recovery, and unauthorized access.

```bash
docker compose run --rm --build --user root web sh -c "python -m playwright install --with-deps chromium && python -m app.init_db && python -m pytest tests/e2e/ -v -o addopts='' -p no:cacheprovider"
```

## CI/CD Pipeline

GitHub Actions automatically performs the following:

1. Install application dependencies.
2. Initialize the PostgreSQL database.
3. Run unit tests.
4. Run integration tests.
5. Run Playwright E2E tests.
6. Build and scan the Docker image using Trivy.
7. Deploy the Docker image to Docker Hub after successful checks.

The deployment job only runs after the testing and security
jobs complete successfully on pushes to the main branch.

GitHub Actions:

https://github.com/fzheng04/IS601_Final/actions

## Docker Hub

Docker Hub repository:

https://hub.docker.com/r/fzheng04/601_final

Pull the latest Docker image:

```bash
docker pull fzheng04/601_final:latest
```

## Security

- Argon2 password hashing
- JWT authentication and expiration
- User-specific database queries
- Input validation with Pydantic
- Environment-based secret management
- GitHub Actions repository secrets
- Automated vulnerability scanning

## Author

Feiyang Zheng

New Jersey Institute of Technology

IS601 – Final Project
