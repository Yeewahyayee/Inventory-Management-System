#read and save product info from JSON 

import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
DATA_FILE = DATA_DIR / "inventory.json"

def load_inventory():
    """Load product data from the JSON file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        save_inventory([])
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            products = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(
            "The inventory JSON file contains invalid data."
        ) from error

    if not isinstance(products, list):
        raise ValueError("Inventory data must be a list.")
    return products

def save_inventory(products):
    """Save product data to the JSON file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            products,
            file,
            ensure_ascii=False,
            indent=4
        )

