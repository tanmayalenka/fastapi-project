# Product Management REST API

A RESTful backend application built using **Python, FastAPI, Pydantic, SQLAlchemy, and PostgreSQL**. The application provides secure user authentication, JWT-based authorization, product management CRUD operations, request validation, and automated testing using pytest.

## 🚀 Features

- **User Registration:** Register users with username, email, and password.
- **User Authentication:** Secure login using username and password.
- **Password Security:** Password hashing using Argon2.
- **JWT Authentication:** Token-based authentication and authorization.
- **Product Management:** Create, retrieve, update, and delete products.
- **User Authorization:** Users can manage only their own products.
- **Data Validation:** Request and response validation using Pydantic.
- **Database Integration:** PostgreSQL integration using SQLAlchemy ORM.
- **API Documentation:** Automatic Swagger UI and ReDoc documentation.
- **Automated Testing:** Unit and integration tests using pytest.
- **Dependency Injection:** Database sessions and authentication dependencies using FastAPI.

## 🛠️ Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Backend programming language |
| FastAPI | REST API framework |
| Pydantic v2 | Request validation and serialization |
| SQLAlchemy 2.0 | Database ORM |
| PostgreSQL | Relational database |
| Docker | PostgreSQL containerization |
| JWT | Authentication and authorization |
| Argon2 | Password hashing |
| pytest | Automated testing |
| HTTPX | API testing client |
| Uvicorn | ASGI application server |

## 📁 Project Structure

```text
fastapi-project/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── product.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── product.py
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── users.py
│   │   └── products.py
│   │
│   └── dependencies/
│       ├── __init__.py
│       ├── auth.py
│       ├── jwt.py
│       └── security.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_products.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Prerequisites

Install the following before running the project:

- Python 3.10 or later
- Docker Desktop
- Git
- PyCharm or VS Code (optional)

## 📥 Installation and Setup

### 1\. Clone the repository

```bash
git clone <your-repository-url>
cd fastapi-project
```

### 2\. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3\. Install dependencies

```bash
pip install -r requirements.txt
```

If you do not have a requirements file yet, install the dependencies:

```bash
pip install fastapi uvicorn sqlalchemy
pip install "psycopg[binary]"
pip install pydantic pydantic-settings email-validator
pip install "python-jose[cryptography]"
pip install "pwdlib[argon2]"
pip install python-multipart
pip install alembic
pip install pytest httpx pytest-cov
```

## 🐘 PostgreSQL Setup Using Docker

Run the following command to create a PostgreSQL container:

```bash
docker run --name postgres-db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres123 \
  -e POSTGRES_DB=product_db \
  -p 5432:5432 \
  -d postgres:16
```

For Windows PowerShell, use a single line:

```powershell
docker run --name postgres-db -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres123 -e POSTGRES_DB=product_db -p 5432:5432 -d postgres:16
```

Verify the container:

```bash
docker ps
```

Connect to PostgreSQL:

```bash
docker exec -it postgres-db psql -U postgres -d product_db
```

**Note:** For persistent database storage, use a Docker volume:

```bash
docker volume create postgres_data
```

Add the following option to the Docker run command:

```bash
-v postgres_data:/var/lib/postgresql/data
```

## 🔐 Environment Configuration

Create a `.env` file in the project root directory.

```env
APP_NAME=Product Management API

DATABASE_URL=postgresql+psycopg://postgres:postgres123@localhost:5432/product_db

SECRET_KEY=your_generated_secret_key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Replace `your_generated_secret_key` with the generated value.

**Security:** Never commit `.env` to Git. Use secure environment variables and credentials in production.

## ▶️ Running the Application

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

### API Documentation

FastAPI automatically generates interactive API documentation.

| Documentation | URL |
| --- | --- |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |

## 🔑 Authentication APIs

The application uses JWT-based authentication.

### 1\. Register User

**Endpoint:**

```http
POST /auth/register
```

Request body:

```json
{
  "username": "john",
  "email": "john@example.com",
  "password": "JohnPassword123!"
}
```

Successful response:

```json
{
  "id": 1,
  "username": "john",
  "email": "john@example.com",
  "role": "user"
}
```

### 2\. Login User

**Endpoint:**

```http
POST /auth/login
```

The endpoint accepts OAuth2 form data.

Example:

```text
username=john
password=JohnPassword123!
```

Successful response:

```json
{
  "access_token": "your_jwt_access_token",
  "token_type": "bearer"
}
```

### 3\. Get Current User

**Endpoint:**

```http
GET /users/me
```

Requires a valid JWT access token.

Header:

```http
Authorization: Bearer <access_token>
```

## 📦 Product Management APIs

All product endpoints require JWT authentication.

| HTTP Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/products/` | Create a product |
| GET | `/products/` | Retrieve all products belonging to the current user |
| GET | `/products/{product_id}` | Retrieve a product by ID |
| PUT | `/products/{product_id}` | Fully update a product |
| PATCH | `/products/{product_id}` | Partially update a product |
| DELETE | `/products/{product_id}` | Delete a product |

### Create Product

```http
POST /products/
```

Request:

```json
{
  "name": "Laptop",
  "description": "Dell business laptop",
  "price": 75000,
  "quantity": 10
}
```

Response:

```json
{
  "id": 1,
  "name": "Laptop",
  "description": "Dell business laptop",
  "price": 75000,
  "quantity": 10
}
```

### Update Product

```http
PUT /products/1
```

### Partially Update Product

```http
PATCH /products/1
```

Request:

```json
{
  "price": 80000
}
```

### Delete Product

```http
DELETE /products/1
```

Successful deletion returns HTTP `204 No Content`.

## 🧪 Testing

The project uses pytest for automated unit and integration testing.

### Run all tests

```bash
python -m pytest -v
```

### Run a specific test file

```bash
python -m pytest tests/test_auth.py -v
```

```bash
python -m pytest tests/test_products.py -v
```

### Run tests with coverage

```bash
python -m pytest --cov=app --cov-report=term-missing
```

The tests cover:

- User registration.
- Duplicate registration validation.
- Successful authentication.
- Invalid login credentials.
- JWT authentication.
- Protected API endpoints.
- Product creation and retrieval.
- Product updates and deletion.
- Pydantic validation errors.
- Product ownership authorization.
- Access to protected resources without authentication.

Tests use an isolated SQLite database so they do not modify the development PostgreSQL database.

## 📊 HTTP Status Codes

| Status Code | Description |
| --- | --- |
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 401 | Unauthorized |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Validation Error |
| 500 | Internal Server Error |

## 🔒 Security Features

- Passwords are hashed using Argon2.
- Password hashes are never returned through API responses.
- JWT tokens include expiration information.
- Protected endpoints require valid authentication.
- Users can access only their own products.
- Database credentials and JWT secrets are configured through environment variables.
- Invalid and expired tokens are rejected.

## 🗺️ Future Enhancements

Planned improvements include:

- [ ]Pagination for product listing.
- [ ]Product search and filtering.
- [ ]Sorting by price and name.
- [ ]Role-based access control for administrators.
- [ ]Centralized exception handling.
- [ ]Service and repository architecture.
- [ ]Alembic database migrations.
- [ ]Refresh token implementation.
- [ ]Docker Compose for application and database.
- [ ]CI/CD integration.
- [ ]Production deployment.

## 🎯 Learning Objectives

This project demonstrates practical backend development skills:

1. Building REST APIs using FastAPI.
2. Validating data with Pydantic v2.
3. Managing relational databases using SQLAlchemy.
4. Integrating PostgreSQL.
5. Implementing secure authentication with JWT.
6. Managing password hashing with Argon2.
7. Applying dependency injection.
8. Implementing user-level resource authorization.
9. Writing unit and integration tests with pytest.
10. Using Docker for database setup.

## 👨‍💻 Author

**Tanmaya Lenka**

Python Backend Developer | FastAPI | SQLAlchemy | PostgreSQL

## 📄 License

This project is intended for learning and demonstration purposes. Add an appropriate open-source license if you plan to distribute it publicly.

## A few things to do before uploading to GitHub

1. Replace `<your-repository-url>` with your actual Git repository URL.
2. Replace `Your Name` with your preferred author name.
3. Ensure `.env` is included in `.gitignore`.
4. Generate a `requirements.txt` file:

```powershell
pip freeze > requirements.txt
```

5. Verify the project starts and tests run:

```powershell
uvicorn app.main:app --reload
```

```powershell
python -m pytest -v
```

One recommendation: Once we implement pagination, filtering, Alembic migrations, and Docker Compose, update the README's Future Enhancements section to reflect the completed features. This will make the repository a stronger backend development portfolio project.