#!/usr/bin/python3
import requests
import sys


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: {} <employee_id>".format(sys.argv[0]))
        sys.exit(1)

    try:
        employee_id = int(sys.argv[1])
    except ValueError:
        print("Employee ID must be an integer")
        sys.exit(1)

    base_url = "https://jsonplaceholder.typicode.com"

    # Fetch employee info
    user_resp = requests.get("{}/users/{}".format(base_url, employee_id))
    user = user_resp.json()
    employee_name = user.get("name")

    # Fetch all TODOs for this employee
    todos_resp = requests.get(
        "{}/todos".format(base_url),
        params={"userId": employee_id}
    )
    todos = todos_resp.json()

    # Compute progress
    total_tasks = len(todos)
    done_tasks = [task for task in todos if task.get("completed") is True]

    # Print the header line
    print("Employee {} is done with tasks({}/{}):".format(
        employee_name, len(done_tasks), total_tasks
    ))

    # Print each completed task title (1 tab + 1 space indent)
    for task in done_tasks:
        print("\t {}".format(task.get("title")))
