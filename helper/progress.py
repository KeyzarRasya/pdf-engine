def get_progress_summary(val):
    """Return message and color based on change_total_energy_percent value."""
    if val <= -20:
        return ("Exceptional progress!", "#198754")  # deep green
    elif val <= -10:
        return ("Great progress!", "#28a745")  # green
    elif val <= -3:
        return ("Good progress.", "#9acd32")  # yellow-green
    elif val <= 3:
        return ("Stable performance.", "#ffc107")  # amber
    elif val <= 10:
        return ("Needs attention.", "#fd7e14")  # orange
    elif val <= 20:
        return ("Performance slipping.", "#dc3545")  # red
    else:
        return ("Critical inefficiency!", "#b71c1c")  # dark red