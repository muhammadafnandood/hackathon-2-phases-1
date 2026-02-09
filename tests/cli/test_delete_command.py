"""
Unit tests for the delete command.
"""

import unittest
from unittest.mock import patch
from src.cli.delete_command import handle_delete_command
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList


class TestDeleteCommand(unittest.TestCase):
    
    def setUp(self):
        """Set up a controller with a task for testing."""
        self.todo_list = TodoList()
        self.controller = TaskController(self.todo_list)
    
    @patch('builtins.print')
    def test_handle_delete_command_success(self, mock_print):
        """Test successfully deleting a task."""
        # Add a task
        task = self.controller.add_task("Test Title", "Test Description")
        self.assertEqual(len(self.controller.view_tasks()), 1)
        
        # Create a mock args object
        class MockArgs:
            id = 1
        
        args = MockArgs()
        
        # Call the function
        result = handle_delete_command(self.controller, args)
        
        # Assertions
        self.assertTrue(result)
        # Check that the task was deleted
        self.assertEqual(len(self.controller.view_tasks()), 0)
        # Check that the success message was printed
        mock_print.assert_called_with("Task deleted successfully")
    
    @patch('builtins.print')
    def test_handle_delete_command_not_found(self, mock_print):
        """Test deleting a task that doesn't exist."""
        # Create a mock args object with non-existent ID
        class MockArgs:
            id = 99
        
        args = MockArgs()
        
        # Call the function
        result = handle_delete_command(self.controller, args)
        
        # Assertions
        self.assertFalse(result)
        mock_print.assert_called_with("Error: Task with ID 99 not found")


if __name__ == '__main__':
    unittest.main()