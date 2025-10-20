def get_progress_summary(val):
    """Mengembalikan pesan dan warna berdasarkan nilai change_total_energy_percent."""
    if val <= -20:
        return ("Luar Biasa! Peningkatan Pesat.", "#198754")  # hijau tua
    elif val <= -10:
        return ("Keren! Efisiensi Meningkat.", "#28a745")  # hijau
    elif val <= -3:
        return ("Hebat! Kemajuan Baik.", "#9acd32")  # hijau-kuning
    elif val <= 3:
        return ("Konsumsi Stabil.", "#ffc107")  # kuning-amber
    elif val <= 10:
        return ("Konsumsi Kurang Optimal.", "#fd7e14")  # oranye
    elif val <= 20:
        return ("Perlu Perhatian! Efisiensi Menurun.", "#dc3545")  # merah
    else:
        return ("Efisiensi Turun! Konsumsi Tinggi!", "#b71c1c")  # merah tua
