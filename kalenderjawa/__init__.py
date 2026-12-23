"""kalenderjawa — weton, pasaran, dan neptu dari tanggal Masehi.

Offline, tanpa dependensi. Jangkar perhitungan: 17 Agustus 1945 = Jumat Legi
(hari proklamasi, wetonnya tercatat luas), siklus pasaran 5 hari berputar
Legi -> Pahing -> Pon -> Wage -> Kliwon.
"""

from datetime import date, timedelta

__version__ = "0.1.2"

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
NEPTU_HARI = {"Senin": 4, "Selasa": 3, "Rabu": 7, "Kamis": 8,
              "Jumat": 6, "Sabtu": 9, "Minggu": 5}
PASARAN = ["Legi", "Pahing", "Pon", "Wage", "Kliwon"]
NEPTU_PASARAN = {"Legi": 5, "Pahing": 9, "Pon": 7, "Wage": 4, "Kliwon": 8}

_JANGKAR = date(1945, 8, 17)  # Jumat Legi


def _ke_tanggal(nilai):
    if isinstance(nilai, date):
        return nilai
    return date.fromisoformat(str(nilai).strip())


def pasaran(tanggal):
    """Nama pasaran (Legi/Pahing/Pon/Wage/Kliwon) untuk tanggal Masehi."""
    selisih = (_ke_tanggal(tanggal) - _JANGKAR).days
    return PASARAN[selisih % 5]


def hari(tanggal):
    """Nama hari dalam Bahasa Indonesia."""
    return HARI[_ke_tanggal(tanggal).weekday()]


def weton(tanggal):
    """Weton lengkap, mis. 'Jumat Legi'."""
    return f"{hari(tanggal)} {pasaran(tanggal)}"


def neptu(tanggal):
    """Total neptu hari + pasaran, mis. Jumat Legi = 6 + 5 = 11."""
    return NEPTU_HARI[hari(tanggal)] + NEPTU_PASARAN[pasaran(tanggal)]


def info(tanggal):
    """Ringkasan satu tanggal sebagai dict."""
    t = _ke_tanggal(tanggal)
    return {
        "tanggal": t.isoformat(),
        "hari": hari(t),
        "pasaran": pasaran(t),
        "weton": weton(t),
        "neptu_hari": NEPTU_HARI[hari(t)],
        "neptu_pasaran": NEPTU_PASARAN[pasaran(t)],
        "neptu": neptu(t),
    }


def weton_berikutnya(tanggal, nama_weton):
    """Tanggal terdekat setelah `tanggal` yang wetonnya `nama_weton`.

    Weton yang sama berulang tiap 35 hari (7 hari x 5 pasaran).
    Contoh: weton_berikutnya('2026-12-22', 'Jumat Legi').
    """
    t = _ke_tanggal(tanggal)
    target = " ".join(str(nama_weton).strip().title().split())
    bagian = target.split()
    if len(bagian) != 2 or bagian[0] not in NEPTU_HARI or bagian[1] not in NEPTU_PASARAN:
        raise ValueError(
            "weton harus 'Hari Pasaran', mis. 'Jumat Legi'. "
            f"Hari: {', '.join(HARI)}. Pasaran: {', '.join(PASARAN)}."
        )
    for tambah in range(1, 36):
        calon = t + timedelta(days=tambah)
        if weton(calon) == target:
            return calon
    raise AssertionError("tidak tercapai: siklus weton 35 hari")


def daftar_weton(mulai, jumlah_hari):
    """Daftar info weton untuk `jumlah_hari` hari sejak `mulai`."""
    t = _ke_tanggal(mulai)
    if jumlah_hari < 1:
        raise ValueError("jumlah_hari minimal 1")
    return [info(t + timedelta(days=i)) for i in range(jumlah_hari)]
