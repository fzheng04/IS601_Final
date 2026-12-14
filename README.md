# IS601 Final Project – Calculation Statistics Dashboard

[![CI/CD](https://github.com/fzheng04/IS601_Final/actions/workflows/test.yml/badge.svg)](https://github.com/fzheng04/IS601_Final/actions)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This project extends the Module 14 authenticated calculation BREAD application by implementing a Calculation Statistics and Reporting Dashboard.

The application provides a secure, full-stack environment where users can register, authenticate, perform mathematical calculations, manage calculation history, and analyze their calculation activity through a personalized statistics dashboard.

The project integrates FastAPI, SQLAlchemy, PostgreSQL, Pydantic, JWT authentication, Docker, and GitHub Actions to demonstrate full-stack development, database management, automated testing, application security, and continuous integration and deployment.

## Project Links

- GitHub Repository: https://github.com/fzheng04/IS601_Final
- Docker Hub: https://hub.docker.com/repository/docker/fzheng04/601_final/general
- GitHub Actions: https://github.com/fzheng04/IS601_Final/actions

## Final Project Feature

### Calculation Statistics and Reporting Dashboard

The new statistics dashboard transforms stored calculation history into meaningful usage information. Users can analyze their calculation activity directly from the existing dashboard.

| Metric | Description |
|---|---|
| Total Calculations | Total number of saved calculations |
| Average Result | Arithmetic mean of valid calculation results |
| Most Used Operation | Most frequently performed mathematical operation |
| Unique Operations | Number of different operation types used |
| Operation Breakdown | Individual counts for addition, subtraction, multiplication, and division |

Statistics are generated dynamically from the authenticated user's calculation history. Each user can only access statistics associated with their own account.

## Additional Features and Enhancements

Beyond the basic reporting functionality, the final project introduces several improvements focused on usability, reliability, security, and maintainability.

### Automatic Statistics Updates

Statistics automatically refresh after a calculation is added, edited, or deleted. Users do not need to manually reload the dashboard to view updated metrics.

### Responsive Dashboard Design

The statistics interface uses responsive CSS grids, individual metric cards, hover effects, and mobile-friendly layouts to improve readability across different screen sizes.

### Advanced Operation Analytics

In addition to total calculations and average results, the dashboard identifies the most frequently used operation, tracks the diversity of operations performed, and provides a detailed operation frequency breakdown.

### Numerical Edge-Case Handling

The statistics logic handles:

- Empty calculation histories
- Negative calculation results
- Missing calculation results
- Infinite numerical values
- NaN values
- Ties between frequently used operations

Missing and non-finite results are excluded from average calculations while their corresponding calculation records remain included in the total count.

### Error Handling and Recovery

The dashboard provides meaningful feedback when no calculation history exists or when the statistics API encounters an error. Users can retry loading statistics using the existing refresh functionality.

Invalid calculation requests do not modify existing statistics.

### User-Specific Data Isolation

All statistics queries are filtered using the authenticated user's ID. This prevents users from viewing calculation information belonging to other accounts.

### Dynamic Statistics Generation

Statistics are calculated directly from existing calculation records rather than storing duplicate summary data. This eliminates the need for additional statistics tables and keeps reports consistent with the current calculation history.

### Expanded Automated Testing

The final project introduces 23 additional automated tests covering statistics logic, database integration, authentication, user isolation, dashboard behavior, and error recovery.

## Existing Application Features

The final project preserves the functionality developed in previous modules:

- User registration and login
- JWT-based authentication
- Argon2 password hashing
- Addition, subtraction, multiplication, and division
- Complete BREAD functionality
- User-specific calculation history
- PostgreSQL database persistence
- Client-side and server-side input validation
- Docker containerization
- Automated unit, integration, and end-to-end testing
- GitHub Actions CI/CD
- Trivy vulnerability scanning
- Automated Docker Hub deployment

### BREAD Operations

| Operation | Description |
|---|---|
| Browse | Display the user's calculation history |
| Read | View an individual calculation |
| Edit | Modify an existing calculation |
| Add | Create and save a calculation |
| Delete | Remove a calculation |

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Backend Framework | FastAPI |
| ORM | SQLAlchemy |
| Database | PostgreSQL 17 |
| Data Validation | Pydantic |
| Frontend | HTML, CSS, JavaScript |
| Authentication | JSON Web Tokens (JWT) |
| Password Security | Argon2 |
| Automated Testing | Pytest |
| Browser Testing | Playwright |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Security Scanning | Trivy |
| Container Registry | Docker Hub |

## Application Architecture

The application separates frontend presentation, API routing, business logic, database access, and authentication.

```
User / Web Browser
        |
HTML / CSS / JavaScript
        |
     FastAPI
        |
JWT Authentication
        |
Business Logic / Pydantic
        |
    SQLAlchemy
        |
    PostgreSQL
```

The statistics logic is implemented in a dedicated `app/statistics.py` module, allowing it to be tested independently from the API and database.

The FastAPI statistics endpoint retrieves calculation records belonging to the authenticated user, passes the records to the statistics module, and returns a structured Pydantic response.

The frontend consumes this response and updates the corresponding statistics cards.

## Project Structure

```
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
├── .gitignore
├── .trivyignore
├── Dockerfile
├── docker-compose.yml
├── main.py
├── pytest.ini
├── requirements.txt
├── LICENSE
└── README.md
```

## API Documentation

### Authentication and Calculation Endpoints

| Method | Endpoint | Authentication | Description |
|---|---|---|---|
| POST | `/register` | No | Register a new user |
| POST | `/login` | No | Authenticate and obtain a JWT |
| GET | `/me` | Yes | Retrieve authenticated user information |
| GET | `/calculations` | Yes | Browse calculation history |
| GET | `/calculations/statistics` | Yes | Retrieve calculation statistics |
| GET | `/calculations/{id}` | Yes | Read a calculation |
| POST | `/calculations` | Yes | Add a calculation |
| PUT | `/calculations/{id}` | Yes | Edit a calculation |
| DELETE | `/calculations/{id}` | Yes | Delete a calculation |

Interactive API documentation is available through Swagger UI at:

http://localhost:8000/docs

### Statistics API Endpoint

```
GET /calculations/statistics
```

The endpoint requires a valid JWT bearer token.

Example request:

```bash
curl http://localhost:8000/calculations/statistics \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

Example response:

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

Example response for an empty calculation history:

```json
{
    "total_calculations": 0,
    "average_result": null,
    "operation_counts": {
        "add": 0,
        "subtract": 0,
        "multiply": 0,
        "divide": 0
    },
    "most_used_operation": null,
    "unique_operations": 0
}
```

Unauthorized requests return an HTTP 401 response.

## Installation and Local Setup

### Prerequisites

- Git
- Docker
- Docker Compose
- Python 3

### Step 1: Clone the Repository

```bash
git clone https://github.com/fzheng04/IS601_Final.git
cd IS601_Final
```

### Step 2: Configure Environment Variables

Generate a random JWT secret:

```bash
python3 -c "import secrets; print('JWT_SECRET_KEY=' + secrets.token_hex(32))" > .env
```

The `.env` file should remain local and must not be committed to version control.

### Step 3: Build and Start the Application

```bash
docker compose up -d --build
```

Docker Compose starts the FastAPI application, PostgreSQL database, and pgAdmin service.

The database tables are initialized automatically when the application starts.

### Step 4: Verify Running Containers

```bash
docker compose ps
```

To view application logs:

```bash
docker compose logs -f web
```

## Application URLs

| Service | URL |
|---|---|
| Homepage | http://localhost:8000 |
| Registration | http://localhost:8000/register |
| Login | http://localhost:8000/login |
| Calculation Dashboard | http://localhost:8000/dashboard |
| Swagger API Documentation | http://localhost:8000/docs |
| pgAdmin | http://localhost:5050 |

To stop the application:

```bash
docker compose down
```

Database records are preserved in the PostgreSQL Docker volume.

## Using the Statistics Dashboard

1. Open the application homepage.
2. Register a new user account.
3. Log in using your email address and password.
4. Navigate to the calculation dashboard.
5. Enter two numbers and select a mathematical operation.
6. Add the calculation to your history.
7. View the automatically updated statistics.
8. Add calculations using different operations to observe changes in usage patterns.
9. Edit or delete existing calculations and verify that the statistics update accordingly.
10. Log out and sign in again to verify that calculation history and statistics persist.

## Database Design and Migrations

The application uses PostgreSQL for persistent storage and SQLAlchemy for database access.

The statistics feature utilizes the existing User and Calculation models.

Each calculation is associated with a user, allowing the application to enforce ownership restrictions and generate personalized statistics.

The statistics feature does not require changes to the database schema because reports are calculated dynamically from existing records.

Therefore, no additional database tables or Alembic migrations are required for this feature.

## Automated Testing

The final project expands the existing application test suite with 23 new automated tests.

| Test Category | Additional Tests |
|---|---:|
| Unit Tests | 7 |
| Integration Tests | 7 |
| Playwright E2E Tests | 9 |
| **Total** | **23** |

The testing strategy includes positive scenarios, negative scenarios, numerical edge cases, authentication checks, database interactions, and complete user workflows.

### Unit Tests

Unit tests verify the statistics business logic independently from the database and frontend.

Test scenarios include:

- Correct statistics aggregation
- Empty calculation history
- Missing calculation results
- Negative calculation results
- Operation frequency ties
- Infinite and NaN results
- Histories containing only missing results

Run unit tests:

```bash
docker compose run --rm web python -m pytest tests/unit/ -v -o addopts=""
```

### Integration Tests

Integration tests validate communication between FastAPI routes, authentication, SQLAlchemy, and PostgreSQL.

Test coverage includes statistics API responses, database interactions, unauthorized requests, invalid authentication tokens, user-specific data isolation, and statistics following calculation changes.

Run integration tests:

```bash
docker compose run --rm web python -m pytest tests/integration/ -v -o addopts=""
```

### Playwright End-to-End Tests

End-to-end tests validate the application from the user's perspective through an actual Chromium browser.

The nine statistics E2E scenarios cover:

1. Statistics dashboard functionality
2. Statistics persistence after page refresh
3. Statistics updates after editing
4. Statistics updates after deletion
5. Empty statistics dashboard
6. Invalid calculation input
7. Server error handling and recovery
8. Statistics isolation between users
9. Unauthorized dashboard access

Run Playwright E2E tests:

```bash
docker compose run --rm --build --user root web sh -c "python -m playwright install --with-deps chromium && python -m app.init_db && python -m pytest tests/e2e/ -v -o addopts='' -p no:cacheprovider"
```

## Continuous Integration and Deployment

GitHub Actions automates testing, security validation, Docker image builds, and Docker Hub deployment.

The workflow is defined in:

```
.github/workflows/test.yml
```

### Pipeline Stages

```
Push / Pull Request
         |
   Install Dependencies
         |
   Initialize PostgreSQL
         |
      Unit Tests
         |
   Integration Tests
         |
   Playwright E2E Tests
         |
   Build Docker Image
         |
   Trivy Security Scan
         |
   Deploy to Docker Hub
   (Main Branch Pushes Only)
```

The pipeline performs the following operations:

- Configures Python 3.12.
- Generates a JWT secret for the testing environment.
- Installs application and browser testing dependencies.
- Initializes a PostgreSQL database.
- Executes unit, integration, and Playwright E2E tests.
- Generates a unit test coverage report.
- Builds the Docker image.
- Scans the image for high and critical vulnerabilities using Trivy.
- Publishes the Docker image after successful testing and security checks on pushes to the main branch.

Docker Hub authentication credentials are managed through GitHub Actions repository secrets.

The deployment publishes images using both the `latest` tag and the corresponding Git commit SHA.

GitHub Actions workflow history:

https://github.com/fzheng04/IS601_Final/actions

## Docker Hub Deployment

The application Docker image is published to:

https://hub.docker.com/repository/docker/fzheng04/601_final/general

Pull the latest published image:

```bash
docker pull fzheng04/601_final:latest
```

The published image requires a PostgreSQL database connection and a JWT secret when deployed.

For local development, Docker Compose is recommended because it configures the application and database services together.

## Application Security

The application implements multiple security controls:

| Security Control | Implementation |
|---|---|
| Password Hashing | Argon2 |
| Authentication | JWT bearer tokens |
| Token Expiration | 30 minutes |
| Authorization | User-specific database queries |
| Input Validation | Pydantic and frontend validation |
| Secret Management | Environment variables and GitHub Actions secrets |
| Container Security | Non-root application user |
| Vulnerability Detection | Automated Trivy scanning |

Passwords are hashed before being stored in the database. JWT authentication protects calculation history and statistics endpoints.

Database queries enforce user ownership to prevent unauthorized access to other users' calculation records.

The application also validates numerical input and prevents division by zero.

The Docker Compose configuration is intended for local development. Production deployments should use stronger database credentials, HTTPS, restricted administrative access, and additional browser token protection.

## Learning Outcomes

This project demonstrates the following IS601 course learning outcomes:

| Learning Outcome | Project Application |
|---|---|
| CLO3 | Automated Python unit, integration, and E2E testing |
| CLO4 | GitHub Actions continuous integration and deployment |
| CLO9 | Docker containerization and Docker Hub publishing |
| CLO10 | REST API development and testing with FastAPI |
| CLO11 | PostgreSQL database integration using SQLAlchemy |
| CLO12 | JSON serialization and validation using Pydantic |
| CLO13 | JWT authentication, password hashing, and authorization |

## Final Project Reflection

For my final project, I wanted to extend the existing calculation application with a feature that provides more value than simply storing and displaying calculation history. I chose to implement a statistics dashboard because it allowed me to combine backend development, database queries, frontend integration, authentication, and automated testing into a single feature.

One of the important design decisions was to calculate statistics dynamically from existing database records instead of creating a separate statistics table. This approach avoids storing duplicate information and ensures that statistics reflect the current calculation history whenever a user adds, edits, or deletes a calculation. Separating the statistics logic into its own module also improved maintainability and made unit testing easier.

An important consideration during development was handling edge cases. An empty calculation history, missing results, negative numbers, and non-finite numerical values all required different considerations. Addressing these scenarios helped me understand that reliable software must handle unexpected inputs and failure conditions in addition to normal user interactions.

The testing process reinforced the importance of using multiple testing levels. Unit tests verify individual functions, integration tests validate API and database interactions, and Playwright tests verify the complete user experience. Implementing positive and negative scenarios helped me evaluate not only whether the feature works, but also whether it behaves appropriately when errors occur.

Working with GitHub Actions and Docker also strengthened my understanding of continuous integration and deployment. Automated testing and vulnerability scanning provide additional confidence before publishing an application image. This project demonstrated how development, testing, security, and deployment can be integrated into a repeatable software development workflow.

Overall, this final project helped me better understand how to design and extend a full-stack application while maintaining existing functionality. It also reinforced the importance of code organization, security, usability, documentation, and automated testing throughout the software development lifecycle.

## Future Improvements

Potential enhancements for future development include:

- Interactive charts for visualizing operation frequency.
- Date-range filtering for calculation statistics.
- Exporting calculation reports as CSV files.
- Database-level aggregation for improved performance with large calculation histories.
- Additional calculation types such as exponentiation and modulus.
- User profile management and password changes.
- Improved browser token storage and production security configuration.
- Pagination and filtering for calculation history.

These improvements would expand the application into a more comprehensive calculation management and analytics platform.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Author

**Feiyang Zheng**

New Jersey Institute of Technology (NJIT)

IS601 – Final Project

GitHub: https://github.com/fzheng04