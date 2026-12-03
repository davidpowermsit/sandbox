from typing import Any

import httpx

URL = "https://www.themealdb.com/api/json/v1/1"


def search(food_name: str) -> dict[str, Any]:
    with httpx.Client(
        base_url=URL,
        timeout=10,
    ) as client:
        response = client.get("/search.php", params={"s": food_name})
        response.raise_for_status()  # exception for failed api call
        data: dict[str, Any] = response.json()
    return data


def main() -> None:
    print("Please enter the name of something you would like to cook\n")
    meal = input("Meal: ").strip().lower()
    data = search(meal)
    for meal in data["meals"]:
        print(f"Name: {meal['strMeal']}\n")
        print(meal["strInstructions"])
        print()


if __name__ == "__main__":
    main()
