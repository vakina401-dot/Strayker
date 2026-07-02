import pandas as pd
import matplotlib.pyplot as plt

series = pd.Series([100, 150, 200, 250]) # Данные
rounded_series = series.apply(lambda x: round(x / 100) * 100)

plt.hist(
    rounded_series,
    bins=range(0, 301, 100),
    edgecolor="black"
)

plt.title("Гистограмма округленных значений")
plt.xlabel("Округленные значения (сотнями)")
plt.ylabel("Частота")
plt.show()
