import json


def load_users():
    with open("users_data.json", "r", encoding="utf-8") as file:
      return json.load(file)

