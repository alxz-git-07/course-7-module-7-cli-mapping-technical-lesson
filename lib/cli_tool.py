# lib/cli_tool.py


import argparse
# TODO: Import Task and User classes from models module
from models import Task, User
# TODO: Initialize an empty dictionary to store users
users={}

# TODO: Define function to handle adding a task
def add_task(args):
    user= users.get(args.user) or User(args.user)
    users[args.user]=user
    task=Task(args.title)
    user.add_task(task)
    
# TODO: Define function to handle completing a task
def complete_task(args):
    user=users.get(args.user)
    if user:
        for task in user.tasks:
            if task.title==args.title:
                task.complete()
                return
            print('Task not found')
        else:
            print('User not found')
    


def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI Tool")
    subparsers = parser.add_subparsers()

    # Subparser for add-task
    add_parser = subparsers.add_parser("add-task", help="Add a task for a user")
    add_parser.add_argument("user")
    add_parser.add_argument("title")
    add_parser.set_defaults(func=add_task)

    # Subparser for complete-task
    complete_parser = subparsers.add_parser("complete-task", help="Mark a user's task as complete")
    complete_parser.add_argument("user")
    complete_parser.add_argument("title")
    complete_parser.set_defaults(func=complete_task)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


