"""CLI kalenderjawa: weton hari ini / tanggal tertentu / cari weton."""

import argparse
import sys
from datetime import date

from . import info, weton_berikutnya


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="kalenderjawa",
        description="Weton, pasaran, dan neptu dari tanggal Masehi (offline).",
    )
    parser.add_argument("tanggal", nargs="?", default=None,
                        help="tanggal YYYY-MM-DD (kosong = hari ini)")
    parser.add_argument("--cari", metavar="WETON", default=None,
                        help="cari tanggal berikutnya dengan weton ini, mis. 'Jumat Legi'")
    args = parser.parse_args(argv)

    tanggal = args.tanggal or date.today().isoformat()
    try:
        data = info(tanggal)
        if args.cari:
            hasil = weton_berikutnya(tanggal, args.cari)
            print(f"{args.cari.title()} berikutnya setelah {tanggal}: "
                  f"{hasil.isoformat()} ({(hasil - date.fromisoformat(tanggal)).days} hari lagi)")
            return 0
    except ValueError as exc:
        print(f"kalenderjawa: {exc}", file=sys.stderr)
        return 2

    print(f"{data['tanggal']} — {data['weton']}")
    print(f"Neptu: hari {data['neptu_hari']} + pasaran {data['neptu_pasaran']} "
          f"= {data['neptu']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
