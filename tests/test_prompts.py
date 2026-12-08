from collections.abc import Iterator

import pytest

from sandbox.prompts import prompt_float, prompt_int, prompt_text


def feed(monkeypatch: pytest.MonkeyPatch, *answers: str) -> None:
    """Make input() return each answer in turn."""
    replies: Iterator[str] = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt: next(replies))


class TestPromptText:
    def test_returns_stripped_text(self, monkeypatch: pytest.MonkeyPatch) -> None:
        feed(monkeypatch, "  Alien  ")
        assert prompt_text("Title: ") == "Alien"

    def test_asks_again_when_empty(self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
        feed(monkeypatch, "", "   ", "Alien")
        assert prompt_text("Title: ") == "Alien"
        assert capsys.readouterr().out.count("Input cannot be empty") == 2


class TestPromptInt:
    def test_returns_int(self, monkeypatch: pytest.MonkeyPatch) -> None:
        feed(monkeypatch, " 42 ")
        assert prompt_int("Number: ") == 42

    def test_no_bounds_accepts_any_int(self, monkeypatch: pytest.MonkeyPatch) -> None:
        feed(monkeypatch, "-1000000")
        assert prompt_int("Number: ") == -1_000_000

    def test_asks_again_on_non_number(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        feed(monkeypatch, "abc", "1.5", "7")
        assert prompt_int("Number: ") == 7
        assert capsys.readouterr().out.count("Please enter a whole number.") == 2

    def test_custom_error_message(self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
        feed(monkeypatch, "soon", "1937")
        assert prompt_int("Year: ", error="Enter a year, e.g. 1937.") == 1937
        assert "Enter a year, e.g. 1937." in capsys.readouterr().out

    def test_asks_again_when_out_of_range(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        feed(monkeypatch, "-1", "11", "10")
        assert prompt_int("Choice: ", 0, 10) == 10
        assert capsys.readouterr().out.count("between 0 and 10") == 2

    def test_bounds_are_inclusive(self, monkeypatch: pytest.MonkeyPatch) -> None:
        feed(monkeypatch, "0")
        assert prompt_int("Choice: ", 0, 10) == 0

    def test_only_low_bound(self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
        feed(monkeypatch, "4", "5")
        assert prompt_int("Number: ", low=5) == 5
        assert "at least 5" in capsys.readouterr().out

    def test_only_high_bound(self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
        feed(monkeypatch, "6", "5")
        assert prompt_int("Number: ", high=5) == 5
        assert "no greater than 5" in capsys.readouterr().out


class TestPromptFloat:
    def test_returns_float(self, monkeypatch: pytest.MonkeyPatch) -> None:
        feed(monkeypatch, "7.5")
        assert prompt_float("Rating: ", 0, 10) == 7.5

    def test_asks_again_on_non_number(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        feed(monkeypatch, "great", "8")
        assert prompt_float("Rating: ", 0, 10) == 8.0
        assert "Please enter a number." in capsys.readouterr().out

    def test_asks_again_when_out_of_range(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        feed(monkeypatch, "10.1", "9.9")
        assert prompt_float("Rating: ", 0, 10) == 9.9
        assert "between 0 and 10" in capsys.readouterr().out
