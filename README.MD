# FastAPI Audit Logging System

A simple audit logging system built with FastAPI that automatically tracks and logs all HTTP requests and responses in your application.

## Features

- **Automatic Request Logging**: Middleware that captures all HTTP requests and responses
- **Detailed Audit Records**: Logs user ID, action, resource, HTTP method, path, status code, IP address, user agent, and request/response bodies
- **Database Storage**: Uses SQLAlchemy with SQLite for persistent audit log storage
- **RESTful API**: Provides endpoints to retrieve and filter audit logs
- **Modular Architecture**: Clean separation of concerns with repositories, services, and schemas
- **Database Migrations**: Alembic support for database schema management
- **Type Safety**: Full Pydantic model validation and type hints

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/ht21992/Fast-API---Audit-Logging-System-App.git
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   ```bash
   # Windows
   .venv\Scripts\activate

   # macOS/Linux
   source .venv/bin/activate
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up the database**:
   ```bash
   # Run database migrations
   alembic upgrade head
   ```

## Configuration

The application uses Pydantic settings for configuration. You can customize settings through environment variables in the `.env` file:

```env
# Database configuration
DATABASE_URL=sqlite:///./app.db

# Application settings
APP_NAME=Audit Logging System
DEBUG=True
```

## Usage

### Running the Application

Start the FastAPI server with uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### API Endpoints

#### Root Endpoint
- **GET** `/` - Health check endpoint
  - Returns: `{"message": "Audit system running"}`

#### Audit Logs
- **GET** `/audit/` - Retrieve audit logs
  - Query Parameters:
    - `user_id` (optional): Filter by user ID
    - `action` (optional): Filter by action type
  - Returns: List of audit log entries

### Example API Usage

```bash
# Get all audit logs
curl http://localhost:8000/audit/

# Get logs for specific user
curl "http://localhost:8000/audit/?user_id=123"

# Get logs for specific action
curl "http://localhost:8000/audit/?action=GET"
```

### Automatic Audit Logging

The `AuditMiddleware` automatically logs all HTTP requests. Each log entry includes:

- **user_id**: User identifier (currently set to None, integrate with your auth system)
- **action**: HTTP method (GET, POST, PUT, DELETE, etc.)
- **resource**: Request path
- **method**: HTTP method
- **path**: Full request path
- **status_code**: HTTP response status code
- **ip_address**: Client IP address
- **user_agent**: Client user agent string
- **request_body**: JSON request body (if applicable)
- **response_body**: JSON response body (if applicable)
- **created_at**: Timestamp of the request


### Database Migrations
```bash
# Create a new migration
alembic revision --autogenerate -m "Migration message"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

### API Documentation

When running the application, visit `http://localhost:8000/docs` for interactive API documentation powered by Swagger UI.

## Integration

### Adding User Authentication

To integrate with your authentication system, modify the `AuditMiddleware` in `app/middleware.py`:

```python
# Replace the user_id assignment with your auth logic
user_id = get_current_user_id(request)  # Your auth function
```