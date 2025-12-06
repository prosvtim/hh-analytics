# src/duplicates.py

def analyze_duplicates(df):
    total_rows = len(df)
    unique_vacancies = df['vacancy_id'].nunique()
    duplicates = total_rows - unique_vacancies

    print('\n🔁 ПРОВЕРКА ДУБЛИКАТОВ')
    print(f'Всего строк: {total_rows}')
    print(f'Уникальных вакансий: {unique_vacancies}')
    print(f'Дубликатов: {duplicates}')

    if duplicates > 0:
        dup_df = df[df.duplicated(subset='vacancy_id', keep=False)]
        dup_df.to_csv('output/duplicate_vacancies.csv', index=False)
