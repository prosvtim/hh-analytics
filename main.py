# main.py

import pandas as pd
from src.config import PROFESSIONS, MAX_VACANCIES
from src.fetcher import fetch_vacancies_by_profession
from src.salary_charts import plot_salary_distribution, plot_salary_overlay
from src.salary_charts import plot_median_salary_comparison
from src.skill_analysis import (
    build_skill_frequency_by_experience,
    build_profitable_skills_filtered
)
from src.duplicates import analyze_duplicates


def main():
    all_vacancies = []

    for key, text in PROFESSIONS.items():
        vacs = fetch_vacancies_by_profession(
            profession_key=key,
            search_text=text,
            max_vacancies=MAX_VACANCIES
        )
        all_vacancies.extend(vacs)

    df_all = pd.DataFrame(all_vacancies)
    df_all.to_csv('data/raw/hh_vacancies_all.csv', index=False)

    analyze_duplicates(df_all)

    plot_salary_overlay(df_all)
    plot_median_salary_comparison(df_all) 
    build_skill_frequency_by_experience(df_all)

    build_profitable_skills_filtered(
        df_all,
        'output/profitable_skills/profitable_all.csv',
        'output/profitable_skills/profitable_all.png'
    )


if __name__ == '__main__':
    main()
