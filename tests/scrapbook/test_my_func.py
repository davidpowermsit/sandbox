from sandbox.scrapbook.python_basics.my_func import char_counter, has_at_symbol, is_consecutive_even

"""
README!!!!!
For each of the following functions,
write 4 - 5 test cases to make the functions fail.
No need (Don't) to look at the function implementation.
"""

"""
Exercise 1
function: char_counter(word, char)
Explanation:
    The function returns the number of occurrence of 'char'
    in 'word' or 0 in all other cases.
"""


# Write your test cases for char_counter function here.
def test_char_counter_test1() -> None:
    assert char_counter("charless", "l") == 1


"""
Exercise 2
function: has_at_symbol(email)
Explanation:
    The function takes an email address as a parameter
    and return True if it has the @ symbol or False
    in all other cases.
"""


# Write your test cases for has_at_symbol function here.
def test_email_detected() -> None:
    given = "david@school.com"
    expected = True
    actual = has_at_symbol(given)
    assert expected == actual


"""
Exercise 3
function: is_consecutive_even(numbers)
Explanation:
    Takes a list of numbers and
    return True if two consecutive
    numbers are even else return False in
    all other cases
"""


# Write your test cases for is_consecutive_even function here.
def test_consecutive_even_finds_even() -> None:
    given = [1, 2, 2, 1]
    expected = True
    actual = is_consecutive_even(given)
    assert expected == actual


def test_consecutive_even_dosent_find_even() -> None:
    given = [2, 9, 9, 2]
    expected = False
    actual = is_consecutive_even(given)
    assert expected == actual
