import pytest

from sandbox.prompts import prompt_float, prompt_int, prompt_text


def fake_input(monkeypatch: pytest.MonkeyPatch, *answers: str) -> None:
    """Make input() return each answer in turn."""
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt: next(replies))


def test_prompt_text_skips_empty_answers(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_input(monkeypatch, "", "   ", "  Alien  ")
    assert prompt_text("Title: ") == "Alien"


def test_prompt_int_skips_non_numbers(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_input(monkeypatch, "abc", "1.5", "7")
    assert prompt_int("Number: ") == 7


def test_prompt_int_without_limits_accepts_any_number(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_input(monkeypatch, "-1000")
    assert prompt_int("Number: ") == -1000


def test_prompt_int_skips_numbers_out_of_range(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_input(monkeypatch, "-1", "11", "10")
    assert prompt_int("Choice: ", 0, 10) == 10


def test_prompt_float_skips_non_numbers(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_input(monkeypatch, "great", "7.5")
    assert prompt_float("Rating: ", 0, 10) == 7.5


def test_prompt_float_skips_numbers_out_of_range(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_input(monkeypatch, "10.1", "9.9")
    assert prompt_float("Rating: ", 0, 10) == 9.9
