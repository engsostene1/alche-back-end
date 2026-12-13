#!/usr/bin/python3
"""Export all employees' TODO lists to a JSON file using a REST API."""
import json
import requests


if __name__ == "__main__":
    """Fetch all employees and their TODOs, write to todo_all_employees.json."""
    base_url = "https://jsonplaceholder.typicode.com"

    users = requests.get("{}/users".format(base_url)).json()
    todos = requests.get("{}/todos".format(base_url)).json()

    usernames = {user.get("id"): user.get("username") for user in users}

    data = {}
    for task in todos:
        user_id = task.get("userId")
        data.setdefault(str(user_id), []).append({
            "username": usernames.get(user_id),
            "task": task.get("title"),
            "completed": task.get("completed")
        })

    with open("todo_all_employees.json", "w") as f:
        json.dump(data, f)
