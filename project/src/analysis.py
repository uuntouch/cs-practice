from load_data import PROJECT_DIR, load_data


REGION_NAMES = {"usa": "США", "europe": "Европа", "japan": "Япония"}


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
    # Сначала переводим MPG в л/100 км для каждого автомобиля.
    return sum(235.215 / car["mpg"] for car in cars) / len(cars)


def format_answers(cars):
    by_origin = average_by_group(cars, "origin")
    by_year = average_by_group(cars, "model_year")

    best_origin = max(by_origin, key=by_origin.get)
    usa_mpg = by_origin["usa"]
    japan_mpg = by_origin["japan"]

    answers = [
        f"Количество автомобилей: {len(cars)}",
        f"Средний MPG: {average_mpg(cars):.2f}",
        f"Средний расход: {average_consumption(cars):.2f} л/100 км",
        f"Регион с максимальным средним MPG: {REGION_NAMES[best_origin]} "
        f"({by_origin[best_origin]:.2f} MPG)",
        "",
        "Средний MPG по регионам:",
    ]

    for origin in REGION_NAMES:
        answers.append(f"{REGION_NAMES[origin]}: {by_origin[origin]:.2f} MPG")

    answers.extend(["", "Средний MPG по модельным годам:"])
    for year in sorted(by_year):
        answers.append(f"{year}: {by_year[year]:.2f} MPG")

    answers.extend([
        "",
        "Сравнение США и Японии:",
        f"США: {usa_mpg:.2f} MPG",
        f"Япония: {japan_mpg:.2f} MPG",
        f"Разница (Япония − США): {japan_mpg - usa_mpg:.2f} MPG",
    ])
    return "\n".join(answers)


def main():
    cars = load_data()
    result = format_answers(cars)

    output = PROJECT_DIR / "results" / "answers.txt"
    output.parent.mkdir(exist_ok=True)
    output.write_text(result + "\n", encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()
