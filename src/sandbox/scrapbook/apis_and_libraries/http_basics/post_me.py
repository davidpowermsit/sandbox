import requests

from sandbox.prompts import prompt_text

URL = "https://learningserver.masterschool.com/http-basics/post-me"


def main() -> None:
    username = prompt_text("Enter username: ")
    password = input("Enter password: ")

    # data= sends the values as form fields in the request body
    response = requests.post(URL, data={"username": username, "password": password}, timeout=10)

    print("Output:")
    print(response.text)


if __name__ == "__main__":
    main()
