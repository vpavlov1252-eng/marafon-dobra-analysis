"""Константы, пути и настройки проекта."""
from pathlib import Path

# ---- Пути ----
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = PROJECT_ROOT / "data" / "raw" / "subscriptions.csv"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"
REPORTS = PROJECT_ROOT / "reports"

# ---- Бизнес-константы ----
HIGH_VALUE_THRESHOLD = 50_000  # порог «крупного донатора», ₽

# ---- Маппинг статусов (рус → группа) ----
STATUS_MAP = {
    "Активна":    "active",
    "Просрочена": "active_risk",
    "Отклонена":  "churned",
    "Отменена":   "churned",
    "В ожидании": "pending",
}

# ---- Визуализация ----
FIGSIZE = (12, 5)
PALETTE = "viridis"
HEATMAP_CMAP = "YlGnBu"