"""
Unit tests for the TodoItem class.
"""

import unittest
from src.models.todo_item import TodoItem
from src.errors import ValidationError


class TestTodoItem(unittest.TestCase):
    
    def test_create_valid_todo_item(self):
        """Test creating a valid TodoItem with all attributes."""
        item = TodoItem(1, "Test Title", "Test Description", False)
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test Title")
        self.assertEqual(item.description, "Test Description")
        self.assertFalse(item.completed)
    
    def test_create_todo_item_defaults(self):
        """Test creating a TodoItem with minimal attributes."""
        item = TodoItem(1, "Test Title")
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test Title")
        self.assertEqual(item.description, "")
        self.assertFalse(item.completed)
    
    def test_create_todo_item_empty_title_error(self):
        """Test that creating a TodoItem with an empty title raises an error."""
        with self.assertRaises(ValueError):
            TodoItem(1, "")
    
    def test_create_todo_item_whitespace_only_title_error(self):
        """Test that creating a TodoItem with a whitespace-only title raises an error."""
        with self.assertRaises(ValueError):
            TodoItem(1, "   ")
    
    def test_create_todo_item_with_leading_trailing_spaces(self):
        """Test that leading/trailing spaces are stripped from the title."""
        item = TodoItem(1, "  Test Title  ", "  Test Description  ")
        self.assertEqual(item.title, "Test Title")
        self.assertEqual(item.description, "  Test Description  ")  # Description should not be stripped
    
    def test_repr_method(self):
        """Test the __repr__ method."""
        item = TodoItem(1, "Test Title", "Test Description", True)
        expected = "TodoItem(id=1, title='Test Title', description='Test Description', completed=True)"
        self.assertEqual(repr(item), expected)
    
    def test_str_method(self):
        """Test the __str__ method."""
        item = TodoItem(1, "Test Title", "Test Description", False)
        expected = "[1] Test Title - Pending"
        self.assertEqual(str(item), expected)
        
        item.completed = True
        expected = "[1] Test Title - Completed"
        self.assertEqual(str(item), expected)


if __name__ == '__main__':
    unittest.main()