"""
TodoList class representing a collection of TodoItem objects stored in memory.
"""

from .todo_item import TodoItem


class TodoList:
    """
    Collection of TodoItem objects stored in memory during application runtime.
    """
    
    def __init__(self):
        """
        Initialize an empty TodoList with a counter for next available ID.
        """
        self.items = []  # List of TodoItem objects
        self.next_id = 1  # Tracks the next available ID for auto-increment
    
    def add_item(self, title, description="", completed=False):
        """
        Creates a new TodoItem and adds it to the list.
        
        Args:
            title (str): Title of the task (required)
            description (str): Description of the task (optional)
            completed (bool): Completion status (optional, default: False)
            
        Returns:
            TodoItem: The newly created TodoItem
        """
        # Create a new TodoItem with the next available ID
        new_item = TodoItem(self.next_id, title, description, completed)
        
        # Add the item to the list
        self.items.append(new_item)
        
        # Increment the next_id for the next item
        self.next_id += 1
        
        return new_item
    
    def get_all_items(self):
        """
        Returns all items in the list.
        
        Returns:
            list: List of all TodoItem objects
        """
        return self.items.copy()  # Return a copy to prevent external modification
    
    def get_item_by_id(self, item_id):
        """
        Returns a specific item by its ID.
        
        Args:
            item_id (int): ID of the item to retrieve
            
        Returns:
            TodoItem: The TodoItem with the specified ID, or None if not found
        """
        for item in self.items:
            if item.id == item_id:
                return item
        return None  # Return None if item with the specified ID is not found
    
    def update_item(self, item_id, title=None, description=None):
        """
        Updates an existing item.
        
        Args:
            item_id (int): ID of the item to update
            title (str, optional): New title for the item (None to keep existing)
            description (str, optional): New description for the item (None to keep existing)
            
        Returns:
            bool: True if the item was updated, False if the item was not found
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False  # Item not found
        
        # Update title if provided and not empty/whitespace-only
        if title is not None:
            if title.strip():  # If new title is not empty after stripping whitespace
                item.title = title.strip()
            # If title is empty, keep the existing title (don't update)
        
        # Update description if provided
        if description is not None:
            item.description = description
        
        return True
    
    def delete_item(self, item_id):
        """
        Removes an item from the list.
        
        Args:
            item_id (int): ID of the item to remove
            
        Returns:
            bool: True if the item was removed, False if the item was not found
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False  # Item not found
        
        self.items.remove(item)
        return True
    
    def toggle_completion(self, item_id):
        """
        Flips the completion status of an item.
        
        Args:
            item_id (int): ID of the item to toggle
            
        Returns:
            bool: True if the item's status was toggled, False if the item was not found
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False  # Item not found
        
        item.completed = not item.completed
        return True