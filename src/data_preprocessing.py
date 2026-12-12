"""Загрузка, очистка и обогащение данных."""
import pandas as pd
import numpy as np
from .config import STATUS_MAP, HIGH_VALUE_THRESHOLD

# Словарь для переименования колонок (с русского на английский)
RENAME_MAP = {
    'ID': 'subscription_id',
    'Дата/время создания': 'created_at',
    'Статус': 'status',
    'Сумма': 'amount',
    'Валюта': 'currency',
    'Периодичность': 'periodicity',
    'Описание': 'description',
    'ID плательщика': 'payer_id',
    'Кол-во платежей': 'payments_count',
    'Дата/время последнего платежа': 'last_payment_date',
    'Дата/время следующего платежа': 'next_payment_date'
}

DATE_COLS = ['created_at', 'last_payment_date', 'next_payment_date']

def _clean_amount(s: pd.Series) -> pd.Series:
    """Очищает строки от знака рубля, пробелов и меняет запятую на точку."""
    return (
        s.astype(str)
        .str.replace('₽', '', regex=False)
        .str.replace(' ', '', regex=False)
        .str.replace('\u00a0', '', regex=False)
        .str.replace(',', '.', regex=False)
        .astype(float)
    )

def load_raw(filepath) -> pd.DataFrame:
    """Загружает исходный CSV и приводит базовые типы."""
    df = pd.read_csv(filepath, sep=';', encoding='utf-8-sig')
    df = df.rename(columns=RENAME_MAP)

    for col in DATE_COLS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], dayfirst=True, errors='coerce')

    df['amount'] = _clean_amount(df['amount'])
    return df

def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Удаляет дубликаты, тестовые записи и пропуски в критичных полях."""
    df = df.dropna(subset=['created_at', 'amount']).copy()
    df = df.drop_duplicates(subset='subscription_id')

    # Удаляем тестового плательщика (>200 подписок)
    payer_counts = df['payer_id'].value_counts()
    if (payer_counts > 200).any():
        test_payers = payer_counts[payer_counts > 200].index
        df = df[~df['payer_id'].isin(test_payers)]

    # Удаляем тестовые платежи 1.99 ₽
    df = df[df['amount'] != 1.99]

    return df.reset_index(drop=True)

def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Добавляет группы статусов, временные признаки и выручку."""
    df = df.copy()

    # Группа статусов (исправленная ошибка из старого проекта!)
    df['status_group'] = df['status'].map(STATUS_MAP).fillna('unknown')

    # Временные признаки
    df['year'] = df['created_at'].dt.year
    df['month'] = df['created_at'].dt.month
    df['year_month'] = df['created_at'].dt.to_period('M')

    # Выручка по подписке и флаг крупного донатора
    df['total_revenue'] = df['amount'] * df['payments_count']
    df['is_high_value'] = df['amount'] > HIGH_VALUE_THRESHOLD

    return df

def prepare(filepath) -> pd.DataFrame:
    """Полный пайплайн: загрузка -> очистка -> признаки."""
    df = load_raw(filepath)
    df = clean(df)
    df = add_features(df)
    return df