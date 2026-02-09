"""
Unit tests for the exit command.
"""

import unittest
from unittest.mock import patch, call
from src.cli.exit_command import handle_exit_command
import sys


class TestExitCommand(unittest.TestCase):
    
    @patch('builtins.print')
    @patch('sys.exit')
    def test_handle_exit_command(self, mock_sys_exit, mock_print):
        """Test that the exit command prints the goodbye message and exits."""
        handle_exit_command()
        
        # Verify that print was called with the expected messages
        expected_calls = [
            call('\nThank you for using the Todo CLI application!'),
            call('Goodbye!\n')
        ]
        mock_print.assert_has_calls(expected_calls)
        
        # Verify that sys.exit was called
        mock_sys_exit.assert_called_once_with(0)


if __name__ == '__main__':
    unittest.main()