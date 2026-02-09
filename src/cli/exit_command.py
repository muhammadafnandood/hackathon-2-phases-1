"""
CLI command handler for exiting the application.
"""

import sys


def handle_exit_command():
    """
    Handle the exit command.
    
    This function displays a friendly goodbye message and terminates the application.
    """
    print("\nThank you for using the Todo CLI application!")
    print("Goodbye!\n")
    sys.exit(0)