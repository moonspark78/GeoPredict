from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd

from collecte import RAW, DATES

PAYS = {"FR": "France", "GM": "Allemagne", "UK": "Royaume-Uni",
        "IT": "Italie", "SP": "Espagne"}
PARTS = Path("data/parts")


def nettoyer(date):
    # GDELT v1 utilise les codes FIPS, donc GM pr l'Allemagne
    source = RAW / f"{date:%Y%m%d}.export.CSV.zip"
    df = pd.read_csv(source, sep="\t", header=None, quoting=3,
                     usecols=[0, 30, 34, 51], encoding_errors="replace")
    df.columns = ["id", "goldstein", "ton", "pays"]
    n = len(df)
    df = df[df.pays.isin(PAYS)].copy()
    df["pays"] = df.pays.map(PAYS)
    for col in ["id", "goldstein", "ton"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["id"]).drop_duplicates("id")
    df["date"] = date.date()
    df.to_csv(PARTS / f"{date:%Y%m%d}.csv", index=False)
    return date.date(), n, len(df)


if __name__ == "__main__":
    PARTS.mkdir(exist_ok=True)
    with ProcessPoolExecutor(3) as pool:
        audit = pd.DataFrame(pool.map(nettoyer, DATES), columns=["date", "brut", "retenu"])
    audit.to_csv("data/audit.csv", index=False)
