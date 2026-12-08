from sandbox.prompts import prompt_int

limit: int = 1000


def main() -> None:
    total: int = 0

    while total < limit:
        user_value = prompt_int("Please enter a value: ")
        total += user_value

    print(f"The Total is: {total}")


if __name__ == "__main__":
    main()
