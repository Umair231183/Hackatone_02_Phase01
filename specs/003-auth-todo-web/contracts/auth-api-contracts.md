# API Contracts: Evolution of Todo - Authentication Feature

## Overview
This document defines the API contracts for the authentication functionality in the Evolution of Todo application. The API will be implemented using FastAPI and will provide endpoints for user registration, login, logout, token refresh, and protected task operations.

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication Headers
All authenticated endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <access_token>
```

## Common Response Format

### Success Response
```json
{
  "success": true,
  "data": { /* response data */ },
  "message": "Optional success message"
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message"
  }
}
```

## Authentication Endpoints

### 1. User Registration
- **Endpoint**: `POST /auth/signup`
- **Description**: Registers a new user with email, username, and password
- **Authentication**: Not required (public endpoint)

#### Request
- **Headers**:
  - `Content-Type: application/json`
- **Body**:
```json
{
  "email": "user@example.com",
  "username": "optional_username",
  "password": "SecurePassword123!"
}
```

#### Validations
- Email must be in valid format
- Password must meet complexity requirements (min 8 chars with uppercase, lowercase, number, special char)
- Email must not already exist in the system
- Username (if provided) must be unique and 3-30 alphanumeric chars with underscores/hyphens

#### Success Response (201 Created)
```json
{
  "success": true,
  "data": {
    "access_token": "jwt_access_token_string",
    "refresh_token": "jwt_refresh_token_string",
    "token_type": "bearer",
    "user": {
      "id": 1,
      "email": "user@example.com",
      "username": "optional_username",
      "created_at": "2025-12-27T10:00:00"
    }
  },
  "message": "User registered successfully"
}
```

#### Error Responses
- `400 Bad Request`: Invalid input data (invalid email format, weak password, etc.)
- `409 Conflict`: Email or username already exists
- `422 Unprocessable Entity`: Validation errors

---

### 2. User Login
- **Endpoint**: `POST /auth/login`
- **Description**: Authenticates user credentials and returns JWT tokens
- **Authentication**: Not required (public endpoint)

#### Request
- **Headers**:
  - `Content-Type: application/x-www-form-urlencoded` (for OAuth2 standard)
- **Body** (form data):
```
username=user@example.com&password=SecurePassword123!&grant_type=password
```

#### Validations
- Email and password combination must match existing user
- Account must not be disabled/blocked

#### Success Response (200 OK)
```json
{
  "access_token": "jwt_access_token_string",
  "refresh_token": "jwt_refresh_token_string",
  "token_type": "bearer"
}
```

#### Error Responses
- `400 Bad Request`: Invalid request format
- `401 Unauthorized`: Invalid credentials
- `429 Too Many Requests`: Rate limit exceeded

---

### 3. Token Refresh
- **Endpoint**: `POST /auth/refresh`
- **Description**: Exchanges a refresh token for a new access token
- **Authentication**: Requires valid refresh token in request body

#### Request
- **Headers**:
  - `Content-Type: application/json`
- **Body**:
```json
{
  "refresh_token": "valid_refresh_token"
}
```

#### Validations
- Refresh token must be valid and not expired
- Refresh token must not be revoked

#### Success Response (200 OK)
```json
{
  "access_token": "new_jwt_access_token_string",
  "refresh_token": "new_or_same_refresh_token",
  "token_type": "bearer"
}
```

#### Error Responses
- `400 Bad Request`: Invalid refresh token format
- `401 Unauthorized`: Invalid or expired refresh token
- `403 Forbidden`: Refresh token has been revoked

---

### 4. User Logout
- **Endpoint**: `POST /auth/logout`
- **Description**: Invalidates the user's current session/tokens
- **Authentication**: Requires valid access token in Authorization header

#### Request
- **Headers**:
  - `Authorization: Bearer <access_token>`
  - `Content-Type: application/json` (optional body)
- **Body** (optional):
```json
{
  "refresh_token": "refresh_token_to_invalidate"
}
```

#### Success Response (200 OK)
```json
{
  "success": true,
  "message": "Successfully logged out"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or expired access token

---

## Protected Task Endpoints

All task endpoints below require authentication via JWT token in the Authorization header:
```
Authorization: Bearer <access_token>
```

### 5. Create Task
- **Endpoint**: `POST /tasks`
- **Description**: Creates a new task for the authenticated user
- **Authentication**: Required (JWT token in header)

#### Request
- **Headers**:
  - `Authorization: Bearer <access_token>`
  - `Content-Type: application/json`
- **Body**:
```json
{
  "title": "Task title (required, non-empty)",
  "description": "Task description (optional)"
}
```

#### Validations
- Title must not be empty or null
- Title length must be between 1 and 200 characters
- Description length must not exceed 1000 characters
- User must be authenticated

#### Success Response (201 Created)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Task title",
    "description": "Task description",
    "status": "incomplete",
    "user_id": 1,
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T10:00:00"
  },
  "message": "Task created successfully"
}
```

#### Error Responses
- `400 Bad Request`: Invalid input data
- `401 Unauthorized`: Invalid or missing access token
- `422 Unprocessable Entity`: Validation errors

---

### 6. Get All Tasks
- **Endpoint**: `GET /tasks`
- **Description**: Retrieves all tasks for the authenticated user
- **Authentication**: Required (JWT token in header)

#### Query Parameters (optional):
- `status` (string): Filter by status ("complete", "incomplete", or "all") - default: "all"
- `limit` (integer): Maximum number of tasks to return - default: 100
- `offset` (integer): Number of tasks to skip - default: 0

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "tasks": [
      {
        "id": 1,
        "title": "Task title",
        "description": "Task description",
        "status": "incomplete",
        "user_id": 1,
        "created_at": "2025-12-27T10:00:00",
        "updated_at": "2025-12-27T10:00:00"
      }
    ],
    "total": 1
  },
  "message": "Tasks retrieved successfully"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing access token
- `500 Internal Server Error`: Server error retrieving tasks

---

### 7. Get Task by ID
- **Endpoint**: `GET /tasks/{task_id}`
- **Description**: Retrieves a specific task by its ID for the authenticated user
- **Authentication**: Required (JWT token in header)

#### Path Parameters
- `task_id` (integer): The ID of the task to retrieve

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Task title",
    "description": "Task description",
    "status": "incomplete",
    "user_id": 1,
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T10:00:00"
  },
  "message": "Task retrieved successfully"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing access token
- `403 Forbidden`: User does not have access to this task (not owned by user)
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

### 8. Update Task
- **Endpoint**: `PUT /tasks/{task_id}`
- **Description**: Updates an existing task's details for the authenticated user
- **Authentication**: Required (JWT token in header)

#### Path Parameters
- `task_id` (integer): The ID of the task to update

#### Request
- **Headers**:
  - `Authorization: Bearer <access_token>`
  - `Content-Type: application/json`
- **Body** (all fields optional - only provided fields will be updated):
```json
{
  "title": "New task title (optional)",
  "description": "New task description (optional)"
}
```

#### Validations
- If title is provided, it must not be empty
- Task with the specified ID must exist and belong to the authenticated user
- User must be authenticated

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Updated task title",
    "description": "Updated task description",
    "status": "incomplete",
    "user_id": 1,
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T11:00:00"
  },
  "message": "Task updated successfully"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing access token
- `403 Forbidden`: User does not have access to this task (not owned by user)
- `404 Not Found`: Task with the specified ID does not exist
- `400 Bad Request`: Invalid input data
- `422 Unprocessable Entity`: Validation errors

---

### 9. Delete Task
- **Endpoint**: `DELETE /tasks/{task_id}`
- **Description**: Deletes a task by its ID for the authenticated user
- **Authentication**: Required (JWT token in header)

#### Path Parameters
- `task_id` (integer): The ID of the task to delete

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "deleted_id": 1
  },
  "message": "Task deleted successfully"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing access token
- `403 Forbidden`: User does not have access to this task (not owned by user)
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

### 10. Mark Task Complete
- **Endpoint**: `PATCH /tasks/{task_id}/complete`
- **Description**: Marks a task as complete for the authenticated user
- **Authentication**: Required (JWT token in header)

#### Path Parameters
- `task_id` (integer): The ID of the task to mark complete

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Task title",
    "description": "Task description",
    "status": "complete",
    "user_id": 1,
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T11:00:00"
  },
  "message": "Task marked as complete"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing access token
- `403 Forbidden`: User does not have access to this task (not owned by user)
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

### 11. Mark Task Incomplete
- **Endpoint**: `PATCH /tasks/{task_id}/incomplete`
- **Description**: Marks a task as incomplete for the authenticated user
- **Authentication**: Required (JWT token in header)

#### Path Parameters
- `task_id` (integer): The ID of the task to mark incomplete

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Task title",
    "description": "Task description",
    "status": "incomplete",
    "user_id": 1,
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T11:00:00"
  },
  "message": "Task marked as incomplete"
}
```

#### Error Responses
- `401 Unauthorized`: Invalid or missing access token
- `403 Forbidden`: User does not have access to this task (not owned by user)
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

## Data Models

### User Object
```json
{
  "id": 1,
  "email": "string (valid email format)",
  "username": "string (optional, 3-30 chars, alphanumeric with _/-)",
  "created_at": "ISO 8601 datetime string"
}
```

### Task Object
```json
{
  "id": 1,
  "title": "string (required, 1-200 chars)",
  "description": "string (optional, 0-1000 chars)",
  "status": "string (enum: 'complete' or 'incomplete')",
  "user_id": 1,
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```

### Token Response
```json
{
  "access_token": "string (JWT token)",
  "refresh_token": "string (JWT token)",
  "token_type": "string (e.g., 'bearer')"
}
```

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| AUTH_001 | 401 | Invalid credentials |
| AUTH_002 | 409 | User already exists |
| AUTH_003 | 429 | Rate limit exceeded |
| AUTH_004 | 403 | Token revoked/forbidden |
| TASK_001 | 404 | Task not found |
| TASK_002 | 403 | Access denied (not owner) |
| TASK_003 | 400 | Invalid request data |
| TASK_004 | 422 | Validation error |
| INPUT_001 | 400 | Invalid input format |
| SERVER_001 | 500 | Internal server error |

## Security Considerations

- All authentication endpoints implement rate limiting to prevent brute-force attacks
- Passwords are hashed using bcrypt with appropriate salt and cost factor
- JWT tokens have appropriate expiration times (access: 30 mins, refresh: 7 days)
- All task endpoints verify user ownership before allowing operations
- Proper CORS policies implemented to prevent cross-site attacks
- Input validation on all endpoints to prevent injection attacks
- Secure headers implemented (HTTPS-ready)