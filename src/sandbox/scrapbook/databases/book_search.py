from collections.abc import Callable
from pathlib import Path

from sqlalchemy import Engine, create_engine, text

DB_PATH: Path = Path(__file__).parent / "data" / "textbook.sqlite3"

# Create an engine that connects to the SQLite database file
engine: Engine = create_engine(f"sqlite:///{DB_PATH}")

LINE: str = "-" * 40

# A search function takes no arguments and returns nothing
SearchFunction = Callable[[], None]


def run_query(query: str, params: dict[str, str | int]) -> None:
    """Run a parameterized query and print the matching books."""
    with engine.connect() as connection:
        results = connection.execute(text(query), params)
        rows = results.fetchall()

    print()
    print(LINE)
    print(f"Found {len(rows)} book(s)")
    print(LINE)

    for number, row in enumerate(rows, start=1):
        print(f"{number:>3}. {row.title} ({row.publication_year})")

    print(LINE)


def ask_year(prompt: str) -> int:
    """Ask for a year until the user types a whole number."""
    while True:
        user_input = input(prompt)
        try:
            return int(user_input)
        except ValueError:
            print("  Please enter a year as a number, e.g. 1937.")


def search_by_year() -> None:
    year = ask_year("Enter a year: ")
    query = "SELECT title, publication_year FROM books WHERE publication_year = :year"
    run_query(query, {"year": year})


def search_by_title() -> None:
    search_input = input("Enter part of a title: ")
    # Bind the full pattern as a value; never put :pattern inside quotes
    query = "SELECT title, publication_year FROM books WHERE title LIKE :pattern"
    run_query(query, {"pattern": f"%{search_input}%"})


def search_by_year_range() -> None:
    start = ask_year("Enter the start year: ")
    end = ask_year("Enter the end year: ")
    query = (
        "SELECT title, publication_year FROM books "
        "WHERE publication_year BETWEEN :start AND :end "
        "ORDER BY publication_year"
    )
    run_query(query, {"start": start, "end": end})


def search_by_year_range_and_title() -> None:
    search_input = input("Enter part of a title: ")
    start = ask_year("Enter the start year: ")
    end = ask_year("Enter the end year: ")
    query = (
        "SELECT title, publication_year FROM books "
        "WHERE title LIKE :pattern "
        "AND publication_year BETWEEN :start AND :end "
        "ORDER BY publication_year"
    )
    params: dict[str, str | int] = {
        "pattern": f"%{search_input}%",
        "start": start,
        "end": end,
    }
    run_query(query, params)


def show_menu(options: dict[str, tuple[str, SearchFunction]]) -> None:
    print()
    print("=" * 40)
    print("Book Search".center(40))
    print("=" * 40)
    for key, (label, _) in options.items():
        print(f"  {key}. {label}")
    print("  q. Quit")
    print()


def main() -> None:
    options: dict[str, tuple[str, SearchFunction]] = {
        "1": ("Search by year", search_by_year),
        "2": ("Search by title", search_by_title),
        "3": ("Search by year range", search_by_year_range),
        "4": ("Search by year range and title", search_by_year_range_and_title),
    }

    while True:
        show_menu(options)
        choice = input("Choose an option: ").strip().lower()

        if choice == "q":
            print("\nGoodbye!")
            break

        if choice in options:
            print()
            _, search_function = options[choice]
            search_function()
        else:
            print("  Invalid choice, please try again.")


if __name__ == "__main__":
    main()
