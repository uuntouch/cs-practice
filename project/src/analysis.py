from load_data import PROJECT_DIR, load_data


def average_mpg(cars):
    return sum(car["mpg"] for car in cars) / len(cars)


def average_by_group(cars, key):
    groups = {}

    for car in cars:
        category = car[key]

        if category not in groups:
            groups[category] = []

        groups[category].append(car["mpg"])

    return {
        category: sum(values) / len(values)
        for category, values in groups.items()
    }


def average_consumption(cars):
    return sum(235.215 / car["mpg"] for car in cars) / len(cars)


def main():
    cars = load_data()

    by_origin = average_by_group(cars, "origin")
    by_year = average_by_group(cars, "model_year")

    best_origin = max(by_origin, key=by_origin.get)

    answers = [
        f"Количество автомобилей: {len(cars)}",
        f"Средний MPG: {average_mpg(cars):.2f}",
        f"Самый экономичный регион: {best_origin}",
        "\nСредний MPG по годам:",
    ]

    for year in sorted(by_year):
        answers.append(f"{year}: {by_year[year]:.2f}")

    answers.extend([
        "\nСравнение регионов:",
        f"США: {by_origin['usa']:.2f} MPG",
        f"Япония: {by_origin['japan']:.2f} MPG",
        f"\nСредний расход: {average_consumption(cars):.2f} л/100 км",
    ])

    result = "\n".join(answers)

    print(result)

    output = PROJECT_DIR / "results" / "answers.txt"
    output.parent.mkdir(exist_ok=True)
    output.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
