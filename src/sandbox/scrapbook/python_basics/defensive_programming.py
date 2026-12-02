def number_from_list_of_digits(list_of_digits: list[int]) -> int:
    """
    This function gets a list of int digits, like [1, 4, 0]
    And returns the number made out of the digits, as int (140).
    If there is a problem with input values, raises a ValueError.
    If there is a problem with input types, raises a TypeError.
    """
    if type(list_of_digits) is not list:
        raise TypeError("input must be a list")
    if len(list_of_digits) == 0:
        raise ValueError("list must not be empty")
    if not all(type(d) is int for d in list_of_digits):
        raise TypeError("digits must be ints")
    number = 0
    for digit in list_of_digits:
        if type(digit) is not int:
            raise TypeError("digits must be ints")
        if digit < 0 or digit > 9:
            raise ValueError("digits must be between 0 and 9")
        number = number * 10 + digit
    return number
