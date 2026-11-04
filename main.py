"""Launch the desktop calculator, or use the optional command-line mode."""

import argparse

from Backend.Calculator import calculate, find_operators


def run_command_line() -> None:
    expression = input("Enter an expression: ")
    try:
        for operator in find_operators(expression):
            print(
                f"Found {operator['value']!r} at index {operator['index']} "
                f"(priority {operator['priority']})"
            )
        print(f"Result: {calculate(expression)}")
    except (ValueError, ZeroDivisionError, OverflowError, TypeError) as error:
        print(f"Error: {error}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Expression calculator")
    parser.add_argument(
        "--cli",
        action="store_true",
        help="run the command-line calculator instead of the desktop interface",
    )
    arguments = parser.parse_args()

    if arguments.cli:
        run_command_line()
    else:
        from Frontend.App import main as run_desktop_app

        run_desktop_app()


if __name__ == "__main__":
    main()
