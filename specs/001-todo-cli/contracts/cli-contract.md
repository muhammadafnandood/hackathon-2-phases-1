# Todo CLI API Contract

## Overview
This document describes the command-line interface for the Todo CLI application. While not a traditional API, the CLI accepts commands and arguments in a structured way.

## Base Command
```
python todo.py [command] [options]
```

## Commands

### 1. Add Task
**Command**: `add`
**Description**: Adds a new task to the todo list

**Parameters**:
- `--title` (string, required): Title of the task
- `--description` (string, optional): Description of the task

**Usage**:
```
python todo.py add --title "Buy groceries" --description "Milk, bread, eggs"
```

**Output**:
```
Task added successfully with ID: 1
```

### 2. View Tasks
**Command**: `view`
**Description**: Displays all tasks in the todo list

**Parameters**: None

**Usage**:
```
python todo.py view
```

**Output**:
```
ID | Title             | Status
---|-------------------|--------
1  | Buy groceries     | Pending
2  | Complete project  | Completed
```

### 3. Update Task
**Command**: `update`
**Description**: Updates an existing task

**Parameters**:
- `--id` (integer, required): ID of the task to update
- `--title` (string, optional): New title for the task
- `--description` (string, optional): New description for the task

**Usage**:
```
python todo.py update --id 1 --title "Buy food" --description "Milk, bread"
```

**Output**:
```
Task updated successfully
```

### 4. Delete Task
**Command**: `delete`
**Description**: Deletes a task from the todo list

**Parameters**:
- `--id` (integer, required): ID of the task to delete

**Usage**:
```
python todo.py delete --id 1
```

**Output**:
```
Task deleted successfully
```

### 5. Toggle Task Completion
**Command**: `toggle`
**Description**: Toggles the completion status of a task

**Parameters**:
- `--id` (integer, required): ID of the task to toggle

**Usage**:
```
python todo.py toggle --id 1
```

**Output**:
```
Task completion status toggled successfully
```

### 6. Interactive Mode
**Command**: `interactive`
**Description**: Starts the interactive menu system

**Parameters**: None

**Usage**:
```
python todo.py interactive
```

**Output**:
```
--------------------------------
Spec-Driven Todo CLI
Manage your tasks efficiently
--------------------------------
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Task Completion
6. Exit Application
Choose an option:
```

## Error Handling
All commands will return appropriate error messages for invalid inputs:

- Invalid task ID: "Error: Task with ID [X] not found"
- Missing required parameter: "Error: [Parameter] is required"
- Empty title: "Error: Title cannot be empty"
- Invalid command: "Error: Unknown command [command]"