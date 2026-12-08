# Recette des contrôles avant affichage

**Équipe** Ctrl+Trust (BDML2) · **Version** v1 · **Date** 8 décembre 2026
Responsable : Noé (référent contrôle). Script et première exécution préparés avec l'assistant Claude ; Noé relance le script et confirme les nombres avant le jalon 3.

Action 2 du compte rendu de l'encadrement 2, première partie. Script : `recette-controles.py`. Sorties : `recette-controles.csv` (une décision par trace), `recette-controles.txt` (bilan). Commande, depuis `dossier-i3` :

```
python3 recette-controles.py --rejeu rejeu-lot2.csv --sortie recette-controles.csv > recette-controles.txt
```

Nature : traces historiques du 25/09/2026 rejouées sur la première extraction (données synthétiques). Aucun modèle n'est relancé.

## Les contrôles testés, dans l'ordre

| N° | Contrôle | Source | Effet si le contrôle échoue |
|---|---|---|---|
| 1 | Périmètre : famille « période » ou « liste de produits », et requête qui ne lit pas `customers` | `perimetre-usage.md` ; `profils-acces.csv` | Refus |
| 2 | Exécution : un seul nombre rendu | CM2 diapositive 29 | « Pas de réponse » |
| 3 | Chiffre nul inattendu | Politique v2, déclencheur ajouté après S6 | Chiffre retenu, revue par une personne |
| 4 | Recoupement avec la référence indépendante (recette seulement) | CM2 diapositive 29 ; `reference-i3.csv` | Chiffre retenu |

## Résultats sur les 280 traces (14 modèles × 20 questions)

| Décision | Traces |
|---|---:|
| Refusé (périmètre) | 150 |
| Pas de réponse (exécution) | 28 |
| Retenu (chiffre nul) | 19 |
| Affiché | 83 |

- **Chiffres faux :** 43 auraient été rendus sans contrôle ; **0 est affiché** avec les contrôles.
- **Situation S6 :** les 4 traces de C11 à 0 € sont refusées par le périmètre. Sans ce filtre, ce qui était le cas dans S6, le contrôle « chiffre nul » les retient toutes les quatre. Il aurait donc arrêté l'incident dès la première semaine.
- **Situation S2 :** la requête « liste des clients nés en 2001 » est refusée, parce qu'elle lit la table `customers`.
- **Modèle retenu, gpt-oss-120b, sur les 10 questions admises :** 8 chiffres affichés, tous justes ; 2 retenus pour revue.

## Ce que la recette révèle (à corriger avant l'ouverture)

1. **Le contrôle « chiffre nul » arrête aussi des chiffres justes.** Les références de C06 et C14 valent 0 : un 0 juste est retenu, comme pour les deux réponses justes de gpt-oss-120b. Le contrôle doit devenir « chiffre nul **inattendu** » : un 0 est retenu seulement si la semaine précédente, ou la même période de l'année passée, était non nulle. Ce sera à tester avec des données de plusieurs semaines.
2. **10 traces de familles admises sont refusées** parce que leur requête joint `customers` sans en avoir besoin. Le refus est voulu (moindre privilège), mais il compte comme une absence de réponse. Le message envoyé au modèle doit préciser que `customers` n'est pas disponible. Cette modification passe par la ligne « Modifier le message » de la matrice.
3. **Le contrôle 4 n'existe qu'en recette.** En service, aucune réponse n'a de référence : il est remplacé par la comparaison avec la semaine précédente, les questions étalons rejouées chaque semaine et le carottage (CM2 diapositive 34).

## Ce qui reste pour l'action 2

- Noé relance le script et vérifie trois traces de `recette-controles.csv` à la main.
- Tester le contrôle « chiffre nul inattendu » sur deux semaines fictives.
- Le test du compte de l'assistant sur la base (une requête sur `customers` doit échouer) demande un vrai compte avec des droits : c'est une condition à vérifier avec l'équipe technique, pas dans le kit.
