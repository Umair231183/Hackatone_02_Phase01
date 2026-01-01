# Data Model: Evolution of Todo - Authentication Feature

## User Entity

### Attributes
- **ID**: Unique identifier for the user (auto-generated, integer)
  - Type: Integer
  - Constraints: Auto-incrementing, unique, non-null
  - Validation: Must be positive integer
  - Persistence: Stored in Neon DB via SQLModel

- **Email**: User's email address (required, unique, validated format)
  - Type: String
  - Constraints: Required, unique, valid email format
  - Validation: Must match email regex pattern
  - Persistence: Stored in Neon DB via SQLModel

- **Username**: User's chosen username (optional, unique if provided)
  - Type: String
  - Constraints: Optional, unique if provided
  - Validation: Alphanumeric with underscores/hyphens, 3-30 characters
  - Persistence: Stored in Neon DB via SQLModel

- **HashedPassword**: Securely hashed password (required)
  - Type: String
  - Constraints: Required, securely hashed with bcrypt
  - Validation: Minimum 8 characters with complexity requirements
  - Persistence: Stored in Neon DB via SQLModel

- **CreatedAt**: Timestamp when the user account was created
  - Type: DateTime
  - Constraints: Auto-generated on creation
  - Persistence: Stored in Neon DB via SQLModel

- **UpdatedAt**: Timestamp when the user account was last updated
  - Type: DateTime
  - Constraints: Auto-generated on update
  - Persistence: Stored in Neon DB via SQLModel

### Relationships
- **User → Tasks**: One-to-many relationship (one user can have many tasks)

### Validation Rules
1. Email must be in valid format (contains @ and domain)
2. Password must meet complexity requirements (min 8 chars, mixed case, numbers)
3. Email must be unique across all users
4. Username (if provided) must be unique across all users
5. ID must be unique across all users
6. HashedPassword must be properly formatted bcrypt hash

## Task Entity (Updated for Authentication)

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

- **UserID**: Foreign key linking to the user who owns this task (required)
  - Type: Integer
  - Constraints: Required, references User.ID
  - Validation: Must correspond to an existing user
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
- **Task → User**: Many-to-one relationship (many tasks belong to one user)

### Validation Rules
1. UserID must reference an existing user
2. Title must not be empty when creating or updating tasks
3. Status must be either "complete" or "incomplete"
4. ID must be unique across all tasks
5. ID must be a positive integer
6. Task operations are restricted to the owning user only

## Token Entity (for JWT management)

### Attributes
- **ID**: Unique identifier for the token record (auto-generated, integer)
  - Type: Integer
  - Constraints: Auto-incrementing, unique, non-null
  - Validation: Must be positive integer
  - Persistence: Stored in Neon DB via SQLModel

- **UserID**: Foreign key linking to the user this token belongs to (required)
  - Type: Integer
  - Constraints: Required, references User.ID
  - Validation: Must correspond to an existing user
  - Persistence: Stored in Neon DB via SQLModel

- **Token**: The JWT token value (required, unique)
  - Type: String
  - Constraints: Required, unique
  - Validation: Proper JWT format
  - Persistence: Stored in Neon DB via SQLModel

- **TokenType**: Type of token (access or refresh) (required)
  - Type: String enum
  - Values: "access", "refresh"
  - Validation: Only allowed values are "access" or "refresh"
  - Persistence: Stored in Neon DB via SQLModel

- **ExpiresAt**: Timestamp when the token expires (required)
  - Type: DateTime
  - Constraints: Required, future timestamp
  - Validation: Must be in the future
  - Persistence: Stored in Neon DB via SQLModel

- **CreatedAt**: Timestamp when the token was created
  - Type: DateTime
  - Constraints: Auto-generated on creation
  - Persistence: Stored in Neon DB via SQLModel

- **Revoked**: Boolean flag indicating if the token has been revoked (default false)
  - Type: Boolean
  - Default: False
  - Persistence: Stored in Neon DB via SQLModel

### Relationships
- **Token → User**: Many-to-one relationship (many tokens can belong to one user)

### Validation Rules
1. UserID must reference an existing user
2. Token must be in valid JWT format
3. ExpiresAt must be in the future
4. TokenType must be either "access" or "refresh"
5. Revoked status can only be set to true by the system
6. ID must be unique across all tokens

## Data Storage Structure

### Persistent Storage with SQLModel and Neon DB
- Implementation: SQLModel models mapped to Neon DB tables
- Access: Through FastAPI endpoints with proper authentication validation
- Persistence: Data persists between browser sessions (Phase II requirement)

### User Model Structure
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class UserBase(SQLModel):
    email: str = Field(regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    username: Optional[str] = Field(default=None, min_length=3, max_length=30, regex=r'^[a-zA-Z0-9_-]+$')
    hashed_password: str = Field(min_length=8)

class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
```

### Task Model Structure (with user association)
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default="", max_length=1000)
    status: str = Field(default="incomplete", regex="^(complete|incomplete)$")
    user_id: int = Field(foreign_key="user.id")

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
```

### Token Model Structure
```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class TokenBase(SQLModel):
    user_id: int = Field(foreign_key="user.id")
    token: str
    token_type: str = Field(regex="^(access|refresh)$")
    expires_at: datetime
    revoked: bool = Field(default=False)

class Token(TokenBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)
```

### API Request/Response Models
```python
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# User request models
class UserRegisterRequest(BaseModel):
    email: str
    username: Optional[str] = None
    password: str  # Raw password, will be hashed on the server

class UserLoginRequest(BaseModel):
    email: str
    password: str  # Raw password for authentication

# User response models
class UserResponse(BaseModel):
    id: int
    email: str
    username: Optional[str]
    created_at: datetime

# Token response models
class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

# Task request/response models (with user association)
class TaskCreateRequest(BaseModel):
    title: str
    description: Optional[str] = ""

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    user_id: int
    created_at: datetime
    updated_at: datetime
```