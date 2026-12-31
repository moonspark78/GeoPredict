import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

TEST = "2024-03-04"
X = ["hier", "semaine", "moy7", "ton_hier", "score_hier", "jour"]


def variables(df):
    df = df.sort_values(["pays", "date"]).copy()
    g = df.groupby("pays")
    # Décalage avant la moy. sinon la cible fuit dans les features
    df["hier"] = g.volume.shift()
    df["semaine"] = g.volume.shift(7)
    df["moy7"] = g.volume.transform(lambda s: s.shift().rolling(7).mean())
    df["ton_hier"] = g.ton.shift()
    df["score_hier"] = g.goldstein.shift()
    df["jour"] = df.date.dt.weekday
    return df.dropna(subset=X)


def prevoir(df):
    table = variables(df)
    train = table[table.date < TEST]
    test = table[table.date >= TEST].copy()
    rf = RandomForestRegressor(n_estimators=300, min_samples_leaf=4, random_state=42)
    rf.fit(train[X], train.volume)
    test["prevision"] = rf.predict(test[X])
    return test[["date", "pays", "volume", "semaine", "prevision"]]


if __name__ == "__main__":
    pred = prevoir(pd.read_csv("data/jours.csv", parse_dates=["date"]))
    pred.to_csv("data/predictions.csv", index=False, float_format="%.4f")
    scores = []
    for pays, d in [*pred.groupby("pays"), ("Ensemble", pred)]:
        for m in ["semaine", "prevision"]:
            scores.append([pays, m, mean_absolute_error(d.volume, d[m]),
                           root_mean_squared_error(d.volume, d[m])])
    bilan = pd.DataFrame(scores, columns=["pays", "methode", "MAE", "RMSE"])
    print(bilan.round(2))
    bilan.to_csv("data/scores.csv", index=False, float_format="%.2f")
