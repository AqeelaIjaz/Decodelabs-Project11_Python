"""
DecodeLabs -- Project 1: The To-Do List
Full Stack / Python Programming Track -- Batch 2026

Goal (as per brief):
    Build a program where users can add tasks to a list and view them.

Key skill: Lists (append & print loops / enumerate).
"""

from colorama import init, Fore, Style
import pyfiglet
import sys

init(autoreset=True)  # colorama: reset color after every print automatically


# ---------------------------------------------------------
# In-memory storage -- this IS the core lesson of Project 1:
# a single Python list holding every task the user adds.
# ---------------------------------------------------------
my_tasks = []


def show_banner():
    """Prints the ASCII title banner -- purely presentational."""
    banner = pyfiglet.figlet_format("TO-DO LIST", font="slant")
    print(Fore.CYAN + banner)
    print(Fore.YELLOW + "        DecodeLabs -- Python Programming -- Project 1")
    print(Fore.YELLOW + "        " + "-" * 46 + Style.RESET_ALL)


def show_menu():
    print()
    print(Fore.MAGENTA + "  [1] " + Style.RESET_ALL + "Add a task")
    print(Fore.MAGENTA + "  [2] " + Style.RESET_ALL + "View all tasks")
    print(Fore.MAGENTA + "  [3] " + Style.RESET_ALL + "Exit")
    print()


def add_task():
    """Reads a task from the user, validates it, appends it to the list."""
    task = input(Fore.GREEN + "  Enter a new task: " + Style.RESET_ALL).strip()

    # ---- Basic validation: never accept empty input ----
    if task == "":
        print(Fore.RED + "  ! Task cannot be empty. Nothing was added." + Style.RESET_ALL)
        return

    my_tasks.append(task)
    print(Fore.GREEN + f"  + Added: \"{task}\"" + Style.RESET_ALL)


def view_tasks():
    """Loops over the list and prints every task with its position number."""
    print()
    if not my_tasks:
        print(Fore.YELLOW + "  Your list is empty -- add a task first." + Style.RESET_ALL)
        return

    print(Fore.CYAN + "  YOUR TASKS" + Style.RESET_ALL)
    print(Fore.CYAN + "  " + "-" * 30 + Style.RESET_ALL)

    # enumerate() gives us both the index and the value in one clean loop --
    # the "professional" way to number a list, instead of range(len(...))
    for index, task in enumerate(my_tasks, start=1):
        print(f"  {Fore.WHITE}{index}. {task}")

    print(Fore.CYAN + "  " + "-" * 30 + Style.RESET_ALL)
    print(Fore.YELLOW + f"  Total tasks: {len(my_tasks)}" + Style.RESET_ALL)


def main():
    show_banner()

    while True:
        show_menu()
        choice = input(Fore.BLUE + "  Choose an option (1-3): " + Style.RESET_ALL).strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print(Fore.CYAN + "\n  Goodbye! Your session's tasks were:" + Style.RESET_ALL)
            view_tasks()
            print(Fore.MAGENTA + "\n  Thanks for using DecodeLabs To-Do List.\n" + Style.RESET_ALL)
            sys.exit()
        else:
            print(Fore.RED + "  ! Please choose 1, 2, or 3." + Style.RESET_ALL)


if __name__ == "__main__":
    main()
