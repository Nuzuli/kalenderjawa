# kalenderjawa

Weton, pasaran, dan neptu dari tanggal Masehi — offline, tanpa dependensi.

```bash
pip install kalenderjawa
kalenderjawa              # weton hari ini
kalenderjawa 1945-08-17   # Jumat Legi, neptu 11
kalenderjawa --cari "Jumat Legi"
```

```python
from kalenderjawa import weton, neptu, info, weton_berikutnya

weton("1945-08-17")                 # 'Jumat Legi'
neptu("1945-08-17")                 # 11
info("2026-12-23")                  # dict hari/pasaran/weton/neptu
weton_berikutnya("2026-12-22", "Jumat Legi")
```

Perhitungan dijangkar pada 17 Agustus 1945 = Jumat Legi, siklus pasaran
5 hari: Legi, Pahing, Pon, Wage, Kliwon. Weton yang sama berulang tiap
35 hari.

MIT License.
