# src/skill_analysis.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
from src.config import EXPERIENCE_MAP


def build_skill_frequency_by_experience(df):
    df = df.copy()
    df['exp_group'] = df['experience'].map(EXPERIENCE_MAP)

    for exp in ['Без опыта', '1–3 года', '3–6 лет']:
        df_exp = df[df['exp_group'] == exp]
        skill_counter = Counter()

        for skills in df_exp['key_skills']:
            if isinstance(skills, list):
                skill_counter.update(skills)

        df_skills = pd.DataFrame(
            skill_counter.most_common(30),
            columns=['skill', 'count']
        )

        csv_path = f'output/skills/skill_frequency_{exp}.csv'
        png_path = f'output/skills/skill_frequency_{exp}.png'

        df_skills.to_csv(csv_path, index=False)

        if not df_skills.empty:
            plt.figure(figsize=(10, 6))
            plt.barh(df_skills['skill'][:20], df_skills['count'][:20])
            plt.gca().invert_yaxis()
            plt.title(f'Частота навыков — {exp}')
            plt.tight_layout()
            plt.savefig(png_path)
            plt.close()


def build_profitable_skills_filtered(df, csv_path, png_path):
    skill_salary_map = {}

    for _, row in df.iterrows():
        salary = row['salary_avg']
        skills = row['key_skills']

        if pd.isna(salary) or not skills:
            continue

        for skill in skills:
            skill_salary_map.setdefault(skill, []).append(salary)

    rows = []

    for skill, salaries in skill_salary_map.items():
        salaries = [s for s in salaries if 0 < s <= 450_000]

        if len(salaries) < 5:
            continue

        rows.append({
            'skill': skill,
            'count': len(salaries),
            'median_salary': int(np.median(salaries)),
            'profit_index': int(np.median(salaries)) * len(salaries)
        })

    if not rows:
        return

    df_profit = pd.DataFrame(rows).sort_values(
        by='profit_index',
        ascending=False
    )

    df_profit.to_csv(csv_path, index=False)

    top = df_profit.head(20)

    plt.figure(figsize=(10, 7))
    plt.barh(top['skill'], top['profit_index'])
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(png_path)
    plt.close()
