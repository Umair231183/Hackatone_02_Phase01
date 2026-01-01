# Quickstart Guide: Evolution of Todo - Phase III (Authentication)

## Overview
This guide will help you get the authenticated, full-stack Evolution of Todo application up and running quickly. The application features a Next.js frontend with a Python FastAPI backend, with secure JWT-based authentication.

## Prerequisites
- Python 3.13 or higher installed
- Node.js 18 or higher installed
- npm or yarn package manager
- Access to Neon DB (PostgreSQL-compatible)
- Git for version control

## Backend Setup (FastAPI + Authentication)

### 1. Navigate to the backend directory:
```bash
cd backend
```

### 2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your Neon DB connection details and JWT secret
```

### 5. Start the backend server:
```bash
uvicorn src.main:app --reload --port 8000
```

The backend server will be available at `http://localhost:8000`

## Frontend Setup (Next.js + Authentication)

### 1. Navigate to the frontend directory:
```bash
cd frontend  # or open a new terminal and navigate to the frontend directory
```

### 2. Install dependencies:
```bash
npm install
# or
yarn install
```

### 3. Set up environment variables:
```bash
cp .env.example .env.local
# Edit .env.local with your backend API URL (e.g., NEXT_PUBLIC_API_BASE_URL=http://localhost:8000)
```

### 4. Start the development server:
```bash
npm run dev
# or
yarn dev
```

The frontend will be available at `http://localhost:3000`

## Running the Application

1. Start the backend server first (step 5 in Backend Setup)
2. Start the frontend server (step 4 in Frontend Setup)
3. Open your browser and navigate to `http://localhost:3000`

## Basic Usage with Authentication

### 1. User Registration
1. Navigate to the registration page (usually `/register` or `/signup`)
2. Enter your email, optional username, and a strong password
3. Submit the form to create your account
4. You'll be automatically logged in after successful registration

### 2. User Login
1. Navigate to the login page (usually `/login`)
2. Enter your email and password
3. Submit the form to authenticate
4. You'll receive JWT tokens and be redirected to the dashboard

### 3. Using the Task Management Features
After authenticating, you can use all the task management features:
1. **Create Tasks**: Add new tasks with title and optional description
2. **View Tasks**: See all your tasks in an animated, responsive grid
3. **Update Tasks**: Modify existing task details
4. **Delete Tasks**: Remove tasks you no longer need
5. **Mark Complete/Incomplete**: Track your progress

### 4. Logout
1. Click the logout button/profile dropdown in the navigation
2. Your session will be terminated and tokens invalidated

## API Endpoints

### Authentication Endpoints
- `POST /api/v1/auth/signup` - Register a new user
- `POST /api/v1/auth/login` - Authenticate user and get tokens
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/logout` - Invalidate user session

### Task Endpoints (require authentication)
- `GET /api/v1/tasks` - Get all user tasks
- `POST /api/v1/tasks` - Create a new task
- `GET /api/v1/tasks/{task_id}` - Get a specific task
- `PUT /api/v1/tasks/{task_id}` - Update a task
- `DELETE /api/v1/tasks/{task_id}` - Delete a task
- `PATCH /api/v1/tasks/{task_id}/complete` - Mark task as complete
- `PATCH /api/v1/tasks/{task_id}/incomplete` - Mark task as incomplete

## Security Features
- Passwords are securely hashed using bcrypt
- JWT tokens with short-lived access tokens (30 min) and longer refresh tokens (7 days)
- Rate limiting on authentication endpoints to prevent brute-force attacks
- All task operations are secured and only accessible by the task owner
- Input validation on all endpoints to prevent injection attacks

## Troubleshooting

### Common Issues
1. **Backend not connecting to Neon DB**: Verify your DATABASE_URL in the .env file
2. **Frontend can't connect to backend**: Ensure both services are running and check the API URL in frontend env
3. **Authentication errors**: Verify JWT secret is the same in both frontend and backend
4. **CORS errors**: Check that your frontend URL is properly configured in the backend settings

### Verification Steps
1. Backend health check: `GET http://localhost:8000/health`
2. Frontend should load without JavaScript errors in browser console
3. Registration and login should work with proper token handling
4. All 5 basic operations should work for authenticated users only
5. Unauthenticated users should be restricted from task operations