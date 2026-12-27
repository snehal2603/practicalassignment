"""Small JSON storage helpers. Uses only the Python standard library."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


def load_records(filename):
    path = DATA_DIR / filename
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"Warning: {filename} contains invalid JSON. Starting with an empty list.")
        return []


def save_records(filename, records):
    DATA_DIR.mkdir(exist_ok=True)
    path = DATA_DIR / filename
    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Enter a number less than or equal to {maximum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid whole number.")


def get_float(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = float(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Enter a value greater than or equal to {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Enter a value less than or equal to {maximum}.")
                continue
            return value
        except ValueError:
            print("Please enter a valid number.")
