import pandas as pd

df = pd.read_csv("data/jours.csv", parse_dates=["date"])
# On garde les 3 dernières sem. de côté même pr l'explo
train = df[df.date < "2024-03-04"].copy()
train["weekend"] = train.date.dt.weekday >= 5
train["semaine"] = train.date.dt.isocalendar().week
train.groupby(["pays", "semaine"]).volume.sum().to_csv("data/semaines.csv")
print(train.groupby(["pays", "weekend"]).volume.mean().unstack().round())
corr = train.groupby("pays")[["volume", "ton", "goldstein"]].corr()
print(corr.xs("volume", level=1).round(3))
corr.to_csv("data/correlations.csv", float_format="%.4f")
