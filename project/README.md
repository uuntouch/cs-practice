# Анализ топливной экономичности автомобилей 1970–1982 годов

- **Автор** — Лозовой Никита
- **Дисциплина** — ОКНИ
- **Защита** — 22 декабря 2026 года

## Исследовательский вопрос

Как масса, регион происхождения и модельный год автомобиля связаны с расходом топлива?

## Данные

В Auto MPG есть 398 записей об автомобилях 1970–1982 модельных годов. Каждая строка — один автомобиль. В проекте используются `mpg` (мили на американский галлон в городском цикле), `weight` (масса в фунтах), `model_year` (две последние цифры модельного года) и `origin` (США, Европа или Япония). Поле `cylinders` используется в фильтре дашборда. В `horsepower` шесть пропусков, поэтому это поле исключено из расчётов. [Описание Auto MPG в UCI](https://archive.ics.uci.edu/dataset/9/auto+mpg), [CSV из seaborn-data](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/mpg.csv).

Чем больше MPG, тем дальше автомобиль проезжает на одном галлоне и тем меньше топлива расходует на 100 км. Для каждой строки расход переводится по формуле `235.215 / MPG`, затем полученные значения усредняются.

## Структура

| Путь | Назначение |
| --- | --- |
| [data/source.csv](data/source.csv) | Исходный CSV |
| [src/load_data.py](src/load_data.py) | Чтение CSV и преобразование типов |
| [src/analysis.py](src/analysis.py) | Расчёты на стандартном Python и запись ответов |
| [src/numpy_analysis.py](src/numpy_analysis.py) | Массивы, булева маска, срез и корреляция |
| [src/visualization.py](src/visualization.py) | Построение и сохранение четырёх графиков |
| [results/answers.txt](results/answers.txt) | Ответы, которые создаёт `analysis.py` |
| [charts/](charts/) | Четыре графика в PNG |
| [dashboard/](dashboard/) | Ссылка, скриншот и инструкция по воспроизведению дашборда |
| [requirements.txt](requirements.txt) | Зависимости Python |
| [report.md](report.md) | Выводы и ограничение датасета |
| [DEFENSE.md](DEFENSE.md) | Памятка к защите |

## Установка и запуск

Из корня репозитория выполните команды ниже. Для проекта подойдёт Python 3.10 или новее.

```bash
cd project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

В Windows PowerShell используйте `py -3 -m venv .venv` для создания окружения и `.\.venv\Scripts\Activate.ps1` для активации.

Запустите все скрипты из `project/`:

```bash
python src/load_data.py
python src/analysis.py
python src/numpy_analysis.py
python src/visualization.py
```

Загрузчик выводит количество прочитанных записей. Анализ выводит ответы в терминал и обновляет `results/answers.txt`. NumPy-скрипт выводит статистику в терминал. Визуализация обновляет PNG в `charts/`. Из другого каталога можно запустить любой скрипт по абсолютному пути. Каждый скрипт находит данные и папки для результатов относительно файла проекта.

## Графики

| График | Что показывает |
| --- | --- |
| [Средний MPG по годам](charts/mpg_by_year.png) | Как менялся средний MPG с 1970 по 1982 год |
| [Средний MPG по регионам](charts/mpg_by_region.png) | Средние значения для США, Европы и Японии |
| [Распределение MPG](charts/mpg_histogram.png) | Сколько автомобилей попало в каждый из 12 интервалов MPG |
| [Масса автомобиля и MPG](charts/mpg_vs_weight.png) | Как связаны масса в фунтах и MPG отдельных автомобилей |

## Дашборд

- [Открыть публичный дашборд в Yandex DataLens](https://datalens.yandex/vdz8shdxmgied?_share_link=public)
- [Скриншот дашборда](dashboard/dashboard.png)
- [Инструкция по воспроизведению и контрольные значения](dashboard/INSTRUCTIONS.md)
