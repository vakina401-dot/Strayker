import pandas as pd
import matplotlib.pyplot as plt  # подключаем библиотеку

# Загрузка данных
df = pd.read_csv('source_data.txt', header=None).squeeze()

# Строим таблицу
sorted_df = pd.DataFrame({
    'Original': df,
    'Sorted Ascending': df.sort_values(),
    'Sorted Descending': df.sort_values(ascending=False)
})

# Рисуем график
fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(sorted_df.index, sorted_df['Sorted Ascending'], label='Возрастание')
ax.plot(sorted_df.index, sorted_df['Sorted Descending'], label='Убывание')

ax.set_title('Отсортированные значения')
ax.set_xlabel('Индекс')
ax.set_ylabel('Значение')
ax.legend()
plt.show()