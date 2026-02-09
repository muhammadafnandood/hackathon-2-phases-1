"""
Utility functions for input validation.
"""


def validate_title(title):
    """
    Validates that a title is not empty or contain only whitespace.
    
    Args:
        title (str): The title to validate
        
    Returns:
        bool: True if the title is valid, False otherwise
    """
    if not title:
        return False
    if not title.strip():
        return False
    return True


def validate_task_id(task_id):
    """
    Validates that a task ID is a positive integer.
    
    Args:
        task_id (any): The task ID to validate
        
    Returns:
        bool: True if the task ID is valid, False otherwise
    """
    if task_id is None:
        return False
    if not isinstance(task_id, int):
        return False
    if task_id <= 0:
        return False
    return True


def sanitize_input(input_str, max_length=1000):
    """
    Sanitizes input by stripping whitespace and limiting length.
    
    Args:
        input_str (str): The input string to sanitize
        max_length (int): Maximum allowed length (default 1000)
        
    Returns:
        str: The sanitized string
    """
    if input_str is None:
        return ""
    
    # Strip leading/trailing whitespace
    sanitized = input_str.strip()
    
    # Limit length
    if len(sanitized) > max_length:
        sanitized = sanitized[:max_length]
    
    return sanitized