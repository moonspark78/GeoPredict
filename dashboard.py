from pathlib import Path
import pandas as pd
from plotly.offline import get_plotlyjs

df = pd.read_csv("data/predictions.csv")
page = Path("vue.html").read_text(encoding="utf8")
# JS embarqué pr ouvrir le fichier hors ligne en soutenance
page = page.replace("__DATA__", df.to_json(orient="records"))
Path("dashboard.html").write_text(page.replace("__PLOT__", get_plotlyjs()), encoding="utf8")
