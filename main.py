import json
import argparse as ap
import os
from datetime import datetime
import time


class TaskTracker:

    def __init__(self, filename='tracker.json'):
        self.filename = filename
        self.valid_statuses = ['todo', 'in-progress', 'done']
        self.tasks = self.load_tasks()

    def load_tasks(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
                for task in data:
                    if task['status'] not in self.valid_statuses:
                        task['status'] = 'todo'
                return data
        except FileNotFoundError:
            return {}

    def save_tasks(self):
        with open(self.filename, 'a+', encoding='utf-8') as file:
            json.dump(self.tasks, file, indent=2)

    def get_next_id(self):
        if not self.tasks:
            return 1
        return max(self.task['id'] for task in self.tasks) + 1

    def add_data(self, description):
        task = {
            'id': self.get_next_id(),
            'description': description,
            'status': 'todo',
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.save_tasks()
        print(f"Task with ID: {task['id']} added successfully")
        return





def print_help():
    print("Help: ")

def interactive_mode():
    tracker = TaskTracker()

    print("TaskTracker in interactive mode\n"
          "Type 'help' for more information")

    while True:
        try:
            user_input = input("task-cli> ").strip()
            parts = user_input.split(' ')
            if not user_input:
                continue
            if user_input == 'exit':
                break
            if user_input == 'help':
                print_help()
            if len(parts) < 2:
                print("Incorrect args or command")
            command = parts[0].lower()
            args = parts[1:]
            if command == 'add':
                pass
        except KeyboardInterrupt:
            print("\nUse 'exit' to quit or Ctrl+D to exit immediately")

def main():
    interactive_mode()

main()
