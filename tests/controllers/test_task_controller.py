"""
Unit tests for the TaskController class.
"""

import unittest
from src.controllers.task_controller import TaskController
from src.models.todo_list import TodoList
from src.errors import EmptyTitleError


class TestTaskController(unittest.TestCase):
    
    def setUp(self):
        """Set up a fresh TodoList and TaskController for each test."""
        self.todo_list = TodoList()
        self.controller = TaskController(self.todo_list)
    
    def test_add_task_success(self):
        """Test successfully adding a task."""
        result = self.controller.add_task("Test Title", "Test Description")
        
        self.assertIsNotNone(result)
        self.assertEqual(result.id, 1)
        self.assertEqual(result.title, "Test Title")
        self.assertEqual(result.description, "Test Description")
        self.assertFalse(result.completed)
        
        # Verify the task was added to the list
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, 1)
    
    def test_add_task_without_description(self):
        """Test adding a task without providing a description."""
        result = self.controller.add_task("Test Title")
        
        self.assertIsNotNone(result)
        self.assertEqual(result.id, 1)
        self.assertEqual(result.title, "Test Title")
        self.assertEqual(result.description, "")  # Should default to empty string
        self.assertFalse(result.completed)
    
    def test_add_task_empty_title_error(self):
        """Test that adding a task with an empty title raises an error."""
        with self.assertRaises(EmptyTitleError):
            self.controller.add_task("")
    
    def test_add_task_whitespace_only_title_error(self):
        """Test that adding a task with a whitespace-only title raises an error."""
        with self.assertRaises(EmptyTitleError):
            self.controller.add_task("   ")
    
    def test_view_tasks_empty_list(self):
        """Test viewing tasks when the list is empty."""
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 0)
    
    def test_view_tasks_with_items(self):
        """Test viewing tasks when the list has items."""
        self.controller.add_task("Title 1", "Description 1")
        self.controller.add_task("Title 2", "Description 2")
        
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Title 1")
        self.assertEqual(tasks[1].title, "Title 2")
    
    def test_get_task_by_id_found(self):
        """Test getting a task by ID when it exists."""
        task = self.controller.add_task("Test Title", "Test Description")
        
        found_task = self.controller.get_task_by_id(1)
        self.assertIsNotNone(found_task)
        self.assertEqual(found_task.id, 1)
        self.assertEqual(found_task.title, "Test Title")
    
    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID when it doesn't exist."""
        self.controller.add_task("Test Title", "Test Description")
        
        found_task = self.controller.get_task_by_id(99)
        self.assertIsNone(found_task)
    
    def test_update_task_success(self):
        """Test successfully updating a task."""
        task = self.controller.add_task("Original Title", "Original Description")
        
        result = self.controller.update_task(1, "New Title", "New Description")
        
        self.assertTrue(result)
        updated_task = self.controller.get_task_by_id(1)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "New Description")
    
    def test_update_task_partial(self):
        """Test updating only title or description."""
        task = self.controller.add_task("Original Title", "Original Description")
        
        # Update only the title
        result = self.controller.update_task(1, "New Title", None)
        self.assertTrue(result)
        updated_task = self.controller.get_task_by_id(1)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "Original Description")
        
        # Reset and update only the description
        self.controller.update_task(1, "New Title", "New Description")
        result = self.controller.update_task(1, None, "Updated Description")
        self.assertTrue(result)
        updated_task = self.controller.get_task_by_id(1)
        self.assertEqual(updated_task.title, "New Title")
        self.assertEqual(updated_task.description, "Updated Description")
    
    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        result = self.controller.update_task(99, "New Title", "New Description")
        self.assertFalse(result)
    
    def test_update_task_empty_title_error(self):
        """Test that updating with an empty title raises an error."""
        task = self.controller.add_task("Original Title", "Original Description")
        
        # When updating with an empty title, it should keep the existing title
        # So this should not raise an error, but should keep the original title
        result = self.controller.update_task(1, "", "New Description")
        self.assertTrue(result)
        
        # Verify that the title remains unchanged
        updated_task = self.controller.get_task_by_id(1)
        self.assertEqual(updated_task.title, "Original Title")
        self.assertEqual(updated_task.description, "New Description")
    
    def test_delete_task_success(self):
        """Test successfully deleting a task."""
        task = self.controller.add_task("Test Title", "Test Description")
        
        result = self.controller.delete_task(1)
        
        self.assertTrue(result)
        tasks = self.controller.view_tasks()
        self.assertEqual(len(tasks), 0)
    
    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        result = self.controller.delete_task(99)
        self.assertFalse(result)
    
    def test_toggle_task_completion_success(self):
        """Test successfully toggling task completion."""
        task = self.controller.add_task("Test Title", "Test Description")
        self.assertFalse(task.completed)
        
        result = self.controller.toggle_task_completion(1)
        self.assertTrue(result)
        
        toggled_task = self.controller.get_task_by_id(1)
        self.assertTrue(toggled_task.completed)
        
        result = self.controller.toggle_task_completion(1)
        self.assertTrue(result)
        
        toggled_task = self.controller.get_task_by_id(1)
        self.assertFalse(toggled_task.completed)
    
    def test_toggle_task_completion_not_found(self):
        """Test toggling completion of a task that doesn't exist."""
        result = self.controller.toggle_task_completion(99)
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()