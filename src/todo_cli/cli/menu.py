"""
Menu component for the Todo Console Application
"""
from typing import Callable
from .output_formatter import OutputFormatter


class Menu:
    """
    Handles menu display and navigation logic
    """

    def __init__(self, task_controller, input_handler):
        self.task_controller = task_controller
        self.input_handler = input_handler
        self.output_formatter = OutputFormatter()
        self.running = True

    def display_menu(self):
        """
        Display the main menu options
        """
        self.output_formatter.display_main_menu()

    def handle_add_task(self):
        """
        Handle the add task command flow
        """
        try:
            title = self.input_handler.get_task_title()
            description = self.input_handler.get_task_description()
            task = self.task_controller.add_task(title, description)
            self.output_formatter.display_add_task_success(task)
        except InvalidTaskData as e:
            self.output_formatter.display_error(str(e))
        except Exception as e:
            self.output_formatter.display_error(f"An error occurred while adding task: {str(e)}")

    def handle_view_tasks(self):
        """
        Handle the view tasks command flow
        """
        try:
            tasks = self.task_controller.view_tasks()
            self.output_formatter.display_tasks(tasks)
        except Exception as e:
            self.output_formatter.display_error(f"An error occurred while viewing tasks: {str(e)}")

    def handle_update_task(self):
        """
        Handle the update task command flow
        """
        try:
            task_id = self.input_handler.get_task_id()
            # Get the current task to show current values
            current_task = self.task_controller.get_task(task_id)

            print(f"Current task: ID {current_task.id}, Title: '{current_task.title}', Description: '{current_task.description}', Completed: {current_task.completed}")

            new_title = self.input_handler.get_updated_title()
            new_description = self.input_handler.get_updated_description()

            # If user didn't provide a new title, keep the current one
            if new_title is None:
                new_title = current_task.title

            # If user didn't provide a new description, keep the current one
            if new_description is None:
                new_description = current_task.description

            updated_task = self.task_controller.update_task(
                task_id,
                new_title,
                new_description,
                None  # Don't change completion status here
            )
            self.output_formatter.display_update_task_success(updated_task)
        except TaskNotFound as e:
            self.output_formatter.display_error(str(e))
        except InvalidTaskData as e:
            self.output_formatter.display_error(str(e))
        except Exception as e:
            self.output_formatter.display_error(f"An error occurred while updating task: {str(e)}")

    def handle_delete_task(self):
        """
        Handle the delete task command flow
        """
        try:
            task_id = self.input_handler.get_task_id()
            task = self.task_controller.get_task(task_id)

            if self.input_handler.confirm_deletion(task.title):
                success = self.task_controller.delete_task(task_id)
                if success:
                    self.output_formatter.display_delete_task_success(task_id)
            else:
                self.output_formatter.display_message("Deletion cancelled.")
        except TaskNotFound as e:
            self.output_formatter.display_error(str(e))
        except Exception as e:
            self.output_formatter.display_error(f"An error occurred while deleting task: {str(e)}")

    def handle_toggle_task_completion(self):
        """
        Handle the toggle task completion command flow
        """
        try:
            task_id = self.input_handler.get_task_id()
            task = self.task_controller.toggle_task_completion(task_id)
            self.output_formatter.display_toggle_task_success(task)
        except TaskNotFound as e:
            self.output_formatter.display_error(str(e))
        except Exception as e:
            self.output_formatter.display_error(f"An error occurred while toggling task: {str(e)}")

    def handle_exit(self):
        """
        Handle the exit command
        """
        print("\nThank you for using the Todo Console Application. Goodbye!")
        self.running = False

    def process_selection(self, selection: str) -> bool:
        """
        Process the user's menu selection and execute the corresponding command
        Returns True if the application should continue running, False if it should exit
        """
        try:
            choice = int(selection)
            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_toggle_task_completion()
            elif choice == 6:
                self.handle_exit()
                return False
            else:
                self.output_formatter.display_error("Invalid menu option. Please select 1-6.")
        except ValueError:
            self.output_formatter.display_error("Please enter a valid number (1-6).")
        except Exception as e:
            self.output_formatter.display_error(f"An unexpected error occurred: {str(e)}")

        return True