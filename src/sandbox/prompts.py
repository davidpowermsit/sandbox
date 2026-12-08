"""Helpers that keep asking the user until they type a valid answer."""


def prompt_text(prompt: str) -> str:
    """Ask until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def prompt_int(prompt: str, low: int | None = None, high: int | None = None) -> int:
    """Ask until the user enters a whole number, optionally between low and high."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low is not None and value < low:
            print(f"Please enter a number of at least {low}.")
        elif high is not None and value > high:
            print(f"Please enter a number no greater than {high}.")
        else:
            return value


def prompt_float(prompt: str, low: float | None = None, high: float | None = None) -> float:
    """Ask until the user enters a number, optionally between low and high."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("Please enter a number.")
            continue
        if low is not None and value < low:
            print(f"Please enter a number of at least {low}.")
        elif high is not None and value > high:
            print(f"Please enter a number no greater than {high}.")
        else:
            return value
