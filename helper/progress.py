def get_progress_summary(val):
    """Mengembalikan pesan dan warna berdasarkan nilai change_total_energy_percent."""
    if val <= -20:
        return ("Peningkatan Luar Biasa!.", "#198754")  # hijau tua
    elif val <= -10:
        return ("Efisiensi Meningkat.", "#28a745")  # hijau
    elif val <= -3:
        return ("Hebat! Kemajuan Baik.", "#9acd32")  # hijau-kuning
    elif val <= 3:
        return ("Konsumsi Stabil.", "#ffc107")  # kuning-amber
    elif val <= 10:
        return ("Konsumsi Kurang Optimal.", "#fd7e14")  # oranye
    elif val <= 20:
        return ("Efisiensi Menurun.", "#dc3545")  # merah
    else:
        return ("Konsumsi Tinggi!", "#b71c1c")  # merah tua
