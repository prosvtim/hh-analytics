# src/fetcher.py

import requests
from time import sleep
from src.config import API_BASE, PER_PAGE, SLEEP


def fetch_vacancies_by_profession(profession_key, search_text, max_vacancies):
    vacancies = []
    page = 0

    while len(vacancies) < max_vacancies:
        params = {
            'text': search_text,
            'page': page,
            'per_page': PER_PAGE
        }

        response = requests.get(f'{API_BASE}/vacancies', params=params)
        data = response.json()
        items = data.get('items', [])

        if not items:
            break

        for item in items:
            if len(vacancies) >= max_vacancies:
                break

            vac_id = item.get('id')
            vac = requests.get(f'{API_BASE}/vacancies/{vac_id}').json()

            salary = vac.get('salary') or {}
            salary_from = salary.get('from')
            salary_to = salary.get('to')

            salary_avg = None
            if salary_from and salary_to:
                salary_avg = (salary_from + salary_to) / 2
            elif salary_from:
                salary_avg = salary_from
            elif salary_to:
                salary_avg = salary_to

            vacancies.append({
                'vacancy_id': vac_id,
                'profession': profession_key,
                'experience': (vac.get('experience') or {}).get('name'),
                'salary_avg': salary_avg,
                'description': vac.get('description') or '',
                'key_skills': [
                    s['name'].lower() for s in vac.get('key_skills', [])
                ]
            })

            sleep(SLEEP)

        page += 1

    print(f'✅ {profession_key}: собрано {len(vacancies)} вакансий')
    return vacancies
