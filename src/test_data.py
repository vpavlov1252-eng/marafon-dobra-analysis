import sys
import os

# Добавляем текущую папку в пути поиска Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.config import DATA_RAW
from src.data_preprocessing import prepare

print("--- Запуск ---")
df = prepare(DATA_RAW)
print("Размер датасета:", df.shape)
print("\nСтатусы:")
print(df['status_group'].value_counts())
print("--- Готово ---")