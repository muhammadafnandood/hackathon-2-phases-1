"""
Unit tests for the toggle command.
"""

import unittest
from unittest.mock import patch
from src.cli.toggle_command import handle_toggle_command
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList


class TestToggleCommand(unittest.TestCase):
    
    def setUp(self):
        """Set up a controller with a task for testing."""
        self.todo_list = TodoList()
        self.controller = TaskController(self.todo_list)
    
    @patch('builtins.print')
    def test_handle_toggle_command_success(self, mock_print):
        """Test successfully toggling a task's completion status."""
        # Add a task
        task = self.controller.add_task("Test Task", "Test Description")
        self.assertFalse(task.completed)  # Initially not completed
        
        # Create a mock args object
        class MockArgs:
            id = 1
        
        args = MockArgs()
        
        # Call the function
        result = handle_toggle_command(self.controller, args)
        
        # Assertions
        self.assertTrue(result)
        # Check that the task is now completed
        updated_task = self.controller.get_task_by_id(1)
        self.assertTrue(updated_task.completed)
        # Check that the correct message was printed
        mock_print.assert_called_with("Task completion status toggled successfully. Now completed.")
    
    @patch('builtins.print')
    def test_handle_toggle_command_not_found(self, mock_print):
        """Test toggling a task that doesn't exist."""
        # Create a mock args object with non-existent ID
        class MockArgs:
            id = 99
        
        args = MockArgs()
        
        # Call the function
        result = handle_toggle_command(self.controller, args)
        
        # Assertions
        self.assertFalse(result)
        mock_print.assert_called_with("Error: Task with ID 99 not found")


if __name__ == '__main__':
    unittest.main()