"""
CLI command handler for adding tasks.
"""

import argparse


def create_add_parser(subparsers):
    """
    Create the argument parser for the add command.
    
    Args:
        subparsers: The subparsers object from the main argument parser
    """
    parser_add = subparsers.add_parser('add', help='Add a new task')
    parser_add.add_argument('--title', required=True, help='Title of the task (required)')
    parser_add.add_argument('--description', help='Description of the task (optional)', default='')
    return parser_add


def handle_add_command(controller, args):
    """
    Handle the add command.
    
    Args:
        controller: The TaskController instance
        args: The parsed command-line arguments
        
    Returns:
        bool: True if the command was handled successfully
    """
    try:
        result = controller.add_task(args.title, args.description)
        print(f"Task added successfully with ID: {result.id}")
        return True
    except Exception as e:
        print(f"Error: {str(e)}")
        return False