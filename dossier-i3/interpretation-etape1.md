# Étape 1 : interprétation du rapport avant/après

**Équipe** Ctrl+Trust (BDML2-E1) · **Version** v1 provisoire · **Date** 8 décembre 2026
Rédigé avec l'assistant Claude pour Kaïs (porte-parole), **à relire par Noé** (référent contrôle). Décisions proposées par Jacky (référent données). Données inventées, montants hors taxes.

Fichiers sources : `regles-qualite.csv`, `resultats-qualite.csv` (base et seconde extraction), `corrections.csv`, `copie-corrigee/rapport-avant-apres.md`, `copie-corrigee/quarantaine.csv`, `resultats-qualite-copie.csv`, `bilan-variante.txt`, `bilan-copie.txt`, `sortie-corriger-copie.txt`.

## Résultats en bref

- 17 règles de qualité : 0 écart sur `boutique.sqlite` (première extraction) ; 12 règles en écart sur `boutique-variante.sqlite` (seconde extraction, 2 octobre 2026), pour 13 lignes en anomalie.
- 13 décisions : 1 `supprimer` (doublon exact), 12 `quarantaine`, aucune `corriger`. Les réponses écrites des responsables de la boutique ne sont pas encore saisies : aucune valeur n'a été corrigée de mémoire. Proposé par le Référent données, approuvé par le Propriétaire des données de ventes (fonction nommée par `dictionnaire-donnees.csv`).
- Application : `"statut": "complet"`, `"seconde_extraction_inchangee": true`, 13 décisions appliquées sur 13, 17 règles et 20 références comparées.
- Réponses justes des 14 modèles (280 traces, références de la première extraction) : **165** sur la première extraction (`bilan-lot2.json`), **45** sur la seconde (`bilan-variante.txt`), **93** sur la copie corrigée (`bilan-copie.txt`). Les modèles, leurs requêtes et nos références sont les mêmes : seule la donnée change.

| Règle | Contrôle | Base | Seconde extraction | Copie |
|---|---|---:|---:|---:|
| Q02 | prix renseigné et positif | 0 | 1 | 0 |
| Q03 | identifiant client unique | 0 | 2 | 0 |
| Q05 | format de la date de naissance | 0 | 1 | 0 |
| Q06 | client majeur à l'inscription | 0 | 2 | 0 |
| Q08 | format de l'horodatage de commande | 0 | 1 | 0 |
| Q09 | aucune commande après l'arrêt de l'extraction | 0 | 1 | 0 |
| Q10 | couple commande-produit unique | 0 | 1 | 0 |
| Q11 | quantité strictement positive | 0 | 1 | 0 |
| Q12 | client de la commande existant | 0 | 1 | **9** |
| Q14 | commande après l'inscription du client | 0 | 1 | 0 |
| Q15 | une commande, un seul client | 0 | 1 | 0 |
| Q17 | produit commandé avec un prix | 0 | 1 | 0 |
| Q01, Q04, Q07, Q13, Q16 | unicité produit, format inscription, inscription future, produit existant, horodatage unique par commande | 0 | 0 | 0 |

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

## Pour le point de contrôle P1 (Kaïs)

- Réponses justes sur les trois bases : 165, puis 45, puis 93 (sur 280 traces).
- Une décision, sa source et sa fonction : K10 supprime le doublon exact de la ligne 106 (O0059, C051, produit c, 4 unités). Proposé par le Référent données, approuvé par le Propriétaire des données de ventes. Pour une correction avec source, prendre une ligne `corriger` une fois les réponses projetées saisies.
- Montant en quarantaine : 356,40 € HT, plus O0058 (prix de f inconnu). Décision du Propriétaire des données de ventes.
- Une question dont la valeur change : **C11** passe de 4 466,90 € à 3 853,60 € HT, parce que le client C009, né en 2001, est en quarantaine.

## Pour Adem : ce que deux anomalies auraient coûté, et à qui

Toutes les valeurs ci-dessous sont des **hypothèses**, prises du cours 3 (diapositives 15, 17 et 19).

1. **Doublon O0059 (K10)** : +50,00 € HT sur le chiffre d'affaires d'avril (C01, C12, C13…). Pour le tableau de bord interne, un chiffre faux coûte 50 € HT par erreur (hypothèse du cours 3, diapositives 15 et 17) : c'est le directeur financier qui l'approuve et la direction qui le lit. Si la ligne alimente les commissions, un partenaire est payé sur une vente comptée deux fois, à 300 € HT par erreur (hypothèse du cours 3, diapositive 19). Personnes exposées : la DAF et le partenaire.
2. **Date de naissance de C009 mal formée (K02)** : le client sort des questions d'âge et C11 baisse de 613,30 € HT. Avec la date `10/03/2001`, SQLite ne calcule aucun âge et le client disparaît sans aucun message d'erreur. Une décision fondée sur le segment des 25 ans (situation S1) est alors faussée. Coût : 50 € HT par chiffre faux pour le tableau de bord, 2 000 € HT s'il sert à une commande de stock (hypothèse du cours 3, diapositive 17). Personnes exposées : le client, l'équipe marketing, la direction.
3. **Pour mémoire, C017** (date de naissance de 2009, mineur à l'inscription) : la donnée d'une personne mineure se trouve dans un fichier réservé aux majeurs. C'est une question de conformité : le DPO doit en être informé.

## À mettre à jour quand les réponses de la boutique sont saisies

1. Jacky passe en `corriger` chaque ligne pour laquelle une réponse écrite donne la valeur. Il renseigne `colonne`, `valeur_avant` (exactement la valeur lue), `valeur_apres`, et `source_valeur` (qui a répondu, quand, avec quelle pièce). Les autres lignes restent en quarantaine.
2. Noé supprime `copie-corrigee`, relance `corriger-copie.py appliquer`, puis le contrôle et le rejeu sur la copie, depuis `kit-i3`.
3. Les quatre réponses ci-dessus sont à reprendre : écart de Q12, questions qui diffèrent, montant en quarantaine, références. Il faut aussi recopier cette interprétation sous le nouveau `rapport-avant-apres.md`, que l'outil régénère à chaque application.
4. Le contrôle de la simulation montre que si la boutique confirme les valeurs de la première extraction pour C009, C016, C017, O0001, O0004 et O0006, les 20 références de la copie redeviennent celles de `reference-i3.csv`.
