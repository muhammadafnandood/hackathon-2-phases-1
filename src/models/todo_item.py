"""
TodoItem class representing a single task in the todo list.
"""

class TodoItem:
    """
    Represents a single task in the todo list with attributes for id, title, description, and completion status.
    """
    
    def __init__(self, id, title, description="", completed=False):
        """
        Initialize a TodoItem.
        
        Args:
            id (int): Unique identifier for the task
            title (str): Title of the task (required, cannot be empty)
            description (str): Description of the task (optional, defaults to empty string)
            completed (bool): Completion status (default: False)
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")
        
        self.id = id
        self.title = title.strip()
        self.description = description if description is not None else ""
        self.completed = completed
    
    def __repr__(self):
        return f"TodoItem(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
    
    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"[{self.id}] {self.title} - {status}"