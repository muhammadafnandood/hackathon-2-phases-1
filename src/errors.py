"""
Custom exception classes for the Todo CLI application.
"""


class TodoError(Exception):
    """Base exception class for todo-related errors."""
    pass


class ValidationError(TodoError):
    """Exception raised for validation errors."""
    pass


class TaskNotFoundError(TodoError):
    """Exception raised when a task with a given ID is not found."""
    pass


class InvalidTaskIdError(ValidationError):
    """Exception raised when a task ID is invalid."""
    pass


class EmptyTitleError(ValidationError):
    """Exception raised when a task title is empty or contains only whitespace."""
    pass