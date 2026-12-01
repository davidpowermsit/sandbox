"""
Scrapbook: json.load / json.loads (reading) and json.dump / json.dumps (writing).
https://app.masterschool.com/campus/notion/1aa9418319f38009a586c2840d14cc5b
"""

import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data" / "json"
JSON_LOAD = DATA_DIR / "load.json"


print("JSON load and read exercise\n")
# --------------------------------------------------------------------------
print("Exercise - json.load: read a file into Python objects\n")

try:
    with open(JSON_LOAD) as file:
        users = json.load(file)
except OSError:
    print("load.json not found")
    users = []
except json.JSONDecodeError as err:
    print(f"grades.json is not valid JSON: {err}")
    users = []

new_user = {"id": 6, "name": "Jacinta", "age": 44}
users.append(new_user)

with open(JSON_LOAD, "w") as file:
    json.dump(users, file, indent=2)
