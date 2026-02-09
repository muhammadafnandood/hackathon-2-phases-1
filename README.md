# Todo CLI Application

A command-line interface application for managing todo tasks. This application allows users to create, view, update, delete, and toggle completion status of todo items stored in memory.

## Prerequisites

- Python 3.6 or higher installed on your system

## Installation

1. Clone or download the repository to your local machine
2. Navigate to the project directory in your terminal/command prompt

## Usage

### Interactive Mode (Recommended for beginners)
Start the interactive menu system:
```
python todo.py interactive
```

This will present you with a menu-driven interface where you can:
- Add new tasks
- View all tasks
- Update existing tasks
- Delete tasks
- Toggle task completion status
- Exit the application

### Command Line Mode
Perform specific actions directly from the command line:

#### Add a task
```
python todo.py add --title "Buy groceries" --description "Milk, bread, eggs"
```

#### View all tasks
```
python todo.py view
```

#### Update a task
```
python todo.py update --id 1 --title "Buy food" --description "Milk, bread, cheese"
```

#### Delete a task
```
python todo.py delete --id 1
```

#### Toggle task completion status
```
python todo.py toggle --id 1
```

## Example Workflow
1. Start by adding a few tasks:
   ```
   python todo.py add --title "Complete project proposal" --description "Finish the project proposal document"
   python todo.py add --title "Schedule meeting" --description "Schedule team meeting for Monday"
   ```

2. View your tasks:
   ```
   python todo.py view
   ```

3. Mark a task as completed:
   ```
   python todo.py toggle --id 1
   ```

4. Update a task if needed:
   ```
   python todo.py update --id 2 --description "Schedule team meeting for Tuesday instead"
   ```

5. When finished, exit the application:
   - In interactive mode: Select option 6 (Exit Application)
   - Or simply close your terminal

## Troubleshooting
- If you get a "python: command not found" error, make sure Python is installed and added to your system PATH
- If you receive an error about missing modules, ensure you're using Python 3.6 or higher
- For any command, if you receive an "invalid syntax" error, double-check that you're using the correct parameter format (--title, --id, etc.)