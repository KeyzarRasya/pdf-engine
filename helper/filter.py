import re
import math

def format_rupiah(value):
    try:
        value = int(value)
    except (ValueError, TypeError):
        return value
    return f"{value:,.0f}".replace(",", ".")

def format_kwh(value):
    try:
        value = int(float(value))  # ubah jadi int (otomatis buang koma)
    except (ValueError, TypeError):
        return value
    formatted = f"{value:,.0f}"
    formatted = formatted.replace(",", ".")  # ubah pemisah ribuan
    return formatted


def format_hour(hour):
    try:
        hour = int(hour)
    except (ValueError, TypeError):
        return hour

    if hour == 0:
        return "12 AM"
    elif 1 <= hour < 12:
        return f"{hour} AM"
    elif hour == 12:
        return "12 PM"
    elif 13 <= hour < 24:
        return f"{hour - 12} PM"
    else:
        return str(hour)  # if invalid hour
    
def hour_to_period(hour: int) -> str:
    try:
        hour = int(hour)
    except (ValueError, TypeError):
        return str(hour)
    
    if 0 <= hour <= 5:
        return "Waktu Dini Hari"
    elif 6 <= hour <= 11:
        return "Waktu Pagi"
    elif 12 <= hour <= 17:
        return "Waktu Siang"
    elif 18 <= hour <= 21:
        return "Waktu Sore"
    elif 22 <= hour <= 23:
        return "Waktu Malam"
    else:
        return "Jam Tidak Valid"


def num_round(num):
    return round(num)

def ceil_value_with_unit(value: str) -> str:
    """
    Parse a string like '1,801.77 kWh', ceil the numeric value,
    and return it merged back as '1802 kWh'.
    """
    if not isinstance(value, str) or not value.strip():
        return value  # return as-is if empty or not string

    # Extract numeric and unit parts
    match = re.match(r'([\d,\.]+)\s*(.*)', value.strip())
    if not match:
        return value  # fallback if it doesn't match pattern

    numeric_part, unit_part = match.groups()
    # Clean numeric (remove commas, convert to float)
    try:
        num = float(numeric_part.replace(',', ''))
        num_ceil = math.ceil(num)
        return f"{num_ceil} {unit_part}".strip()
    except ValueError:
        return value  # fallback if numeric conversion fails