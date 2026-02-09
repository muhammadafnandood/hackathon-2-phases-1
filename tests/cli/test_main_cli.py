"""
Unit tests for the main CLI and interactive menu.
"""

import unittest
from unittest.mock import patch, MagicMock
from src.cli.main_cli import (
    main_interactive, print_header, display_menu, 
    handle_add_task_interactive, handle_view_tasks_interactive,
    handle_update_task_interactive, handle_delete_task_interactive,
    handle_toggle_task_interactive, handle_exit_interactive
)
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList


class TestMainCLI(unittest.TestCase):
    
    def setUp(self):
        """Set up a controller for testing."""
        self.todo_list = TodoList()
        self.controller = TaskController(self.todo_list)
    
    @patch('builtins.print')
    def test_print_header(self, mock_print):
        """Test that the header is printed correctly."""
        print_header()
        # Check that print was called with the expected header
        self.assertTrue(mock_print.called)
    
    @patch('builtins.print')
    def test_display_menu(self, mock_print):
        """Test that the menu is displayed correctly."""
        display_menu()
        # Check that print was called multiple times for each menu option
        self.assertTrue(mock_print.call_count >= 6)  # At least 6 menu options
    
    @patch('builtins.input', side_effect=["Test Title", "Test Description"])
    @patch('builtins.print')
    def test_handle_add_task_interactive(self, mock_print, mock_input):
        """Test adding a task in interactive mode."""
        handle_add_task_interactive(self.controller)
        
        # Verify the task was added
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Title")
        self.assertEqual(tasks[0].description, "Test Description")
    
    @patch('builtins.input', side_effect=["Test Title", ""])  # Empty description
    @patch('builtins.print')
    def test_handle_add_task_interactive_no_description(self, mock_print, mock_input):
        """Test adding a task without description in interactive mode."""
        handle_add_task_interactive(self.controller)
        
        # Verify the task was added with empty description
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Title")
        self.assertEqual(tasks[0].description, "")
    
    @patch('builtins.input', side_effect=["", "Test Title Again"])  # First empty, then valid
    @patch('builtins.print')
    def test_handle_add_task_interactive_empty_title(self, mock_print, mock_input):
        """Test handling empty title in interactive mode."""
        # We can't easily test the retry behavior with this mock setup,
        # but we can at least verify the error message is printed
        handle_add_task_interactive(self.controller)
        # Check that an error message was printed
        error_printed = any("Error: Title cannot be empty" in str(call) for call in mock_print.call_args_list)
        self.assertTrue(error_printed)
    
    @patch('builtins.print')
    def test_handle_view_tasks_interactive_empty(self, mock_print):
        """Test viewing tasks when the list is empty in interactive mode."""
        handle_view_tasks_interactive(self.controller)
        
        # Check that the "No tasks found" message was printed
        found_message = any("No tasks found" in str(call) for call in mock_print.call_args_list)
        self.assertTrue(found_message)
    
    @patch('builtins.print')
    def test_handle_view_tasks_interactive_with_tasks(self, mock_print):
        """Test viewing tasks when there are tasks in interactive mode."""
        # Add a task first
        self.controller.add_task("Test Title", "Test Description")
        
        handle_view_tasks_interactive(self.controller)
        
        # Check that the task was displayed
        # Look for the task title in the print calls
        title_displayed = any("Test Title" in str(call) for call in mock_print.call_args_list)
        self.assertTrue(title_displayed)
    
    @patch('builtins.input', side_effect=["1", "Updated Title", "Updated Description"])
    @patch('builtins.print')
    def test_handle_update_task_interactive(self, mock_print, mock_input):
        """Test updating a task in interactive mode."""
        # Add a task first
        self.controller.add_task("Original Title", "Original Description")
        
        handle_update_task_interactive(self.controller)
        
        # Verify the task was updated
        task = self.controller.get_task_by_id(1)
        self.assertEqual(task.title, "Updated Title")
        self.assertEqual(task.description, "Updated Description")
    
    @patch('builtins.input', side_effect=["99"])  # Non-existent ID
    @patch('builtins.print')
    def test_handle_update_task_interactive_not_found(self, mock_print, mock_input):
        """Test updating a non-existent task in interactive mode."""
        handle_update_task_interactive(self.controller)
        
        # Check that the error message was printed
        error_printed = any("not found" in str(call).lower() for call in mock_print.call_args_list)
        self.assertTrue(error_printed)
    
    @patch('builtins.input', side_effect=["1"])
    @patch('builtins.print')
    def test_handle_delete_task_interactive(self, mock_print, mock_input):
        """Test deleting a task in interactive mode."""
        # Add a task first
        self.controller.add_task("Test Title", "Test Description")
        self.assertEqual(len(self.controller.view_tasks()), 1)
        
        handle_delete_task_interactive(self.controller)
        
        # Verify the task was deleted
        self.assertEqual(len(self.controller.view_tasks()), 0)
    
    @patch('builtins.input', side_effect=["99"])  # Non-existent ID
    @patch('builtins.print')
    def test_handle_delete_task_interactive_not_found(self, mock_print, mock_input):
        """Test deleting a non-existent task in interactive mode."""
        handle_delete_task_interactive(self.controller)
        
        # Check that the error message was printed
        error_printed = any("not found" in str(call).lower() for call in mock_print.call_args_list)
        self.assertTrue(error_printed)
    
    @patch('builtins.input', side_effect=["1"])
    @patch('builtins.print')
    def test_handle_toggle_task_interactive(self, mock_print, mock_input):
        """Test toggling a task in interactive mode."""
        # Add a task first
        task = self.controller.add_task("Test Title", "Test Description")
        self.assertFalse(task.completed)
        
        handle_toggle_task_interactive(self.controller)
        
        # Verify the task's completion status was toggled
        updated_task = self.controller.get_task_by_id(1)
        self.assertTrue(updated_task.completed)
    
    @patch('builtins.input', side_effect=["99"])  # Non-existent ID
    @patch('builtins.print')
    def test_handle_toggle_task_interactive_not_found(self, mock_print, mock_input):
        """Test toggling a non-existent task in interactive mode."""
        handle_toggle_task_interactive(self.controller)
        
        # Check that the error message was printed
        error_printed = any("not found" in str(call).lower() for call in mock_print.call_args_list)
        self.assertTrue(error_printed)
    
    @patch('builtins.print')
    def test_handle_exit_interactive(self, mock_print):
        """Test the exit function in interactive mode."""
        handle_exit_interactive()
        
        # Check that goodbye message was printed
        goodbye_printed = any("goodbye" in str(call).lower() for call in mock_print.call_args_list)
        self.assertTrue(goodbye_printed)


if __name__ == '__main__':
    unittest.main()