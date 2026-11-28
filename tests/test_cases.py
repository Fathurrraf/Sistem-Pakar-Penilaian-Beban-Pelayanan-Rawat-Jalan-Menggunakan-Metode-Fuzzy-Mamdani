
"""
PENGUJIAN SISTEM PAKAR
Penilaian Tingkat Beban Pelayanan Rawat Jalan
Metode Fuzzy Mamdani
"""

import unittest
from unittest.mock import patch

from engine.inference_engine import calculate_burden


class TestFuzzyMamdani(unittest.TestCase):

    # ==========================================
    # 1. PENGUJIAN HASIL PENILAIAN
    # ==========================================

    def test_skenario_1(self):
        hasil = calculate_burden(30, 160)
        self.assertEqual(hasil["kategori"], "Ringan")
        self.assertAlmostEqual(hasil["nilai_akhir"], 25.00, places=2)

    def test_skenario_2(self):
        hasil = calculate_burden(70, 80)
        self.assertEqual(hasil["kategori"], "Sedang")
        self.assertAlmostEqual(hasil["nilai_akhir"], 43.89, places=2)

    def test_skenario_3(self):
        hasil = calculate_burden(100, 100)
        self.assertEqual(hasil["kategori"], "Sedang")
        self.assertAlmostEqual(hasil["nilai_akhir"], 50.00, places=2)

    def test_skenario_4(self):
        hasil = calculate_burden(120, 100)
        self.assertEqual(hasil["kategori"], "Sedang")
        self.assertAlmostEqual(hasil["nilai_akhir"], 57.37, places=2)

    def test_skenario_5(self):
        hasil = calculate_burden(140, 100)
        self.assertEqual(hasil["kategori"], "Tinggi")
        self.assertAlmostEqual(hasil["nilai_akhir"], 75.00, places=2)

    def test_skenario_6(self):
        hasil = calculate_burden(160, 100)
        self.assertEqual(hasil["kategori"], "Tinggi")
        self.assertAlmostEqual(hasil["nilai_akhir"], 75.00, places=2)

    def test_skenario_7(self):
        hasil = calculate_burden(180, 100)
        self.assertEqual(hasil["kategori"], "Tinggi")
        self.assertAlmostEqual(hasil["nilai_akhir"], 75.00, places=2)

    def test_skenario_8(self):
        hasil = calculate_burden(190, 50)
        self.assertEqual(hasil["kategori"], "Tinggi")
        self.assertAlmostEqual(hasil["nilai_akhir"], 75.00, places=2)

    # ==========================================
    # 2. PENGUJIAN VALIDASI INPUT
    # ==========================================

    def test_kapasitas_nol(self):
        with self.assertRaises(ValueError):
            calculate_burden(100, 0)

    def test_jumlah_pasien_melebihi_batas(self):
        with self.assertRaises(ValueError):
            calculate_burden(250, 100)

    def test_kapasitas_melebihi_batas(self):
        with self.assertRaises(ValueError):
            calculate_burden(100, 250)

    # ==========================================
    # 3. PENGUJIAN TANPA ATURAN AKTIF
    # ==========================================

    def test_tidak_ada_aturan_aktif(self):
        with patch(
            "engine.inference_engine.evaluate_rules",
            return_value=[]
        ):
            with self.assertRaisesRegex(
                ValueError,
                "Tidak ditemukan aturan fuzzy"
            ):
                calculate_burden(100, 100)


if __name__ == "__main__":
    unittest.main(verbosity=2)
