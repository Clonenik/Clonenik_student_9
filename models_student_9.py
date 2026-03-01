import json
import os

FILE_NAME = "study_sessions.json"

def load_sessions():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_sessions(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def clear_all_sessions():
    save_sessions([])