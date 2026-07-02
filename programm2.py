import pandas as pd
import numpy as np

# Создаем серию
data = np.random.randint(-10000, 10001, size=1000)
series = pd.Series(data)

# Анализ
print("Минимальное значение:", series.min())
print("Максимальное значение:", series.max())




















import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Генерируем массив из 1000 целых чисел в диапазоне [-10000, 10000]
data = np.random.randint(-10000, 10000 + 1, size=1000)
series = pd.Series(data)