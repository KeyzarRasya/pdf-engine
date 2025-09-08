def format_rupiah(value):
    try:
        value = int(value)
    except (ValueError, TypeError):
        return value
    return f"{value:,.0f}".replace(",", ".")

def format_kwh(value):
    try:
        value = float(value)
    except (ValueError, TypeError):
        return value
    formatted = f"{value:,.1f}"
    formatted = formatted.replace(",", "X")  
    formatted = formatted.replace(".", ",")  
    formatted = formatted.replace("X", ".")  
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
        return "Early Morning Hours"
    elif 6 <= hour <= 11:
        return "Morning Hours"
    elif 12 <= hour <= 17:
        return "Afternoon Hours"
    elif 18 <= hour <= 21:
        return "Evening Hours"
    elif 22 <= hour <= 23:
        return "Late Night Hours"
    else:
        return "Invalid Hour"

def num_round(num):
    return round(num)