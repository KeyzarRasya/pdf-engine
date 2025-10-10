def get_progress_summary(val):
    """Mengembalikan pesan dan warna berdasarkan nilai change_total_energy_percent."""
    if val <= -20:
        return ("Kemajuan luar biasa!", "#198754")  # hijau tua
    elif val <= -10:
        return ("Kemajuan besar!", "#28a745")  # hijau
    elif val <= -3:
        return ("Kemajuan baik.", "#9acd32")  # hijau-kuning
    elif val <= 3:
        return ("Kinerja stabil.", "#ffc107")  # kuning-amber
    elif val <= 10:
        return ("Perlu perhatian.", "#fd7e14")  # oranye
    elif val <= 20:
        return ("Kinerja menurun.", "#dc3545")  # merah
    else:
        return ("Inefisiensi kritis!", "#b71c1c")  # merah tua
