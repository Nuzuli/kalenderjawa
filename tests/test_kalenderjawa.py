import unittest
from datetime import date

from kalenderjawa import daftar_weton, info, neptu, pasaran, weton, weton_berikutnya


class TestKalenderJawa(unittest.TestCase):
    def test_jangkar_proklamasi(self):
        self.assertEqual(weton("1945-08-17"), "Jumat Legi")
        self.assertEqual(neptu("1945-08-17"), 11)

    def test_tanggal_dikenal(self):
        self.assertEqual(weton(date(2000, 1, 1)), "Sabtu Legi")
        self.assertEqual(weton("2026-12-22"), "Selasa Pon")
        self.assertEqual(pasaran("2026-12-23"), "Wage")

    def test_info(self):
        data = info("1945-08-17")
        self.assertEqual(data["neptu_hari"], 6)
        self.assertEqual(data["neptu_pasaran"], 5)
        self.assertEqual(data["neptu"], 11)

    def test_siklus_35_hari(self):
        self.assertEqual(weton("1945-09-21"), "Jumat Legi")  # +35 hari

    def test_weton_berikutnya(self):
        hasil = weton_berikutnya("2026-12-22", "Selasa Pon")
        self.assertEqual(hasil, date(2027, 1, 26))  # tepat 35 hari
        self.assertEqual(weton(hasil), "Selasa Pon")

    def test_weton_salah(self):
        with self.assertRaises(ValueError):
            weton_berikutnya("2026-12-22", "Jumat Manis")

    def test_daftar(self):
        daftar = daftar_weton("2026-12-22", 5)
        self.assertEqual([d["pasaran"] for d in daftar],
                         ["Pon", "Wage", "Kliwon", "Legi", "Pahing"])


if __name__ == "__main__":
    unittest.main()
