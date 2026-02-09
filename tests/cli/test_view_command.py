"""
Unit tests for the view command.
"""

import unittest
from unittest.mock import patch
from src.cli.view_command import handle_view_command
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList


class TestViewCommand(unittest.TestCase):
    
    def setUp(self):
        """Set up a controller with some tasks for testing."""
        self.todo_list = TodoList()
        self.controller = TaskController(self.todo_list)
    
    @patch('builtins.print')
    def test_handle_view_command_with_tasks(self, mock_print):
        """Test viewing tasks when there are tasks in the list."""
        # Add some tasks
        self.controller.add_task("Task 1", "Description 1")
        task2 = self.controller.add_task("Task 2", "Description 2")
        # Manually set the completed status after creation
        task2.completed = True
        
        # Create a mock args object
        class MockArgs:
            pass
        
        args = MockArgs()
        
        # Call the function
        result = handle_view_command(self.controller, args)
        
        # Assertions
        self.assertTrue(result)
        # Check that print was called multiple times (header and task rows)
        self.assertTrue(mock_print.call_count >= 3)  # At least header, separator, and 2 tasks
    
    @patch('builtins.print')
    def test_handle_view_command_empty_list(self, mock_print):
        """Test viewing tasks when the list is empty."""
        # Create a mock args object
        class MockArgs:
            pass
        
        args = MockArgs()
        
        # Call the function
        result = handle_view_command(self.controller, args)
        
        # Assertions
        self.assertTrue(result)
        mock_print.assert_called_once_with("No tasks found.")


if __name__ == '__main__':
    unittest.main()