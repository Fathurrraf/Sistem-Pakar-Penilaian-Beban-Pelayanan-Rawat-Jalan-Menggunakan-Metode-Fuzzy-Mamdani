
"""
INFERENCE ENGINE
Mesin inferensi Fuzzy Mamdani untuk penilaian
tingkat beban pelayanan rawat jalan.
"""

import numpy as np

from knowledge_base.fuzzy_rules import (
    RULES,
    FUZZY_OUTPUT,
    fuzzify_input,
    membership_value
)


# ==================================================
# 1. FUNGSI FUZZIFIKASI
# ==================================================

def fuzzification(jumlah_pasien, kapasitas_pelayanan):
    pasien_fuzzy = fuzzify_input(
        "jumlah_pasien", jumlah_pasien
    )

    kapasitas_fuzzy = fuzzify_input(
        "kapasitas_pelayanan", kapasitas_pelayanan
    )

    return {
        "jumlah_pasien": pasien_fuzzy,
        "kapasitas_pelayanan": kapasitas_fuzzy
    }


# ==================================================
# 2. EVALUASI ATURAN (OPERATOR MIN)
# ==================================================

def evaluate_rules(fuzzy_inputs):
    active_rules = []

    for rule in RULES:
        nilai_pasien = fuzzy_inputs["jumlah_pasien"][rule["pasien"]]
        nilai_kapasitas = fuzzy_inputs["kapasitas_pelayanan"][rule["kapasitas"]]

        # Operator AND menggunakan MIN
        alpha = min(nilai_pasien, nilai_kapasitas)

        if alpha > 0:
            active_rules.append({
                "id": rule["id"],
                "deskripsi": rule["deskripsi"],
                "hasil": rule["hasil"],
                "alpha": alpha
            })

    return active_rules


# ==================================================
# 3. IMPLIKASI DAN AGREGASI (MIN-MAX)
# ==================================================

def aggregate_output(active_rules):
    universe = np.linspace(0, 100, 1001)

    aggregated = np.zeros_like(universe)

    for rule in active_rules:
        output_category = rule["hasil"]
        alpha = rule["alpha"]

        membership = FUZZY_OUTPUT[output_category]

        output_curve = np.array([
            membership_value(x, membership)
            for x in universe
        ])

        # Implikasi menggunakan MIN
        clipped_curve = np.minimum(alpha, output_curve)

        # Agregasi menggunakan MAX
        aggregated = np.maximum(aggregated, clipped_curve)

    return universe, aggregated


# ==================================================
# 4. DEFUZZIFIKASI (CENTROID)
# ==================================================

def defuzzification(universe, aggregated):
    luas = np.sum(aggregated)

    if luas == 0:
        return 0.0

    nilai_centroid = np.sum(universe * aggregated) / luas

    return float(nilai_centroid)


# ==================================================
# 5. MENENTUKAN KATEGORI HASIL
# ==================================================

def determine_category(score):
    category_values = {}

    for category, membership in FUZZY_OUTPUT.items():
        category_values[category] = membership_value(
            score, membership
        )

    return max(
        category_values,
        key=category_values.get
    )


# ==================================================
# 6. FUNGSI UTAMA SISTEM
# ==================================================

def calculate_burden(jumlah_pasien, kapasitas_pelayanan):

    # Validasi input
    if not 0 <= jumlah_pasien <= 200:
        raise ValueError("Jumlah pasien harus antara 0 sampai 200.")

    if not 0 <= kapasitas_pelayanan <= 200:
        raise ValueError("Kapasitas pelayanan harus antara 0 sampai 200.")

    if kapasitas_pelayanan == 0:
        raise ValueError("Kapasitas pelayanan tidak boleh 0.")

    # Tahap 1: Fuzzifikasi
    fuzzy_inputs = fuzzification(
        jumlah_pasien,
        kapasitas_pelayanan
    )

    # Tahap 2: Evaluasi aturan

    active_rules = evaluate_rules(fuzzy_inputs)

    # Validasi jika tidak ada aturan yang aktif
    if not active_rules:
        raise ValueError(
        "Tidak ditemukan aturan fuzzy yang cocok "
        "untuk kombinasi input tersebut."
    )

    # Tahap 3: Implikasi dan agregasi
    universe, aggregated = aggregate_output(active_rules)

    # Validasi hasil agregasi
    if not np.any(aggregated > 0):
        raise ValueError(
        "Proses agregasi tidak menghasilkan nilai fuzzy."
    )

    # Tahap 4: Defuzzifikasi
    score = defuzzification(universe, aggregated)

    # Tahap 5: Kategori hasil
    category = determine_category(score)

    return {
        "jumlah_pasien": jumlah_pasien,
        "kapasitas_pelayanan": kapasitas_pelayanan,
        "fuzzifikasi": fuzzy_inputs,
        "aturan_aktif": active_rules,
        "nilai_akhir": score,
        "kategori": category,
        "universe": universe,
        "agregasi": aggregated
    }
