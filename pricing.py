from datetime import datetime
from config import TARIF_PER_HOUR


def calculate_cost(entry_time_str, exit_time_str):
    fmt = "%Y-%m-%d %H:%M:%S"
    entry_time = datetime.strptime(entry_time_str, fmt)
    exit_time = datetime.strptime(exit_time_str, fmt)
    total_seconds = (exit_time - entry_time).total_seconds()
    total_hours = total_seconds / 3600

    hours_to_pay = int(total_hours) + (1 if total_hours % 1 > 0 else 0)
    return hours_to_pay * TARIF_PER_HOUR, hours_to_pay