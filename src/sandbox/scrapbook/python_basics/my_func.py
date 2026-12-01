# Exercise 1 - Count the occurence of a letter in a word


def char_counter(word: str, char: str) -> int | None:
    """
    The function returns the number of 'char'
    occurence in 'word' or 0 if there's no
    occurence.
    """
    try:
        total = 0
        for w in word:
            if w == char:
                total += 1
    except TypeError:
        total = None

    return total


# Exercise 2 - Check if email has @ symbol
def has_at_symbol(email: str) -> bool:
    """
    The function takes an email address
    and checks if it contains the "@" symbol.
    """
    char = "@"
    try:
        return char in email
    except TypeError:
        return False


# Exercise 3 - Check if a list contains two consecutive even numbers
def is_consecutive_even(numbers: list[int]) -> bool:
    """Return True if two consecutive numbers are even, else False."""
    try:
        previous_even = False
        for num in numbers:
            if num % 2 == 0:
                if previous_even:
                    return True
                previous_even = True
            else:
                previous_even = False
    except TypeError:
        return False
    return False
