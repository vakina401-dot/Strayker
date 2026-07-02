import pandas as pd

# ✔️ Загрузка данных
df = pd.read_csv('source_data.txt', header=None)
series = df.squeeze()

# ✔️ Таблица с сортировками
result_df = pd.DataFrame({
    'Исходные данные': series,
    'По возрастанию': series.sort_values(),
    'По убыванию': series.sort_values(ascending=False)
})

# ✔️ Выводы
print(result_df.head())  # Первые строки
print('\nТип данных:', type(series))