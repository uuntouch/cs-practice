import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "source.csv"


def load_data(filename=DATA_PATH):
    cars = []

    with open(filename, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            # DictReader читает все значения как строки.
            row["mpg"] = float(row["mpg"])
            row["weight"] = float(row["weight"])
            row["cylinders"] = int(row["cylinders"])
            row["model_year"] = int(row["model_year"]) + 1900

            cars.append(row)

    return cars


if __name__ == "__main__":
    print(f"Загружено автомобилей: {len(load_data())}")
