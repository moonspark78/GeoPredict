from pyspark.sql import SparkSession, functions as F
from collecte import DATES
from nettoyage import PARTS, PAYS

spark = (SparkSession.builder.master("local[2]").appName("GeoPredict")
         .config("spark.ui.enabled", "false").getOrCreate())
try:
    chemins = [str(PARTS / f"{d:%Y%m%d}.csv") for d in DATES]
    schema = "id LONG, goldstein DOUBLE, ton DOUBLE, pays STRING, date DATE"
    lignes = spark.read.csv(chemins, header=True, schema=schema, mode="FAILFAST")
    # On repasse sur pandas seulement après le groupBy
    stats = lignes.groupBy("pays", "date").agg(
        F.countDistinct("id").alias("volume"),
        F.avg("ton").alias("ton"),
        F.avg("goldstein").alias("goldstein")).orderBy("pays", "date")
    df = stats.toPandas()
    if len(df) != len(DATES) * len(PAYS) or df.isna().any().any():
        raise ValueError("Série incomplète, vérifier les archives")
    df.to_csv("data/jours.csv", index=False, float_format="%.6f")
finally:
    spark.stop()
