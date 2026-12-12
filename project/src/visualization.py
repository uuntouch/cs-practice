import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

from analysis import REGION_NAMES, average_by_group
from load_data import PROJECT_DIR, load_data

CHARTS_DIR = PROJECT_DIR / "charts"
CHART_COLOR = "#16777c"


def new_chart(title, x_label, y_label):
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.set(title=title, xlabel=x_label, ylabel=y_label)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dce4e8")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    return fig, ax


def save_chart(fig, filename):
    fig.savefig(CHARTS_DIR / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def plot_yearly_mpg(cars):
    by_year = average_by_group(cars, "model_year")
    years = sorted(by_year)
    averages = [by_year[year] for year in years]

    fig, ax = new_chart("Средний MPG по годам", "Модельный год", "Средний MPG")
    ax.plot(years, averages, color=CHART_COLOR, marker="o", linewidth=2)
    ax.set_xticks(years)
    save_chart(fig, "mpg_by_year.png")


def plot_regional_mpg(cars):
    by_origin = average_by_group(cars, "origin")
    labels = [REGION_NAMES[origin] for origin in by_origin]
    averages = list(by_origin.values())

    fig, ax = new_chart("Средний MPG по регионам", "Регион происхождения", "Средний MPG")
    bars = ax.bar(labels, averages, color=CHART_COLOR, width=0.55)
    ax.set_ylim(bottom=0)
    ax.margins(y=0.15)
    ax.bar_label(bars, fmt="%.2f", padding=4)
    save_chart(fig, "mpg_by_region.png")


def plot_mpg_histogram(cars):
    mpg = [car["mpg"] for car in cars]

    fig, ax = new_chart("Распределение MPG", "MPG", "Количество автомобилей, шт.")
    ax.hist(mpg, bins=12, color=CHART_COLOR, edgecolor="white", linewidth=1)
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    save_chart(fig, "mpg_histogram.png")


def plot_weight_mpg(cars):
    weights = [car["weight"] for car in cars]
    mpg = [car["mpg"] for car in cars]

    fig, ax = new_chart("Масса автомобиля и MPG", "Масса автомобиля, фунты", "MPG")
    ax.scatter(weights, mpg, color=CHART_COLOR, s=22, alpha=0.6, edgecolors="none")
    save_chart(fig, "mpg_vs_weight.png")


def main():
    # Скрипт сохраняет PNG и может работать без окна с графиком.
    plt.switch_backend("Agg")
    cars = load_data()
    CHARTS_DIR.mkdir(exist_ok=True)
    plot_yearly_mpg(cars)
    plot_regional_mpg(cars)
    plot_mpg_histogram(cars)
    plot_weight_mpg(cars)
    print(f"Графики сохранены в {CHARTS_DIR}")


if __name__ == "__main__":
    main()
