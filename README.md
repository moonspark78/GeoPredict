# GeoPredict

**Peut-on prévoir à un jour le volume d’événements enregistrés par GDELT dans cinq pays européens ?**

Une équipe de veille doit répartir ses capacités de lecture avant de connaître le volume du lendemain. GeoPredict évalue si les observations récentes permettent de mieux anticiper cette charge qu’une simple répétition du même jour de la semaine précédente.

[Note de synthèse](SYNTHESE.md) · [Scores détaillés](data/scores.csv) · [Prévisions individuelles](data/predictions.csv)

Pour explorer les résultats sans installer Python, télécharger [dashboard.html](dashboard.html) avec le bouton de téléchargement du fichier sur GitHub puis l’ouvrir dans un navigateur. Plotly est intégré. Choisir un pays et survoler une date pour comparer les estimations aux observations.

## Résultat principal

Sur 105 prévisions historiques, la forêt aléatoire ramène la MAE de **208,68 à 173,62 événements** (−16,8 %). La RMSE passe de 283,57 à 233,43. Le gain en MAE concerne quatre pays sur cinq. En Italie, la référence reste plus précise en moyenne absolue.

## Du fichier brut à la série temporelle

Source primaire [GDELT Events 1.0, archives quotidiennes](https://data.gdeltproject.org/events/index.html) et [dictionnaire des variables](https://data.gdeltproject.org/documentation/GDELT-Event_Codebook-V1.1.pdf).

1. **Collecte** — 84 archives du 1er janvier au 24 mars 2024 inclus. Le jour correspond au fichier de diffusion, ce qui inclut des faits antérieurs rapportés tardivement.
2. **Nettoyage pandas** — Lecture sélective de 10 938 761 lignes tabulées. Le champ ActionGeo_CountryCode localise l’action. Les codes FIPS FR, GM, SP, IT et UK couvrent la France, l’Allemagne, l’Espagne, l’Italie et le Royaume-Uni. Après filtrage et dédoublonnage par GlobalEventID dans chaque archive, 939 570 lignes restent. [Audit quotidien](data/audit.csv).
3. **Agrégation PySpark** — Comptage des identifiants distincts et moyennes de AvgTone et GoldsteinScale par pays et jour. Spark s’exécute localement sur deux cœurs. Seules les 420 lignes agrégées reviennent dans pandas. Cette architecture permet de travailler par partitions, sans prétendre démontrer un gain de vitesse sur ce volume.
4. **Exploration** — Les [totaux hebdomadaires](data/semaines.csv) et [corrélations de Pearson](data/correlations.csv) portent exclusivement sur les neuf premières semaines. Le creux du week-end motive le choix d’une référence saisonnière.

## Protocole expérimental

La cible est le nombre d’identifiants distincts pour un pays au jour J. Le modèle commun aux cinq pays utilise les volumes à J−1 et J−7, leur contexte via la moyenne de J−7 à J−1, le ton et le score de Goldstein moyens de la veille ainsi que le jour de semaine de J. Le pays sert au calcul des décalages et à l’évaluation. Son identité n’entre pas directement dans le modèle.

Après sept jours d’initialisation, 280 observations du 8 janvier au 3 mars alimentent une forêt de 300 arbres (minimum de quatre observations par feuille, graine 42). Les arbres permettent de représenter des interactions entre calendrier et niveau d’activité. Ils extrapolent difficilement au-delà des volumes rencontrés.

Du 4 au 24 mars, les paramètres restent fixes. Chaque prévision utilise les données observées jusqu’à la veille, y compris les jours de test déjà écoulés. Le protocole suppose que le fichier précédent est disponible. Il s’agit donc de 21 prévisions successives à un jour par pays. Aucune prévision en temps réel n’est fournie.

La MAE est la moyenne des écarts absolus. La RMSE est la racine de la moyenne des écarts au carré. Chaque couple pays-jour a le même poids, mais une erreur de 500 événements pèse davantage qu’une erreur de 50. Lire les résultats par pays avant toute décision.

## Reproduire les calculs

Depuis la racine du dépôt, sous macOS ou Linux avec Python 3.11, créer un environnement virtuel. Les données agrégées sont versionnées pour permettre une exécution hors réseau après installation.

~~~bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python exploration.py
python modele.py
python dashboard.py
python -m unittest -v
~~~

Pour reconstruire aussi les données, installer curl et Java 17, puis exécuter les commandes suivantes avant de relancer les étapes à partir de exploration.py. Si Java est déjà installé, définir JAVA_HOME vers le JDK existant et ignorer les deux premières lignes.

~~~bash
python -m pip install jdk4py==17.0.9.2
export JAVA_HOME=$(python -c 'import jdk4py; print(jdk4py.JAVA_HOME)')
export SPARK_LOCAL_IP=127.0.0.1
python collecte.py
python nettoyage.py
python agregation.py
~~~

Les archives et partitions locales sont ignorées par Git. Une collecte interrompue reprend les fichiers manquants. Les tests contrôlent la continuité des dates, la référence J−7 et l’invariance des variables lorsque les observations présentes et futures sont modifiées.
