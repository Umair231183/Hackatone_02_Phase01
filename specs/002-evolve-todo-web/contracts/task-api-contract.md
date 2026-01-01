# API Contract: Evolution of Todo - Phase II

## Overview
This document defines the API contracts for the Evolution of Todo Phase II application. The API will be implemented using FastAPI and will provide endpoints for all CRUD operations on tasks.

## Base URL
```
http://localhost:8000/api/v1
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

## Endpoints

### 1. Create Task
- **Endpoint**: `POST /tasks`
- **Description**: Creates a new task with the provided title and optional description
- **Authentication**: Not required (single-user application)

#### Request
- **Headers**:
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

#### Success Response (201 Created)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Task title",
    "description": "Task description",
    "status": "incomplete",
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T10:00:00"
  },
  "message": "Task created successfully"
}
```

#### Error Responses
- `400 Bad Request`: Invalid input data
- `422 Unprocessable Entity`: Validation errors

---

### 2. Get All Tasks
- **Endpoint**: `GET /tasks`
- **Description**: Retrieves all tasks with their details
- **Authentication**: Not required (single-user application)

#### Request
- **Query Parameters** (optional):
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
- `500 Internal Server Error`: Server error retrieving tasks

---

### 3. Get Task by ID
- **Endpoint**: `GET /tasks/{task_id}`
- **Description**: Retrieves a specific task by its ID
- **Authentication**: Not required (single-user application)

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
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T10:00:00"
  },
  "message": "Task retrieved successfully"
}
```

#### Error Responses
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

### 4. Update Task
- **Endpoint**: `PUT /tasks/{task_id}`
- **Description**: Updates an existing task's details
- **Authentication**: Not required (single-user application)

#### Path Parameters
- `task_id` (integer): The ID of the task to update

#### Request
- **Headers**:
  - `Content-Type: application/json`
- **Body** (all fields optional - only provided fields will be updated):
```json
{
  "title": "New task title (optional)",
  "description": "New task description (optional)",
  "status": "complete" (optional, valid values: "complete", "incomplete")
}
```

#### Validations
- If title is provided, it must not be empty
- If status is provided, it must be either "complete" or "incomplete"
- Task with the specified ID must exist

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Updated task title",
    "description": "Updated task description",
    "status": "complete",
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T11:00:00"
  },
  "message": "Task updated successfully"
}
```

#### Error Responses
- `404 Not Found`: Task with the specified ID does not exist
- `400 Bad Request`: Invalid input data
- `422 Unprocessable Entity`: Validation errors

---

### 5. Delete Task
- **Endpoint**: `DELETE /tasks/{task_id}`
- **Description**: Deletes a task by its ID
- **Authentication**: Not required (single-user application)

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
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

### 6. Mark Task Complete
- **Endpoint**: `PATCH /tasks/{task_id}/complete`
- **Description**: Marks a task as complete
- **Authentication**: Not required (single-user application)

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
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T11:00:00"
  },
  "message": "Task marked as complete"
}
```

#### Error Responses
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

### 7. Mark Task Incomplete
- **Endpoint**: `PATCH /tasks/{task_id}/incomplete`
- **Description**: Marks a task as incomplete
- **Authentication**: Not required (single-user application)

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
    "created_at": "2025-12-27T10:00:00",
    "updated_at": "2025-12-27T11:00:00"
  },
  "message": "Task marked as incomplete"
}
```

#### Error Responses
- `404 Not Found`: Task with the specified ID does not exist
- `422 Unprocessable Entity`: Invalid task ID format

---

## Data Models

### Task Object
```json
{
  "id": 1,
  "title": "string (required, 1-200 chars)",
  "description": "string (optional, 0-1000 chars)",
  "status": "string (enum: 'complete' or 'incomplete')",
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```

## Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| TASK_001 | 404 | Task not found |
| TASK_002 | 400 | Invalid request data |
| TASK_003 | 422 | Validation error |
| TASK_004 | 500 | Internal server error |
| INPUT_001 | 400 | Invalid input format |
| AUTH_001 | 401 | Unauthorized (not applicable for this single-user app) |

## Performance Requirements

- API endpoints should respond within 500ms under normal load
- Support up to 100 concurrent users (for future multi-user phase)
- Handle up to 10,000 tasks efficiently

## Security Considerations

- Input validation on all endpoints
- Sanitization of user inputs
- Proper error handling without exposing internal details
- Rate limiting (to be implemented in future phases)