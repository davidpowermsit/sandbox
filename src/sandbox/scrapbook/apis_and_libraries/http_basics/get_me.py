import requests

from sandbox.prompts import prompt_text

URL = "https://learningserver.masterschool.com/http-basics/get-me"


def main() -> None:
    name = prompt_text("Enter name: ")
    color = prompt_text("Enter color: ")

    # requests builds the query string: ?name=...&color=...
    response = requests.get(URL, params={"name": name, "color": color}, timeout=10)

    print("Output:")
    print(response.text)


if __name__ == "__main__":
    main()
