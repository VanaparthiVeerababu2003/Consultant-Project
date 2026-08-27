import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = BASE_DIR.parent

PORT = int(os.getenv("PORT", 5000))
HOST = os.getenv("HOST", "0.0.0.0")

_backend_dict_path = BASE_DIR / "data" / "unspscDictionary.json"
_frontend_dict_path = ROOT_DIR / "frontend" / "src" / "data" / "unspscDictionary.json"
UNSPSC_DICTIONARY_PATH = _backend_dict_path if _backend_dict_path.exists() else _frontend_dict_path

# Benchmark Yahoo Finance FX rates to INR
YAHOO_FINANCE_RATES = {
    "USD": {2023: 82.60, 2024: 83.50, 2025: 84.80, 2026: 86.10, "default": 83.80},
    "EUR": {2023: 89.50, 2024: 90.80, 2025: 91.40, 2026: 92.80, "default": 91.10},
    "GBP": {2023: 102.80, 2024: 106.50, 2025: 108.20, 2026: 110.00, "default": 106.50},
    "INR": {2023: 1.00, 2024: 1.00, 2025: 1.00, 2026: 1.00, "default": 1.00},
    "AED": {2023: 22.50, 2024: 22.75, 2025: 23.10, 2026: 23.45, "default": 22.80},
    "JPY": {2023: 0.59, 2024: 0.54, 2025: 0.56, 2026: 0.58, "default": 0.56},
    "SGD": {2023: 61.50, 2024: 62.40, 2025: 63.80, 2026: 64.90, "default": 62.70},
    "AUD": {2023: 54.80, 2024: 55.20, 2025: 56.10, 2026: 57.00, "default": 55.40},
    "CAD": {2023: 61.20, 2024: 61.50, 2025: 62.10, 2026: 63.00, "default": 61.60},
    "CHF": {2023: 92.10, 2024: 94.30, 2025: 96.00, 2026: 97.50, "default": 94.80}
}

def get_fx_rate_to_inr(currency_code: str = "USD", year: int = 2024) -> float:
    curr = str(currency_code).upper().strip()
    rates = YAHOO_FINANCE_RATES.get(curr)
    if not rates:
        return YAHOO_FINANCE_RATES["USD"]["default"]
    return rates.get(year, rates.get("default", 83.80))
