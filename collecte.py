from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run
from zipfile import ZipFile

import pandas as pd

DATES = pd.date_range("2024-01-01", periods=84)
RAW = Path("data/raw")


def charger(date):
    fichier = RAW / f"{date:%Y%m%d}.export.CSV.zip"
    if fichier.exists():
        return
    # Fichier tmp pour éviter de garder un zip incomplet
    tmp = fichier.with_suffix(".tmp")
    run(["curl", "-fsSL", "--retry", "4", "--max-time", "120",
         f"https://data.gdeltproject.org/events/{fichier.name}", "-o", tmp], check=True)
    with ZipFile(tmp) as archive:
        if archive.testzip() is not None:
            raise ValueError(fichier)
    tmp.replace(fichier)


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(charger, DATES))
