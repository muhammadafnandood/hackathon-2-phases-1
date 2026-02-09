"""
Unit tests for the validation module.
"""

import unittest
from src.utils.validation import validate_title, validate_task_id, sanitize_input


class TestValidation(unittest.TestCase):
    
    def test_validate_title_valid(self):
        """Test that valid titles return True."""
        self.assertTrue(validate_title("Valid Title"))
        self.assertTrue(validate_title("A"))  # Single character
        self.assertTrue(validate_title("Title with spaces"))
        self.assertTrue(validate_title("12345"))
    
    def test_validate_title_invalid_empty(self):
        """Test that empty titles return False."""
        self.assertFalse(validate_title(""))
        self.assertFalse(validate_title(None))
    
    def test_validate_title_invalid_whitespace_only(self):
        """Test that whitespace-only titles return False."""
        self.assertFalse(validate_title("   "))
        self.assertFalse(validate_title("\t"))
        self.assertFalse(validate_title("\n"))
        self.assertFalse(validate_title(" \t\n "))
    
    def test_validate_task_id_valid(self):
        """Test that valid task IDs return True."""
        self.assertTrue(validate_task_id(1))
        self.assertTrue(validate_task_id(100))
        self.assertTrue(validate_task_id(999999))
    
    def test_validate_task_id_invalid_none(self):
        """Test that None returns False."""
        self.assertFalse(validate_task_id(None))
    
    def test_validate_task_id_invalid_non_int(self):
        """Test that non-integer values return False."""
        self.assertFalse(validate_task_id("1"))
        self.assertFalse(validate_task_id(1.5))
        self.assertFalse(validate_task_id([]))
        self.assertFalse(validate_task_id({}))
    
    def test_validate_task_id_invalid_negative_or_zero(self):
        """Test that negative or zero IDs return False."""
        self.assertFalse(validate_task_id(0))
        self.assertFalse(validate_task_id(-1))
        self.assertFalse(validate_task_id(-100))
    
    def test_sanitize_input_normal(self):
        """Test normal input sanitization."""
        self.assertEqual(sanitize_input("Normal input"), "Normal input")
        self.assertEqual(sanitize_input("  Leading and trailing  "), "Leading and trailing")
    
    def test_sanitize_input_none(self):
        """Test that None input returns empty string."""
        self.assertEqual(sanitize_input(None), "")
    
    def test_sanitize_input_long_string(self):
        """Test that long strings are truncated to max length."""
        long_string = "A" * 1500  # Longer than default max length of 1000
        sanitized = sanitize_input(long_string)
        self.assertEqual(len(sanitized), 1000)
        self.assertEqual(sanitized, "A" * 1000)
    
    def test_sanitize_input_custom_max_length(self):
        """Test that custom max length is respected."""
        long_string = "A" * 150  # Longer than custom max length of 100
        sanitized = sanitize_input(long_string, max_length=100)
        self.assertEqual(len(sanitized), 100)
        self.assertEqual(sanitized, "A" * 100)


if __name__ == '__main__':
    unittest.main()