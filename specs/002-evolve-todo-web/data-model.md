# Data Model: Evolution of Todo - Phase II

## Task Entity

### Attributes
- **ID**: Unique identifier for the task (auto-generated, integer)
  - Type: Integer
  - Constraints: Auto-incrementing, unique, non-null
  - Validation: Must be positive integer
  - Persistence: Stored in Neon DB via SQLModel

- **Title**: The main description of the task (required, non-empty)
  - Type: String
  - Constraints: Required, non-empty
  - Validation: Minimum 1 character, maximum 200 characters
  - Persistence: Stored in Neon DB via SQLModel

- **Description**: Additional details about the task (optional)
  - Type: String
  - Constraints: Optional
  - Validation: Maximum 1000 characters
  - Persistence: Stored in Neon DB via SQLModel

- **Status**: Current status of the task (either "complete" or "incomplete", default "incomplete")
  - Type: String enum
  - Values: "complete", "incomplete"
  - Default: "incomplete"
  - Validation: Only allowed values are "complete" or "incomplete"
  - Persistence: Stored in Neon DB via SQLModel

- **CreatedAt**: Timestamp when the task was created
  - Type: DateTime
  - Constraints: Auto-generated on creation
  - Persistence: Stored in Neon DB via SQLModel

- **UpdatedAt**: Timestamp when the task was last updated
  - Type: DateTime
  - Constraints: Auto-generated on update
  - Persistence: Stored in Neon DB via SQLModel

### Relationships
- No relationships with other entities in Phase II

### Validation Rules
1. Title must not be empty when creating or updating tasks (FR-009)
2. Status must be either "complete" or "incomplete"
3. ID must be unique across all tasks
4. ID must be a positive integer
5. CreatedAt and UpdatedAt are automatically managed by the system

### State Transitions
- Status can transition from "incomplete" to "complete"
- Status can transition from "complete" to "incomplete"
- No other state transitions are allowed

## Data Storage Structure

### Persistent Storage with SQLModel and Neon DB
- Implementation: SQLModel models mapped to Neon DB tables
- Access: Through FastAPI endpoints with proper error handling
- Persistence: Data persists between browser sessions (Phase II requirement)

### Task Model Structure
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default="", max_length=1000)
    status: str = Field(default="incomplete", regex="^(complete|incomplete)$")

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
```

### API Request/Response Models
```python
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Request models
class TaskCreateRequest(BaseModel):
    title: str
    description: Optional[str] = ""

class TaskUpdateRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

# Response models
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    created_at: datetime
    updated_at: datetime
```