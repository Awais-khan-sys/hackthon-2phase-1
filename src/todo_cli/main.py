"""
Main entry point for the Todo Console Application
"""
from .cli.menu import Menu
from .cli.input_handler import InputHandler
from .cli.output_formatter import OutputFormatter
from .controllers.task_controller import TaskController
from ..todo_domain.repositories.in_memory_task_repository import InMemoryTaskRepository
from ..todo_domain.services.task_service import TaskService


def main():
    """
    Main function to run the Todo Console Application
    """
    # Initialize the domain layer
    repository = InMemoryTaskRepository()
    task_service = TaskService(repository)

    # Initialize the controllers
    task_controller = TaskController(task_service)

    # Initialize the CLI components
    input_handler = InputHandler()
    output_formatter = OutputFormatter()

    # Initialize the menu
    menu = Menu(task_controller, input_handler)

    print("Welcome to the Todo Console Application!")

    # Main application loop
    while menu.running:
        try:
            menu.display_menu()
            selection = input("Select an option (1-6): ").strip()

            if not menu.process_selection(selection):
                break  # Exit the loop if process_selection returns False
        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Goodbye!")
            break
        except Exception as e:
            output_formatter.display_error(f"An unexpected error occurred: {str(e)}")
            continue


if __name__ == "__main__":
    main()