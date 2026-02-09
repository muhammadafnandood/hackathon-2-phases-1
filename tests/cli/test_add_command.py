"""
Unit tests for the add command.
"""

import unittest
from unittest.mock import Mock, patch
import io
import sys
from src.cli.add_command import handle_add_command
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList
from src.models.todo_item import TodoItem


class TestAddCommand(unittest.TestCase):
    
    def setUp(self):
        """Set up a mock controller for testing."""
        self.todo_list = TodoList()
        self.controller = TaskController(self.todo_list)
    
    @patch('builtins.print')
    def test_handle_add_command_success(self, mock_print):
        """Test successfully adding a command."""
        # Create a mock args object
        class MockArgs:
            title = "Test Title"
            description = "Test Description"
        
        args = MockArgs()
        
        # Call the function
        result = handle_add_command(self.controller, args)
        
        # Assertions
        self.assertTrue(result)
        mock_print.assert_called_once_with("Task added successfully with ID: 1")
        
        # Verify the task was added
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Title")
        self.assertEqual(tasks[0].description, "Test Description")
    
    @patch('builtins.print')
    def test_handle_add_command_success_no_description(self, mock_print):
        """Test adding a command without description."""
        # Create a mock args object
        class MockArgs:
            title = "Test Title"
            description = ""  # Default empty
        
        args = MockArgs()
        
        # Call the function
        result = handle_add_command(self.controller, args)
        
        # Assertions
        self.assertTrue(result)
        mock_print.assert_called_once_with("Task added successfully with ID: 1")
        
        # Verify the task was added with empty description
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Title")
        self.assertEqual(tasks[0].description, "")
    
    @patch('builtins.print')
    def test_handle_add_command_error(self, mock_print):
        """Test handling an error when adding a task."""
        # Create a mock args object with invalid title
        class MockArgs:
            title = ""  # This will cause an error
            description = "Test Description"
        
        args = MockArgs()
        
        # Call the function
        result = handle_add_command(self.controller, args)
        
        # Assertions
        self.assertFalse(result)
        # The error message will depend on the specific error raised by the controller
        self.assertTrue(mock_print.called)


if __name__ == '__main__':
    unittest.main()