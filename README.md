# Evolution of Todo - Phase I

A colorful and attractive console-based task management application built in Python.

## Overview

This application allows users to manage their tasks through a colorful and attractive command-line interface. All data is stored in-memory only and will be lost when the application exits.

## Features

- 📝 Create new tasks with titles and optional descriptions
- 📋 View all tasks with their status and details
- 🔍 Search tasks by title or description
- ✅ View completed tasks only
- ⏳ View incomplete tasks only
- 📊 View task statistics (total, completed, incomplete, completion rate)
- ✏️ Update existing tasks
- 🗑️ Delete tasks
- ✅ Mark tasks as complete/incomplete
- 📅 Track task creation dates
- 🌈 Colorful CLI interface with emojis and borders
- ✨ Animated text effects and typing animations
- 🎨 Stylish headers and footers with box-drawing characters
- 🎯 Enhanced user experience with visual feedback
- 🚀 Designed for hackathon competition with attractive UI
- 🖼️ Custom ASCII art logo similar to Claude Code, Qwen, and Gemini

## Requirements

- Python 3.13 or higher

## Usage

1. Clone or download the repository
2. Run the application:
   ```bash
   python todo.py
   ```
3. Follow the on-screen menu prompts to manage your tasks

## Menu Options

1. 📝 Create New Task - Add a new task with title and optional description
2. 📋 View All Tasks - Display all tasks with their details
3. 🔍 Search Tasks - Find tasks by title or description
4. ✅ View Completed Tasks - Display only completed tasks
5. ⏳ View Incomplete Tasks - Display only incomplete tasks
6. 📊 View Task Statistics - Show statistics about your tasks
7. ✏️ Update Task - Modify an existing task's title or description
8. 🗑️ Delete Task - Remove a task from the list (with confirmation)
9. ✅ Mark Task Complete - Change task status to "complete"
10. ⏳ Mark Task Incomplete - Change task status to "incomplete"
11. 🚪 Exit Application - Quit the application

## Task Status

- Tasks are displayed with icons: ✅ for complete, ⏳ for incomplete
- New tasks are created with "incomplete" status by default
- Tasks show creation date and time
- Color-coded status indicators for better visibility

## Data Model

Each task has the following attributes:
- ID: Unique identifier (auto-generated)
- Title: Required task description
- Description: Optional additional details
- Status: Either "complete" or "incomplete"
- Created At: Timestamp when the task was created

## Implementation Details

- Single-file Python application
- In-memory storage using Python list
- Colorful menu-driven interface with emojis and borders
- Input validation and error handling
- Auto-incrementing task IDs
- Task search functionality
- Task filtering by status
- Task statistics and analytics
- Clear screen functionality for better UX
- Animated welcome text and typing effects
- Color-coded feedback messages
- Stylish headers and footers with box-drawing characters
- Enhanced visual design for competitive hackathon presentation