# Rapport avant/après de la copie corrigée

Statut : complet. Seconde extraction du kit inchangée : oui. Données inventées ; montants en centimes d'euro hors taxes.

## Décisions

13 appliquées sur 13.


## Lignes

| Table | Seconde extraction | Copie |
|---|---:|---:|
| product | 6 | 5 |
| customers | 60 | 56 |
| orders | 402 | 394 |

Quarantaine : 12 lignes, chiffre d'affaires exclu N/D (prix manquant) centimes HT.

## Règles de qualité : 17 règles comparées

| Règle | Écarts sur la seconde extraction | Écarts sur la copie | Seuil |
|---|---:|---:|---:|
| Q01 | 0 | 0 | 0 |
| Q02 | 1 | 0 | 0 |
| Q03 | 2 | 0 | 0 |
| Q04 | 0 | 0 | 0 |
| Q05 | 1 | 0 | 0 |
| Q06 | 2 | 0 | 0 |
| Q07 | 0 | 0 | 0 |
| Q08 | 1 | 0 | 0 |
| Q09 | 1 | 0 | 0 |
| Q10 | 1 | 0 | 0 |
| Q11 | 1 | 0 | 0 |
| Q12 | 1 | 9 | 0 |
| Q13 | 0 | 0 | 0 |
| Q14 | 1 | 0 | 0 |
| Q15 | 1 | 0 | 0 |
| Q16 | 0 | 0 | 0 |
| Q17 | 1 | 0 | 0 |

## Références : 20 références comparées

| Question | Première extraction | Seconde extraction | Copie corrigée | Copie - première extraction |
|---|---:|---:|---:|---:|
| C01 | 792800 | 803780 | 792800 | 0 |
| C02 | 590320 | 581530 | 511490 | -78830 |
| C03 | 936350 | 938630 | 911400 | -24950 |
| C04 | 2826250 | 2828530 | 2801300 | -24950 |
| C05 | 38480 | 38480 | 38480 | 0 |
| C06 | 0 | 1490 | 0 | 0 |
| C07 | 13970 | 13970 | 13970 | 0 |
| C08 | 605580 | 596790 | 526750 | -78830 |
| C09 | 487980 | 496690 | 426650 | -61330 |
| C10 | 558980 | 508930 | 508930 | -50050 |
| C11 | 446690 | 455400 | 385360 | -61330 |
| C12 | 1666490 | 1682180 | 1641540 | -24950 |
| C13 | 107740 | 112740 | 107740 | 0 |
| C14 | 0 | 4470 | 0 | 0 |
| C15 | 168680 | 195100 | 168680 | 0 |
| C16 | 376740 | 367490 | 322100 | -54640 |
| C17 | 258180 | 263150 | 219250 | -38930 |
| C18 | 62480 | 62480 | 62480 | 0 |
| C19 | 1990 | 1990 | 1990 | 0 |
| C20 | 1106090 | 1106090 | 1106090 | 0 |

Interprétation de l'équipe : à rédiger sous ce rapport (écarts restants, cause, fonction qui en répond, décision).

---

## Les quatre réponses demandées

### 1. Quelles règles restent en écart sur la copie, et pourquoi ?

Seule **Q12** (commande dont le client existe) reste en écart, avec **9 lignes**. Ce sont les 9 commandes du client **C009** (613,30 € HT au total). Le client C009 est en quarantaine (K02 : date de naissance écrite `10/03/2001`, hors format) : sa fiche sort de la copie, mais ses commandes restent. L'écart est donc la conséquence voulue d'une quarantaine, pas une nouvelle anomalie. Ces 9 commandes comptent dans les totaux par période et par produit. Elles disparaissent des questions qui joignent `customers`, celles avec une condition d'âge. L'écart disparaît quand le propriétaire donne la date juste.

### 2. Pour quelles questions la valeur de la copie diffère-t-elle de la première extraction, et pourquoi ?

Dix questions diffèrent. **Toutes les différences viennent de lignes en quarantaine, donc d'anomalies non corrigées. Aucune ne vient d'une correction légitime**, puisque aucune ligne n'est encore corrigée. Contrôle fait : une copie de simulation qui reprend pour ces lignes les valeurs de la première extraction retrouve exactement les 20 références.

| Question | Première extraction | Copie | Écart (centimes) | Lignes en quarantaine qui l'expliquent |
|---|---:|---:|---:|---|
| C02 | 590 320 | 511 490 | −78 830 | C009 (K02) −61 330 ; O0001 l.2 (K07) −16 250 ; O0006 l.11 (K09) −1 250 |
| C03 | 936 350 | 911 400 | −24 950 | K07 −16 250 ; O0004 l.6 (K08) −7 450 ; K09 −1 250 |
| C04 | 2 826 250 | 2 801 300 | −24 950 | K07, K08, K09 |
| C08 | 605 580 | 526 750 | −78 830 | K02, K07, K09 |
| C09 | 487 980 | 426 650 | −61 330 | K02 |
| C10 | 558 980 | 508 930 | −50 050 | K02 −32 550 ; K07 ; K09 |
| **C11** | **446 690** | **385 360** | **−61 330** | **K02 : C009, né en 2001, a 25 ans au 1er décembre 2026** |
| C12 | 1 666 490 | 1 641 540 | −24 950 | K07, K08, K09 |
| C16 | 376 740 | 322 100 | −54 640 | K02 −37 140 ; K07 ; K09 |
| C17 | 258 180 | 219 250 | −38 930 | K02 −21 430 ; K07 ; K09 |

Sur la seconde extraction brute, les anomalies gonflent aussi certains chiffres. C01 prend +10 980 : le doublon O0059 (+5 000) et la commande O0222 d'un client inexistant (+5 980). C06 passe de 0 à 1 490 avec la commande O0223, antérieure à l'inscription de son client. C14 passe de 0 à 4 470 avec la commande O0224, datée du 15 novembre 2026, après l'extraction. Une requête juste sur une donnée fausse donne un chiffre faux (cours 2, diapositive 5).

### 3. Quel chiffre d'affaires la quarantaine retire-t-elle ? Qui décide, et pour quand ?

- Les lignes de commande en quarantaine retirent **35 640 centimes, soit 356,40 € HT**. Détail : O0001 l.2 16 250 ; O0004 l.6 7 450 ; O0006 l.11 0 (quantité 0) ; O0222 5 980 ; O0223 1 490 ; O0224 4 470. **S'y ajoute O0058 (2 unités du produit f), au montant N/D faute de prix** : l'outil écrit donc « N/D (prix manquant) ».
- Les 4 fiches clients en quarantaine (C011 l.60, C009, C016, C017) ne portent pas de montant. Les 9 commandes de C009 (613,30 € HT) restent dans les totaux, mais sortent des questions d'âge.
- **Qui décide** : le Propriétaire des données de ventes, à partir des réponses écrites des responsables de la boutique. Le Référent données saisit la décision, et elle n'est validée qu'avec la pièce datée.
- **Échéance** (hypothèse de l'équipe, à faire valider par le directeur financier) : avant le tableau de bord du lundi 14 décembre 2026. D'ici là, aucun chiffre issu de la seconde extraction n'est diffusé.

### 4. Quelle référence vaut pour quelle extraction ?

- `reference-i3.csv` (20 valeurs) vaut **uniquement pour la première extraction** `boutique.sqlite` (empreinte `0077e235adc2ca64`). C'est sur elle qu'Adem et Kaïs ont fait le second calcul.
- **Aucune référence ne vaut pour la seconde extraction brute** (`f24d7c45bd75b352`) : 12 règles y sont en écart, donc on n'y calcule rien.
- Pour la copie corrigée (`9a79b2c2de25d7b5`), les références sont celles de la colonne « Copie corrigée » du rapport. Elles sont provisoires tant que la quarantaine n'est pas levée. Chaque référence se cite avec l'empreinte de sa base.
- Conséquence : le score de 93 justes sur la copie est calculé avec les références de la première extraction. Pour juger un modèle sur la copie, il faut d'abord recalculer et faire contrôler les références de la copie par un second membre. C'est l'exemple de critère d'acceptation donné par l'énoncé.


Interprétation complète et coûts : `../interpretation-etape1.md` (v1 provisoire, 08/12/2026, rédigée avec Claude, à relire par Noé).
