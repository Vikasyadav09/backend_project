import json
import os

FILE_NAME = "data.json"

def read_users():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as f:
        return json.load(f)

def write_users(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)