# Note de synthèse | Anticiper la charge de veille

**Décision proposée.** Pour dimensionner une équipe qui relit les événements GDELT, tester le modèle en parallèle du suivi actuel. Sur les trois semaines étudiées, son erreur moyenne est de 174 événements par pays et par jour, contre 209 en reprenant le chiffre de la semaine précédente. Cela représente environ 35 événements d’écart en moins par estimation. La charge réelle dépendra aussi du temps de lecture et des doublons.

## Ce que montre l’historique

Sur les neuf semaines d’apprentissage, les cinq pays présentent un creux le week-end. En France, la moyenne passe de 1 784 en semaine à 996 le week-end, soit une baisse de 44 %. Le total français passe de 7 000 en première semaine à 13 981 en neuvième, avec un recul de 13 213 à 10 114 entre les semaines 4 et 6. Extrapoler une hausse régulière serait donc fragile.

Le volume et le ton moyen des textes évoluent peu ensemble en France (corrélation de Pearson de 0,13). La corrélation entre volume et score de Goldstein varie de −0,20 en Espagne à +0,49 en Allemagne. Ce score décrit le caractère coopératif ou conflictuel du type d’action codé. Ces relations contemporaines ne démontrent ni causalité ni capacité à prévoir le lendemain.

## Résultats du 4 au 24 mars 2024

Erreur absolue moyenne en événements par jour, arrondie au dixième. La valeur la plus faible est préférable.

| Pays | Même jour à J−7 | Forêt aléatoire |
|---|---:|---:|
| Allemagne | 279,3 | 228,3 |
| Espagne | 85,1 | 79,7 |
| France | 233,4 | 181,7 |
| Italie | 109,1 | 125,0 |
| Royaume-Uni | 336,4 | 253,5 |
| **Ensemble** | **208,7** | **173,6** |

Le gain global atteint 16,8 %. Le Royaume-Uni contribue fortement à cette baisse en raison de ses volumes. En Italie, le choix dépend du coût des erreurs. La référence minimise l’écart absolu moyen, tandis que le modèle réduit légèrement la RMSE (144,15 contre 147,30), qui pénalise davantage les grands écarts.

## Précautions et suite

Une même actualité peut produire plusieurs identifiants. Le choix des médias, les erreurs de localisation et les retards de publication influencent le volume. Une hausse ne suffit donc pas à conclure à une montée des tensions.

Trois semaines de test couvrent seulement trois occurrences de chaque jour de la semaine. Avant déploiement, répéter le test sur un an avec plusieurs dates de coupure, mesurer séparément les sous-estimations lors des pics et contrôler l’heure de disponibilité des archives. Conserver la référence en Italie pendant cette validation si l’objectif reste l’erreur absolue moyenne.
