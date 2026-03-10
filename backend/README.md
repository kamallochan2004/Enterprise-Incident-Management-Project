# Enterprise Incident Management System - Backend

FastAPI backend for the Enterprise Incident Management System.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure MySQL is running and the database exists:
```sql
CREATE DATABASE incident_management;
```

3. Run the application:
```bash
cd app
uvicorn main:app --reload
```

The API will be available at http://localhost:8000

## API Documentation

Interactive API docs available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Default Login Credentials

Admin:
- Email: admin@company.com
- Password: admin123

User:
- Email: user@company.com
- Password: user123
