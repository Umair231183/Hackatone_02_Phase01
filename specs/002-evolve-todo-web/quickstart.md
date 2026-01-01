# Quickstart Guide: Evolution of Todo - Phase II

## Overview
This guide will help you get the Evolution of Todo web application up and running quickly. The application is a full-stack solution with a Next.js frontend and FastAPI backend.

## Prerequisites
- Python 3.13 or higher installed
- Node.js 18 or higher installed
- npm or yarn package manager
- Access to Neon DB (PostgreSQL-compatible)

## Setup Instructions

### 1. Backend Setup (FastAPI)
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your Neon DB connection details
   ```

5. Start the backend server:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

### 2. Frontend Setup (Next.js)
1. Navigate to the frontend directory:
   ```bash
   cd frontend  # or open a new terminal and navigate to the frontend directory
   ```

2. Install dependencies:
   ```bash
   npm install
   # or
   yarn install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env.local
   # Edit .env.local with your backend API URL (e.g., BACKEND_URL=http://localhost:8000)
   ```

4. Start the development server:
   ```bash
   npm run dev
   # or
   yarn dev
   ```

## Running the Application

1. Start the backend server first (step 5 in Backend Setup)
2. Start the frontend server (step 4 in Frontend Setup)
3. Open your browser and navigate to `http://localhost:3000`

## Basic Usage

### Creating a Task
1. On the main page, locate the "Create New Task" form
2. Enter a title for your task (required)
3. Optionally add a description
4. Click "Create Task"
5. The new task will appear in your task list with a unique ID

### Viewing Tasks
1. All tasks are displayed in the main task list area
2. Completed tasks will have a checkmark icon and different styling
3. Incomplete tasks will have a circle icon

### Updating a Task
1. Find the task you want to update in the list
2. Click the "Edit" button for that task
3. Modify the title or description as needed
4. Save the changes

### Deleting a Task
1. Find the task you want to delete in the list
2. Click the "Delete" button for that task
3. Confirm the deletion when prompted

### Marking Tasks Complete/Incomplete
1. Find the task you want to update in the list
2. Click the "Mark Complete" or "Mark Incomplete" button as appropriate
3. The task status will update with visual feedback

## API Endpoints
- Base URL: `http://localhost:8000/api/v1`
- Create Task: `POST /tasks`
- Get All Tasks: `GET /tasks`
- Get Task by ID: `GET /tasks/{task_id}`
- Update Task: `PUT /tasks/{task_id}`
- Delete Task: `DELETE /tasks/{task_id}`
- Mark Complete: `PATCH /tasks/{task_id}/complete`
- Mark Incomplete: `PATCH /tasks/{task_id}/incomplete`

## Troubleshooting

### Common Issues
1. **Port already in use**: Change the port in the environment variables
2. **Database connection error**: Verify your Neon DB connection string in .env
3. **Frontend can't connect to backend**: Ensure both services are running and check the API URL in frontend env
4. **Animations not working**: Check browser compatibility and JavaScript console for errors

### Verification Steps
1. Backend health check: `GET http://localhost:8000/health`
2. Frontend should load without JavaScript errors in browser console
3. All 5 basic operations (create, read, update, delete, mark complete) should work
4. Animations should run smoothly (aim for 60fps)

## Next Steps
- Explore the API documentation at `http://localhost:8000/docs`
- Customize the UI components in the frontend
- Add additional features in future phases
- Deploy to a cloud platform