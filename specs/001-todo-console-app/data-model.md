# Data Model: Evolution of Todo - Phase I

## Task Entity

### Attributes
- **ID**: Unique identifier for the task (auto-generated, integer)
  - Type: Integer
  - Constraints: Auto-incrementing, unique, non-null
  - Validation: Must be positive integer

- **Title**: The main description of the task (required, non-empty)
  - Type: String
  - Constraints: Required, non-empty
  - Validation: Minimum 1 character, maximum 200 characters

- **Description**: Additional details about the task (optional)
  - Type: String
  - Constraints: Optional
  - Validation: Maximum 1000 characters

- **Status**: Current status of the task (either "complete" or "incomplete", default "incomplete")
  - Type: String enum
  - Values: "complete", "incomplete"
  - Default: "incomplete"
  - Validation: Only allowed values are "complete" or "incomplete"

### Relationships
- No relationships with other entities in Phase I

### Validation Rules
1. Title must not be empty when creating or updating tasks (FR-008)
2. Status must be either "complete" or "incomplete"
3. ID must be unique across all tasks
4. ID must be a positive integer

### State Transitions
- Status can transition from "incomplete" to "complete"
- Status can transition from "complete" to "incomplete"
- No other state transitions are allowed

## Data Storage Structure

### In-Memory Storage
- Implementation: Python list of Task objects (or dictionaries)
- Access: Direct memory access (O(1) for known ID, O(n) for search)
- Persistence: None beyond runtime (Phase I constraint)

### Task Object Structure
```python
class Task:
    id: int
    title: str
    description: str (optional)
    status: str ("complete" or "incomplete")
```

### Alternative Dictionary Structure
```python
task = {
    "id": int,
    "title": str,
    "description": str,
    "status": str  # "complete" or "incomplete"
}
```