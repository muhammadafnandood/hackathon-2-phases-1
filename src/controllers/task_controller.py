"""
TaskController class to handle business logic for todo tasks.
"""

from ..models.todo_list import TodoList
from ..utils.validation import validate_title, sanitize_input
from ..errors import EmptyTitleError, TaskNotFoundError


class TaskController:
    """
    Controller class to handle business logic for todo tasks.
    """
    
    def __init__(self, todo_list):
        """
        Initialize the TaskController with a TodoList instance.
        
        Args:
            todo_list (TodoList): The TodoList instance to operate on
        """
        self.todo_list = todo_list
    
    def add_task(self, title, description=""):
        """
        Add a new task to the todo list.
        
        Args:
            title (str): Title of the task (required)
            description (str): Description of the task (optional)
            
        Returns:
            TodoItem: The newly created TodoItem
            
        Raises:
            EmptyTitleError: If the title is empty or contains only whitespace
        """
        # Validate the title
        if not validate_title(title):
            raise EmptyTitleError("Title cannot be empty or contain only whitespace")
        
        # Sanitize inputs
        title = sanitize_input(title)
        description = sanitize_input(description)
        
        # Add the task to the todo list
        return self.todo_list.add_item(title, description)
    
    def view_tasks(self):
        """
        Get all tasks from the todo list.
        
        Returns:
            list: List of all TodoItem objects
        """
        return self.todo_list.get_all_items()
    
    def get_task_by_id(self, task_id):
        """
        Get a specific task by its ID.
        
        Args:
            task_id (int): ID of the task to retrieve
            
        Returns:
            TodoItem: The TodoItem with the specified ID, or None if not found
        """
        return self.todo_list.get_item_by_id(task_id)
    
    def update_task(self, task_id, title=None, description=None):
        """
        Update an existing task.
        
        Args:
            task_id (int): ID of the task to update
            title (str, optional): New title for the task (None to keep existing)
            description (str, optional): New description for the task (None to keep existing)
            
        Returns:
            bool: True if the task was updated, False if the task was not found
        """
        # If title is provided (even if empty), validate it
        if title is not None:
            if title != "" and not validate_title(title):
                raise EmptyTitleError("Title cannot be empty or contain only whitespace")
            title = sanitize_input(title)
        
        # Sanitize description if provided
        if description is not None:
            description = sanitize_input(description)
        
        # Update the task in the todo list
        return self.todo_list.update_item(task_id, title, description)
    
    def delete_task(self, task_id):
        """
        Delete a task from the todo list.
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if the task was not found
        """
        return self.todo_list.delete_item(task_id)
    
    def toggle_task_completion(self, task_id):
        """
        Toggle the completion status of a task.
        
        Args:
            task_id (int): ID of the task to toggle
            
        Returns:
            bool: True if the task's status was toggled, False if the task was not found
        """
        return self.todo_list.toggle_completion(task_id)