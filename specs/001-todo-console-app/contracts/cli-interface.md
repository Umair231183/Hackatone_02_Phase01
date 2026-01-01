# CLI Interface Contract: Evolution of Todo - Phase I

## Overview
This document defines the command-line interface contract for the Evolution of Todo console application. Since this is a console application without web APIs, the contract specifies the user interaction patterns and command structure.

## Application Entry Point
- Command: `python todo.py` or `python main.py`
- The application runs in an interactive loop until the user selects the exit option

## Menu Structure
The application presents a menu-driven interface with numbered options:

### Main Menu Options
1. **Create Task**
   - Action: Create a new task with title and optional description
   - Input: Title (required), Description (optional)
   - Validation: Title must not be empty
   - Output: Confirmation message with assigned task ID

2. **View Tasks**
   - Action: Display all tasks with their details
   - Output: List of tasks with ID, Title, Status, and Description
   - Special case: Message when no tasks exist

3. **Update Task**
   - Action: Modify an existing task's title or description
   - Input: Task ID, New Title (optional), New Description (optional)
   - Validation: Task ID must exist, at least one field to update
   - Output: Confirmation message

4. **Delete Task**
   - Action: Remove a task from the list
   - Input: Task ID
   - Validation: Task ID must exist
   - Output: Confirmation message

5. **Mark Task Complete**
   - Action: Change task status to "complete"
   - Input: Task ID
   - Validation: Task ID must exist
   - Output: Confirmation message

6. **Mark Task Incomplete**
   - Action: Change task status to "incomplete"
   - Input: Task ID
   - Validation: Task ID must exist
   - Output: Confirmation message

7. **Exit**
   - Action: Terminate the application
   - Output: Goodbye message

## Input/Output Specifications

### Input Format
- Menu selection: Single digit corresponding to menu option
- Task ID: Positive integer
- Title: String with minimum 1 character, maximum 200 characters
- Description: Optional string with maximum 1000 characters

### Output Format
- Success messages: "Operation completed successfully" with relevant details
- Error messages: "Error: [specific error description]"
- Task display format: "[ID] - [Title] - [Status] - [Description]"

## Error Handling Contract
- Invalid menu selection: Display error message and show menu again
- Invalid task ID: Display "Task not found" error
- Empty title on create/update: Display validation error
- Other invalid inputs: Display appropriate error message

## Validation Rules
- All inputs must be validated before processing
- Error messages must be clear and actionable
- Invalid operations must not modify data