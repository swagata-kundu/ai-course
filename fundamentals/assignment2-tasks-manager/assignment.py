import uuid
import bcrypt
import csv
import os


class User:
    def __init__(self):
        pass

    def add_user(self, user_name, password, user_id=None, hashed=False):
        self.user_id = user_id or str(uuid.uuid4())
        self.password = (
            password
            if hashed
            else bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode('utf8')
        )
        self.user_name = user_name
        print(f"User {self.user_name} with ID {self.user_id} added successfully.")
        return self


class Authentication:
    def __init__(self):
        self.users = {}
        
        
        self.current_user = None
        self.file_name = "users.csv"
        self.file_manager = FS(self.file_name)

    def register(self, user_name, password):
        if user_name in self.users:
            print("User already exists.")
            return None
        user = User()
        result = user.add_user(user_name, password)
        self.users[user_name] = user
        return result

    def login(self, user_name, password):
        if user_name not in self.users:
            return "User does not exist."
        user = self.users[user_name]
        if bcrypt.checkpw(password.encode("utf-8"), user.password):
            print(f"User {user_name} logged in successfully.")
            self.current_user = user
            return user.user_id
        else:
            return None

    def logout(self):
        if self.current_user:
            print(f"User {self.current_user.user_name} logged out successfully.")
            self.current_user = None
            return True
        return False

    def load_users(self):
        data = self.file_manager.load_file()

        for row in data:
            user = User()
            user.add_user(
                user_id=row[0], user_name=row[1], password=row[2].encode("utf-8"), hashed=True
            )
            self.users[user.user_name] = user
            

    def save_users(self):
        data = [
            [user.user_id, user.user_name, user.password]
            for user in self.users.values()
        ]
        self.file_manager.write_file(data=data)


class Task:
    def __init__(self, task_name, user_id, task_id=None, status=None):
        self.task_id = task_id or str(uuid.uuid4())
        self.task_name = task_name
        self.user_id = user_id
        self.status = status or "Pending"

    def __str__(self):
        return f"Task ID: {self.task_id}, Name: {self.task_name}, Status: {self.status}"

    def mark_completed(self):
        self.status = "Completed"
        return f"Task {self.task_name} marked as completed."


class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.file_name = "tasks.csv"
        self.file_manager = FS(self.file_name)

    def add_task(self, task_name, user_id):
        task = Task(task_name, user_id)
        self.tasks[task.task_id] = task
        self.save_tasks()
        return f"Task '{task_name}' added with ID {task.task_id}."

    def get_tasks(self, user_id):
        user_tasks = [
            str(task) for task in self.tasks.values() if task.user_id == user_id
        ]
        return user_tasks if user_tasks else None

    def view_task(self, user_id):
        tasks = self.get_tasks(user_id)
        if tasks:
            return "\n".join(tasks)
        else:
            return "No tasks found for this user."

    def delete_task(self, task_id):
        if task_id in self.tasks:
            del self.tasks[task_id]
            return f"Task with ID {task_id} deleted successfully."
        else:
            return "Task not found."

    def mark_complete(self, task_id):
        if task_id in self.tasks:
            return self.tasks[task_id].mark_completed()
        else:
            print("Task not found.")

    def load_tasks(self):
        data = self.file_manager.load_file()

        for row in data:
            task = Task(task_id=row[0], task_name=row[1], user_id=row[2], status=row[3])
            self.tasks[task.task_id] = task

    def save_tasks(self):
        data = [
            [task.task_id, task.task_name, task.user_id, task.status]
            for task in self.tasks.values()
        ]
        self.file_manager.write_file(data=data)


class FS:
    def __init__(self, path):
        self.path = path

    def load_file(self):
        if os.path.exists(self.path):
            with open(self.path, "r") as file:
                csv_reader = csv.reader(file)
                data_list = list(csv_reader)
                return data_list
        return []

    def write_file(self, data):
        with open(self.path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(data)
        print("data saved to file")


def main():
    auth = Authentication()
    task_manager = TaskManager()
    auth.load_users()
    while True:
        print("\nMenu:")
        print("1. Registration")
        print("2. Login")
        print("3. Exit")
        user_input = int(input("Enter your choice (1-2): "))

        if user_input == 1:
            user_name = input("Enter username: ")
            password = input("Enter password: ")
            print(auth.register(user_name, password))
            auth.save_users()
        elif user_input == 3:
            print("Goodbye!")
            break
        elif user_input == 2:
            user_name = input("Enter username: ")
            password = input("Enter password: ")
            user_id = auth.login(user_name, password)
            if user_id:
                print(f"Logged in as {user_name}.")
                task_manager.load_tasks()
                while True:
                    print("\nTask Menu:")
                    print("1. Add Task")
                    print("2. View Tasks")
                    print("3. Mark Task Completed")
                    print("4. Delete Task")
                    print("5. Logout")
                    task_input = int(input("Enter your choice (1-5): "))

                    if task_input == 1:
                        task_name = input("Enter task name: ")
                        print(task_manager.add_task(task_name, user_id))
                        task_manager.save_tasks()
                    elif task_input == 2:
                        print(task_manager.view_task(user_id))
                    elif task_input == 3:
                        task_id = input("Enter task ID to mark as completed: ")
                        print(task_manager.mark_complete(task_id))
                        task_manager.save_tasks()
                    elif task_input == 4:
                        task_id = input("Enter task ID to delete: ")
                        print(task_manager.delete_task(task_id))
                        task_manager.save_tasks()
                    elif task_input == 5:
                        auth.logout()
                        user_id = None
                        break
                    else:
                        print("Invalid choice. Please try again.")
            else:
                print("Login failed.")


if __name__ == "__main__":
    main()
