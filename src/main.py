import sys
import os

# Ensure project root is in sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.todo import TaskManager

def main():
    manager = TaskManager()
    print("Welcome to Todo App")
    print("Commands: add, list, complete, update, delete, exit")

    while True:
        try:
            command_line = input("> ").strip().split(maxsplit=1)
            if not command_line:
                continue
            
            command = command_line[0].lower()

            if command == "exit":
                print("Goodbye!")
                break
            
            elif command == "add":
                title = input("Title: ").strip()
                if not title:
                    print("Error: Title cannot be empty.")
                    continue
                description = input("Description: ").strip()
                task = manager.add_task(title, description)
                print(f"Task added with ID {task.id}.")
            
            elif command == "list" or command == "view":
                tasks = manager.get_all_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    print(f"{ 'ID':<4} | { 'Done':<6} | { 'Title':<20} | { 'Description'}")
                    print("-" * 50)
                    for task in tasks:
                        status = "[x]" if task.completed else "[ ]"
                        print(f"{task.id:<4} | {status:<6} | {task.title:<20} | {task.description}")

            elif command == "complete" or command == "mark":
                try:
                    task_id = int(input("Task ID: "))
                    if manager.mark_complete(task_id):
                        print(f"Task {task_id} marked as complete.")
                    else:
                        print(f"Error: Task with ID {task_id} not found.")
                except ValueError:
                    print("Error: Invalid ID. Please enter a number.")
            
            elif command == "update":
                try:
                    task_id = int(input("Task ID: "))
                    task = manager.get_task(task_id)
                    if not task:
                        print(f"Error: Task with ID {task_id} not found.")
                        continue
                    
                    new_title = input(f"New Title (leave blank to keep '{task.title}'): ").strip()
                    new_desc = input(f"New Description (leave blank to keep '{task.description}'): ").strip()
                    
                    title_arg = new_title if new_title else None
                    desc_arg = new_desc if new_desc else None
                    
                    try:
                        if manager.update_task(task_id, title=title_arg, description=desc_arg):
                            print(f"Task {task_id} updated.")
                    except ValueError as e:
                        print(f"Error: {e}")
                        
                except ValueError:
                    print("Error: Invalid ID. Please enter a number.")

            elif command == "delete":
                try:
                    task_id = int(input("Task ID: "))
                    if manager.delete_task(task_id):
                        print(f"Task {task_id} deleted.")
                    else:
                        print(f"Error: Task with ID {task_id} not found.")
                except ValueError:
                    print("Error: Invalid ID. Please enter a number.")

            else:
                print(f"Unknown command: {command}")

        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
