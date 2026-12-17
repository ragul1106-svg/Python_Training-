"""Week 1 Weekly Assessment | Task 2: Files, APIs, and Environment Variables."""

import csv
import json
import os
import requests
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EMP_CSV = os.path.join(BASE_DIR, "..", "Task1", "employees.csv")


def process_employee_files() -> None:
    """Read employees.csv with DictReader and write employees.json + high_earners.csv."""
    with open(EMP_CSV, mode="r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for r in rows:
        r["id"] = int(r["id"])
        r["salary"] = int(r["salary"])

    with open(os.path.join(BASE_DIR, "employees.json"), mode="w", encoding="utf-8") as jf:
        json.dump(rows, jf, indent=2)

    high_earners = [r for r in rows if r["salary"] > 50000]
    with open(os.path.join(BASE_DIR, "high_earners.csv"), mode="w", newline="", encoding="utf-8") as hf:
        writer = csv.DictWriter(hf, fieldnames=["id", "name", "department", "salary", "city"])
        writer.writeheader()
        writer.writerows(high_earners)

    print(f"Rows read: {len(rows)} | High earners: {len(high_earners)}")


def fetch_users_api() -> None:
    """Call JSONPlaceholder API safely with timeout and error handling."""
    load_dotenv(os.path.join(BASE_DIR, ".env"))
    api_key = os.getenv("API_KEY", "")
    headers = {"X-API-Key": api_key} if api_key else {}

    base_url = "https://jsonplaceholder.typicode.com"

    try:
        resp = requests.get(f"{base_url}/users", headers=headers, timeout=5)
        resp.raise_for_status()
        users = resp.json()

        for user in users[:3]:
            print(f"{user['id']} - {user['name']} - {user['email']}")

        # Parse nested JSON fields safely with .get()
        parsed_users = [
            {
                "id": u.get("id"),
                "name": u.get("name"),
                "email": u.get("email"),
                "city": u.get("address", {}).get("city"),
                "company": u.get("company", {}).get("name"),
            }
            for u in users
        ]
        with open(os.path.join(BASE_DIR, "users.json"), mode="w", encoding="utf-8") as uf:
            json.dump(parsed_users, uf, indent=2)

    except requests.exceptions.Timeout:
        print("Request timed out after 5 seconds.")
    except requests.exceptions.ConnectionError:
        print("Connection error while reaching API.")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error: {err}")

    # Handle 404 on /users/9999
    try:
        missing_resp = requests.get(f"{base_url}/users/9999", timeout=5)
        if missing_resp.status_code == 404:
            print("/users/9999 -> 404 Not found")
        else:
            missing_resp.raise_for_status()
    except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as err:
        print(f"Error checking /users/9999: {err}")


if __name__ == "__main__":
    process_employee_files()
    fetch_users_api()
