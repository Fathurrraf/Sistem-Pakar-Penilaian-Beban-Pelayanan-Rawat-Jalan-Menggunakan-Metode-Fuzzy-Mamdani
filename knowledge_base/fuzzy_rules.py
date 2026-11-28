
"""
KNOWLEDGE BASE
Sistem Pakar Penilaian Tingkat Beban Pelayanan Rawat Jalan
Metode Fuzzy Mamdani

File ini menyimpan variabel fuzzy, fungsi keanggotaan,
dan aturan IF-THEN yang digunakan oleh sistem.
"""

# ==================================================
# 1. FUNGSI KEANGGOTAAN
# ==================================================

def trapezoid(x, a, b, c, d):
    """Menghitung derajat keanggotaan trapesium."""
    if x <= a or x >= d:
        if x == a and a == b:
            return 1.0
        if x == d and c == d:
            return 1.0
        return 0.0

    if b <= x <= c:
        return 1.0

    if a < x < b:
        return (x - a) / (b - a)

    if c < x < d:
        return (d - x) / (d - c)

    return 0.0


def triangle(x, a, b, c):
    """Menghitung derajat keanggotaan segitiga."""
    if x <= a or x >= c:
        if x == b:
            return 1.0
        return 0.0

    if x == b:
        return 1.0

    if x < b:
        return (x - a) / (b - a)

    return (c - x) / (c - b)


# ==================================================
# 2. VARIABEL FUZZY INPUT
# ==================================================

FUZZY_INPUTS = {
    "jumlah_pasien": {
        "Rendah": ("trapezoid", 0, 0, 40, 90),
        "Sedang": ("triangle", 60, 100, 140),
        "Tinggi": ("trapezoid", 110, 160, 200, 200)
    },

    "kapasitas_pelayanan": {
        "Rendah": ("trapezoid", 0, 0, 40, 90),
        "Sedang": ("triangle", 60, 100, 140),
        "Tinggi": ("trapezoid", 110, 160, 200, 200)
    }
}


# ==================================================
# 3. VARIABEL FUZZY OUTPUT
# ==================================================

FUZZY_OUTPUT = {
    "Ringan": ("triangle", 0, 25, 50),
    "Sedang": ("triangle", 25, 50, 75),
    "Tinggi": ("triangle", 50, 75, 100)
}


# ==================================================
# 4. ATURAN FUZZY IF-THEN
# ==================================================

RULES = [
    {
        "id": "R1",
        "pasien": "Rendah",
        "kapasitas": "Rendah",
        "hasil": "Sedang",
        "deskripsi": "IF jumlah pasien Rendah AND kapasitas pelayanan Rendah THEN beban Sedang"
    },
    {
        "id": "R2",
        "pasien": "Rendah",
        "kapasitas": "Sedang",
        "hasil": "Ringan",
        "deskripsi": "IF jumlah pasien Rendah AND kapasitas pelayanan Sedang THEN beban Ringan"
    },
    {
        "id": "R3",
        "pasien": "Rendah",
        "kapasitas": "Tinggi",
        "hasil": "Ringan",
        "deskripsi": "IF jumlah pasien Rendah AND kapasitas pelayanan Tinggi THEN beban Ringan"
    },
    {
        "id": "R4",
        "pasien": "Sedang",
        "kapasitas": "Rendah",
        "hasil": "Tinggi",
        "deskripsi": "IF jumlah pasien Sedang AND kapasitas pelayanan Rendah THEN beban Tinggi"
    },
    {
        "id": "R5",
        "pasien": "Sedang",
        "kapasitas": "Sedang",
        "hasil": "Sedang",
        "deskripsi": "IF jumlah pasien Sedang AND kapasitas pelayanan Sedang THEN beban Sedang"
    },
    {
        "id": "R6",
        "pasien": "Sedang",
        "kapasitas": "Tinggi",
        "hasil": "Ringan",
        "deskripsi": "IF jumlah pasien Sedang AND kapasitas pelayanan Tinggi THEN beban Ringan"
    },
    {
        "id": "R7",
        "pasien": "Tinggi",
        "kapasitas": "Rendah",
        "hasil": "Tinggi",
        "deskripsi": "IF jumlah pasien Tinggi AND kapasitas pelayanan Rendah THEN beban Tinggi"
    },
    {
        "id": "R8",
        "pasien": "Tinggi",
        "kapasitas": "Sedang",
        "hasil": "Tinggi",
        "deskripsi": "IF jumlah pasien Tinggi AND kapasitas pelayanan Sedang THEN beban Tinggi"
    },
    {
        "id": "R9",
        "pasien": "Tinggi",
        "kapasitas": "Tinggi",
        "hasil": "Sedang",
        "deskripsi": "IF jumlah pasien Tinggi AND kapasitas pelayanan Tinggi THEN beban Sedang"
    }
]


# ==================================================
# 5. FUNGSI MENGHITUNG DERAJAT KEANGGOTAAN
# ==================================================

def membership_value(x, membership):
    """Memilih fungsi keanggotaan sesuai jenis kurva."""

    function_type = membership[0]
    parameters = membership[1:]

    if function_type == "trapezoid":
        return trapezoid(x, *parameters)

    elif function_type == "triangle":
        return triangle(x, *parameters)

    return 0.0


def fuzzify_input(variable_name, value):
    """Menghitung semua derajat keanggotaan suatu input."""

    results = {}

    for category, membership in FUZZY_INPUTS[variable_name].items():
        results[category] = membership_value(value, membership)

    return results
