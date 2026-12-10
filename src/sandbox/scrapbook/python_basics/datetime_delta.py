from datetime import date, datetime, timedelta

DAYS_PER_YEAR: float = 365.2425  # average Gregorian year length
BILLION_SECONDS: timedelta = timedelta(seconds=1_000_000_000)


def safe_birthday(birth_date: date, year: int) -> date:
    """Return the birthday in a given year, moving 29 Feb to 28 Feb in non-leap years."""
    try:
        return birth_date.replace(year=year)
    except ValueError:
        return birth_date.replace(year=year, day=28)


def get_birth_date() -> date:
    """Ask the user for their date of birth using three separate inputs."""
    day: int = int(input("Enter your birth day: "))
    month: int = int(input("Enter your birth month: "))
    year: int = int(input("Enter your birth year: "))
    return date(year, month, day)


# 🟢 Challenge 1 - Days I'm Alive
def days_alive(birth_date: date, today: date) -> int:
    return (today - birth_date).days


# 🔵 Challenge 2 - Birthday Stats
def days_since_fifth_birthday(birth_date: date, today: date) -> int:
    fifth_birthday: date = safe_birthday(birth_date, birth_date.year + 5)
    return (today - fifth_birthday).days


def float_age(birth_date: date, today: date) -> float:
    return days_alive(birth_date, today) / DAYS_PER_YEAR


def weekday_born(birth_date: date) -> str:
    return birth_date.strftime("%A")


# 🟣 Bonus Challenge - More Reasons To Throw A Party
def billion_seconds_moment(birth_date: date) -> datetime:
    birth_datetime: datetime = datetime(birth_date.year, birth_date.month, birth_date.day)
    return birth_datetime + BILLION_SECONDS


def birthday_status(birth_date: date, today: date) -> str:
    birthday_this_year: date = safe_birthday(birth_date, today.year)
    if birthday_this_year < today:
        return "You have already celebrated your birthday this year. 🎉"
    if birthday_this_year == today:
        return "Your birthday is today! Happy birthday! 🎂"
    days_to_go: int = (birthday_this_year - today).days
    return f"You haven't celebrated yet this year — {days_to_go} days to go."


def main() -> None:
    birth_date: date = get_birth_date()
    today: date = date.today()

    print(f"\nYou have been alive for {days_alive(birth_date, today):,} days.")

    print(f"Days since your fifth birthday: {days_since_fifth_birthday(birth_date, today):,}")
    print(f"Your exact age: {float_age(birth_date, today):.1f}")
    print(f"You were born on a {weekday_born(birth_date)}.")

    milestone: datetime = billion_seconds_moment(birth_date)
    tense: str = "will be" if milestone > datetime.now() else "were"
    print(f"You {tense} 1,000,000,000 seconds old on {milestone.strftime('%A, %d %B %Y at %H:%M:%S')}.")
    print(birthday_status(birth_date, today))


if __name__ == "__main__":
    main()
