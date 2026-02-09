"""
Unit tests for the TodoList class.
"""

import unittest
from src.models.todo_list import TodoList
from src.models.todo_item import TodoItem


class TestTodoList(unittest.TestCase):
    
    def setUp(self):
        """Set up a fresh TodoList for each test."""
        self.todo_list = TodoList()
    
    def test_initial_state(self):
        """Test that a new TodoList is empty with next_id starting at 1."""
        self.assertEqual(len(self.todo_list.items), 0)
        self.assertEqual(self.todo_list.next_id, 1)
    
    def test_add_item(self):
        """Test adding an item to the list."""
        item = self.todo_list.add_item("Test Title", "Test Description")
        
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test Title")
        self.assertEqual(item.description, "Test Description")
        self.assertFalse(item.completed)
        self.assertEqual(self.todo_list.next_id, 2)
    
    def test_add_multiple_items(self):
        """Test adding multiple items assigns sequential IDs."""
        item1 = self.todo_list.add_item("Title 1")
        item2 = self.todo_list.add_item("Title 2")
        item3 = self.todo_list.add_item("Title 3")
        
        self.assertEqual(len(self.todo_list.items), 3)
        self.assertEqual(item1.id, 1)
        self.assertEqual(item2.id, 2)
        self.assertEqual(item3.id, 3)
        self.assertEqual(self.todo_list.next_id, 4)
    
    def test_get_all_items(self):
        """Test getting all items returns a copy of the list."""
        item1 = self.todo_list.add_item("Title 1")
        item2 = self.todo_list.add_item("Title 2")
        
        items = self.todo_list.get_all_items()
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0].id, 1)
        self.assertEqual(items[1].id, 2)
        
        # Modifying the returned list shouldn't affect the original
        items.pop()
        self.assertEqual(len(self.todo_list.items), 2)
    
    def test_get_item_by_id_found(self):
        """Test getting an item by ID when it exists."""
        item1 = self.todo_list.add_item("Title 1")
        item2 = self.todo_list.add_item("Title 2")
        
        found_item = self.todo_list.get_item_by_id(2)
        self.assertIsNotNone(found_item)
        self.assertEqual(found_item.id, 2)
        self.assertEqual(found_item.title, "Title 2")
    
    def test_get_item_by_id_not_found(self):
        """Test getting an item by ID when it doesn't exist."""
        item1 = self.todo_list.add_item("Title 1")
        
        found_item = self.todo_list.get_item_by_id(5)
        self.assertIsNone(found_item)
    
    def test_update_item_found(self):
        """Test updating an existing item."""
        item = self.todo_list.add_item("Original Title", "Original Description")
        
        result = self.todo_list.update_item(1, "New Title", "New Description")
        
        self.assertTrue(result)
        self.assertEqual(item.title, "New Title")
        self.assertEqual(item.description, "New Description")
    
    def test_update_item_partial(self):
        """Test updating only title or description."""
        item = self.todo_list.add_item("Original Title", "Original Description")
        
        # Update only the title
        result = self.todo_list.update_item(1, "New Title", None)
        self.assertTrue(result)
        self.assertEqual(item.title, "New Title")
        self.assertEqual(item.description, "Original Description")
        
        # Reset and update only the description
        item.title = "Original Title"
        result = self.todo_list.update_item(1, None, "New Description")
        self.assertTrue(result)
        self.assertEqual(item.title, "Original Title")
        self.assertEqual(item.description, "New Description")
    
    def test_update_item_keep_existing_when_empty(self):
        """Test that updating with empty title doesn't change the existing title."""
        item = self.todo_list.add_item("Original Title", "Original Description")
        
        # Update with empty title (should keep existing)
        result = self.todo_list.update_item(1, "", "New Description")
        self.assertTrue(result)
        self.assertEqual(item.title, "Original Title")  # Should remain unchanged
        self.assertEqual(item.description, "New Description")
    
    def test_update_item_not_found(self):
        """Test updating an item that doesn't exist."""
        result = self.todo_list.update_item(99, "New Title", "New Description")
        self.assertFalse(result)
    
    def test_delete_item_found(self):
        """Test deleting an existing item."""
        item1 = self.todo_list.add_item("Title 1")
        item2 = self.todo_list.add_item("Title 2")
        
        result = self.todo_list.delete_item(1)
        
        self.assertTrue(result)
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(self.todo_list.items[0].id, 2)
    
    def test_delete_item_not_found(self):
        """Test deleting an item that doesn't exist."""
        item1 = self.todo_list.add_item("Title 1")
        
        result = self.todo_list.delete_item(99)
        self.assertFalse(result)
        self.assertEqual(len(self.todo_list.items), 1)
    
    def test_toggle_completion_found(self):
        """Test toggling completion status of an existing item."""
        item = self.todo_list.add_item("Title", "Description")
        self.assertFalse(item.completed)
        
        result = self.todo_list.toggle_completion(1)
        self.assertTrue(result)
        self.assertTrue(item.completed)
        
        result = self.todo_list.toggle_completion(1)
        self.assertTrue(result)
        self.assertFalse(item.completed)
    
    def test_toggle_completion_not_found(self):
        """Test toggling completion status of an item that doesn't exist."""
        result = self.todo_list.toggle_completion(99)
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()