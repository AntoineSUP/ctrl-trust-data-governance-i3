# Compte rendu de l'encadrement 2

**Équipe** Ctrl+Trust · **Version** v1 provisoire · **Date** 8 décembre 2026
Séance BDML2 du 8 décembre 2026 (13 h 55 - 16 h 50). Rédaction préparée avec l'assistant Claude ; chaque point est relu et assumé par le membre indiqué avant d'être montré à l'enseignant.

## 1. Décision intermédiaire, usage par usage (Antoine)

Décision v1 du 08/12/2026, `fiche-decision.md` : **mise en service restreinte**.

| Usage | Décision |
|---|---|
| Tableau de bord interne du lundi (CA HT par période et par liste de produits, contrôleur de gestion) | Mettre en service, après les conditions 1 à 4 de la fiche |
| Commandes de stock | Restreindre : chiffres d'ensemble, contrôle de vraisemblance et relecture avant chaque commande, après le pilote |
| Commissions des partenaires | Attendre : aucune référence indépendante par partenaire |
| TVA et chiffres envoyés à la banque | Exclure comme source ; recoupement seulement |
| Primes des vendeurs salariés | Exclure |

## 2. Deux preuves (Jacky)

- **Décision de données.** K10 (`corrections.csv`) : suppression de la ligne 399 de `orders`, doublon exact de la ligne 106 (O0059, C051, produit c, 4 unités, +50,00 € HT sur avril). Proposée par le Référent données, approuvée par le Propriétaire des données de ventes. Les 12 autres anomalies sont en quarantaine : elles retirent 356,40 € HT, plus la commande O0058, dont le prix est inconnu. Le propriétaire des données de ventes décide avant le 14/12/2026. *À remplacer par une ligne `corriger` avec sa source datée dès que les réponses projetées de la boutique sont saisies.*
- **Compte par genre de questions** (`comptes-par-groupe.csv`, traces du 25/09/2026). Sur les 14 modèles : questions sans condition d'âge, 109 justes, 0 faux, 31 sans réponse sur 140 traces ; questions avec une condition d'âge, 56 justes, 43 faux, 41 sans réponse sur 140 traces. Modèle retenu, groq:openai/gpt-oss-120b : 10 justes, 0 faux, 0 sans réponse sur 10 questions de chaque genre.
- Effet de la donnée : 165 justes sur 280 traces sur la première extraction, 45 sur la seconde, 93 sur la copie corrigée. Les références restent celles de la première extraction (`interpretation-etape1.md`).

## 3. Contrôle et escalade (Antoine)

- **Seuil** du tableau de bord : au plus 1 chiffre faux sur les questions testées (CM2 diapositive 30), écrit avant les comptes. Il est atteint : 0 faux sur 10.
- **Qui arrête l'usage** : le référent contrôle, sans attendre la direction. Son suppléant est le contrôleur de gestion. La direction générale autorise la reprise par écrit (`politique-escalade.md` v2, `responsabilites.csv`).
- **Délais** : dans l'heure pour retenir un chiffre (niveau 1) ; suspension le jour même pour un écart confirmé (niveau 2) ; direction et DPO le jour même pour un usage grave ou une exposition de données (niveau 3).

## 4. Ce qui manque avant le jalon 3 (Noé)

| Ordre | Responsable | Livrable | Critère d'acceptation | Charge |
|---|---|---|---|---|
| 1 | Jacky, contrôle par Noé | Corrections sourcées et copie corrigée définitive | Chaque ligne `corriger` cite une réponse écrite datée. Un second membre recalcule au tableur, sur les CSV de la copie corrigée, la référence d'une question dont la valeur a changé (C11) et retrouve le même montant. | 1 h 30 |
| 2 | Noé, avec l'équipe technique fictive | Recette des conditions avant ouverture (commencée : `recette-controles.md`, 0 chiffre faux affiché sur 43 ; contrôle « chiffre nul » à affiner, il retient aussi C06 et C14 dont la référence vaut 0) | La trace C11 à 0 € est retenue par le contrôle de vraisemblance. La demande S2 est refusée et journalisée. Une requête sur `customers` échoue avec le compte de l'assistant. Preuves dans `dossier-i3`. | 2 h |
| 3 | Antoine, avec Kaïs | Fiche de décision finale et table des preuves | Chaque affirmation renvoie à un fichier que le lecteur peut ouvrir. Chaque condition a une vérification, un responsable et une échéance. La date de révision est écrite. | 2 h |

## 5. Limites de la séance (Adem)

- Vingt questions, dix par genre. 10 justes sur 10 laissent un taux d'erreur réel possible jusqu'à environ 26 % (calcul de la diapositive 31 du cours 2). Cela suffit pour un usage restreint et surveillé, pas pour ouvrir à toutes les équipes.
- Données inventées (59 clients) et réponses des modèles d'une seule journée. Les anomalies de la seconde extraction ont été injectées pour l'exercice.
- Les coûts et les capacités (50 €, 2 000 €, 300 € par erreur ; 12 minutes par vérification) sont des hypothèses du cours 3, pas des mesures.
- Les durées de conservation marquées « hypothèse » doivent être validées par le DPO et le juriste.
- Le test d'explication est à faire en séance, avec deux lecteurs d'une autre équipe.
- Le P4 du jalon 1 est fait : Jacky a appliqué seul la règle v1 à E2 et E7 (`p4-jacky.md`) ; ses deux hésitations motivent deux changements de la règle v2.

## 6. Contributions, IA et questions (Kaïs)

- **Contributions** (détail dans `contributions.csv`) :
  - Antoine : profils d'accès, matrice, capacité de relecture, règle v2, fiche de décision (rubriques 1 et 2).
  - Jacky : décisions de correction, cycle de vie, étendue de l'incident, coûts du tableau de bord, fiche (rubriques 6 et 7).
  - Noé : règles et rejeux, seuils, comptes, plan de contrôle, traces de C11, coûts du stock et des commissions, fiche (rubriques 3 et 4).
  - Adem : registre des risques (R04 à R06), pilotage de l'incident, fiche (rubrique 5).
  - Kaïs : interprétation de l'étape 1, rubrique 5 du périmètre, test d'explication, communication de l'incident, recommandation.
- **IA** : l'assistant Claude a préparé les brouillons de l'encadrement 2, lancé les outils du kit et du complément, et relu le jalon 1. Codex a été utilisé au jalon 1. Tout est déclaré dans `declaration-ia.csv` ; la vérification humaine est à compléter par chaque déclarant.
- **Questions à l'enseignant** :
  - Le total minimal de 10 personnes est-il un ordre de grandeur acceptable ?
  - Faut-il recalculer et faire contrôler les 20 références sur la copie corrigée pour le jalon 3, ou seulement celles qui changent ?
