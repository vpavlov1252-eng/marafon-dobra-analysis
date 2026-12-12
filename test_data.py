from src.config import DATA_RAW
from src.data_preprocessing import prepare

print("--- Запуск ---")
df = prepare(DATA_RAW)
print("Размер датасета:", df.shape)
print("\nСтатусы:")
print(df['status_group'].value_counts())
print("--- Готово ---")