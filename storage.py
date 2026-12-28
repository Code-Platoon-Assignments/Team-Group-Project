import csv
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


def load_csv(filename):
    path = DATA_DIR / filename
    if not path.exists():
        return []
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def save_csv(filename, rows, fieldnames):
    DATA_DIR.mkdir(exist_ok=True)
    with (DATA_DIR / filename).open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
