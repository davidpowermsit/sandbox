"""Reusable helpers for asking the user for input in the terminal.

Each helper keeps asking until the user gives a valid answer, so callers
never have to write their own retry loop.
"""

from collections.abc import Callable
from typing import TypeVar

Number = TypeVar("Number", int, float)


def prompt_text(prompt: str) -> str:
    """Ask until the user enters a non-empty string, returned stripped."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def prompt_int(
    prompt: str,
    low: int | None = None,
    high: int | None = None,
    error: str = "Please enter a whole number.",
) -> int:
    """Ask until the user enters a whole number, optionally between low and high (inclusive)."""
    return _prompt_number(prompt, int, low, high, error)


def prompt_float(
    prompt: str,
    low: float | None = None,
    high: float | None = None,
    error: str = "Please enter a number.",
) -> float:
    """Ask until the user enters a number, optionally between low and high (inclusive)."""
    return _prompt_number(prompt, float, low, high, error)


def _prompt_number(
    prompt: str,
    convert: Callable[[str], Number],
    low: Number | None,
    high: Number | None,
    error: str,
) -> Number:
    """Ask until input converts with `convert` and falls within any given bounds."""
    while True:
        try:
            value = convert(input(prompt).strip())
        except ValueError:
            print(error)
            continue

        if (low is not None and value < low) or (high is not None and value > high):
            print(_range_message(low, high))
        else:
            return value


def _range_message(low: float | None, high: float | None) -> str:
    """Describe the allowed range for whichever bounds are set."""
    if low is not None and high is not None:
        return f"Please enter a number between {low} and {high}."
    if low is not None:
        return f"Please enter a number of at least {low}."
    return f"Please enter a number no greater than {high}."
