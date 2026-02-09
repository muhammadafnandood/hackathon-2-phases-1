"""
Unit tests for the update command.
"""

import unittest
from unittest.mock import patch
from src.cli.update_command import handle_update_command
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList


class TestUpdateCommand(unittest.TestCase):
    
    def setUp(self):
        """Set up a controller with a task for testing."""
        self.todo_list = TodoList()
        self.controller = TaskController(self.todo_list)
    
    @patch('builtins.print')
    def test_handle_update_command_success(self, mock_print):
        """Test successfully updating a task."""
        # Add a task
        task = self.controller.add_task("Original Title", "Original Description")
        
        # Create a mock args object
        class MockArgs:
            id = 1
            title = "New Title"
            description = "New Description"
        
        args = MockArgs()
        
        # Call the function
        result = handle_update_command(self.controller, args)
        
        # Assertions
        self.assertTrue(result)
        # Check that the task was updated
        updated_task = self.controller.get_task_by_id(1)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
        # Check that the success message was printed
        mock_print.assert_called_with("Task updated successfully")
    
    @patch('builtins.print')
    def test_handle_update_command_not_found(self, mock_print):
        """Test updating a task that doesn't exist."""
        # Create a mock args object with non-existent ID
        class MockArgs:
            id = 99
            title = "New Title"
            description = "New Description"
        
        args = MockArgs()
        
        # Call the function
        result = handle_update_command(self.controller, args)
        
        # Assertions
        self.assertFalse(result)
        mock_print.assert_called_with("Error: Task with ID 99 not found")


if __name__ == '__main__':
    unittest.main()