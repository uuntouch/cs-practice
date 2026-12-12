import numpy as np

from load_data import load_data


def main():
    cars = load_data()
    mpg = np.array([car["mpg"] for car in cars])
    average = mpg.mean()
    above_average = mpg > average

    print(f"Форма массива MPG: {mpg.shape}")
    print(f"Средний MPG: {average:.2f}")
    print(f"Максимальный MPG: {mpg.max():.2f}")
    print(f"Автомобилей с MPG выше среднего: {np.count_nonzero(above_average)}")

    table = np.array([[car["weight"], car["mpg"]] for car in cars])
    print(f"Форма таблицы массы и MPG: {table.shape}")
    print("Первые три строки (масса в фунтах, MPG):")
    print(table[:3, :2])

    # Берём корреляцию между первым и вторым столбцами.
    correlation = np.corrcoef(table[:, 0], table[:, 1])[0, 1]
    print(f"Корреляция Пирсона между массой и MPG: {correlation:.3f}")


if __name__ == "__main__":
    main()
