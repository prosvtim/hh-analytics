# src/salary_charts.py

import os
import numpy as np
import matplotlib.pyplot as plt
from src.config import PROFESSIONS


def plot_salary_distribution(salaries, title, filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    data = [s for s in salaries if 0 < s <= 450_000]
    if not data:
        return

    bins = np.arange(0, 470_000, 20_000)
    plt.figure(figsize=(9, 5))
    plt.hist(data, bins=bins)
    plt.title(title)
    plt.xlabel('Зарплата')
    plt.ylabel('Кол-во вакансий')
    plt.grid(True)
    plt.savefig(filename)
    plt.close()


def plot_salary_overlay(df):
    os.makedirs("output/salary", exist_ok=True)   # ✅ ВОТ ЭТОГО НЕ ХВАТАЛО

    plt.figure(figsize=(11, 6))

    for profession in PROFESSIONS.keys():
        salaries = df[df['profession'] == profession]['salary_avg']
        salaries = salaries[(salaries > 0) & (salaries <= 450_000)]
        bins = np.arange(0, 470_000, 20_000)
        plt.hist(salaries, bins=bins, alpha=0.4, label=profession)

    plt.xlabel('Зарплата')
    plt.ylabel('Кол-во вакансий')
    plt.title('Наложенное распределение зарплат')
    plt.legend()
    plt.grid(True)

    plt.savefig('output/salary/salary_overlay.png')
    plt.close()


def plot_median_salary_comparison(df):
    os.makedirs("output/salary/medians", exist_ok=True)

    median_by_profession = (
        df.groupby("profession")["salary_avg"]   # ✅ уже правильно
        .median()
        .sort_values()
    )

    plt.figure(figsize=(8, 5))
    median_by_profession.plot(kind="barh")
    plt.title("Сравнение медианных зарплат по профессиям")
    plt.xlabel("Зарплата")
    plt.tight_layout()

    plt.savefig("output/salary/medians/median_salary_by_profession.png")
    plt.close()

    median_by_profession.to_csv(
        "output/salary/medians/median_salary_by_profession.csv"
    )
