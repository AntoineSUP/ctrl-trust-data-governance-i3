# Périmètre d'usage de l'assistant

Supports réalisés avec assistance IA (Claude et Codex).

**Équipe :** Ctrl+Trust, BDML2-E1 (Antoine, Jacky, Noé, Adem, Kaïs)
**Version :** v2 (rubriques 3 et 5 ajoutées à l'encadrement 2)
**Date :** 2026-12-08 (v1 : 2026-11-25)
**Rédigé par :** Antoine (responsable de gouvernance)
**Contrôlé par :** Kaïs (porte-parole de la décision)

**Phrase de périmètre.** L'assistant IA aide le contrôleur de gestion à produire, chaque lundi, le tableau de bord interne du chiffre d'affaires HT de la semaine écoulée, par période et par produit, afin de décider s'il convient de signaler une baisse d'activité à la direction. Une erreur pourrait masquer une baisse réelle ou provoquer une fausse alerte, mais reste corrigeable lors du tableau de bord suivant. Pour limiter ce risque, la période et la définition du chiffre sont affichées, les résultats sont comparés à ceux de la semaine précédente et le directeur financier effectue une relecture hebdomadaire avant leur transmission à la direction.

## 1. Usage visé

| Élément | Réponse | Preuve ou hypothèse |
|---|---|---|
| Utilisateurs autorisés (fonctions) | Le contrôleur de gestion (DAF) ; relecture par le directeur financier | Page « Qui fait quoi dans la boutique » |
| Questions admises (familles et exemples) | Chiffre d'affaires HT par période (C01, C04, C05, C06, C07, C20) et par liste de produits (C03, C12, C13, C14) | Énoncé de l'encadrement 1, étape 1 ; limites-des-vingt-cas.md |
| Décisions que la réponse soutient | Décider s'il convient de signaler une baisse d'activité à la direction | Hypothèse : le tableau de bord suit l'évolution du CA HT et sert à signaler les baisses d'activité |
| Décisions exclues | TVA, chiffres envoyés à la banque, commissions des partenaires, prime d'un vendeur salarié, marge par produit, prix et commandes de stock | Cours 1, diapositives 34 et 35 |
| Données mobilisées (tables et colonnes) | orders : date, product_id, quantity_product ; product : price | schema.sql |
| Données exclues | Table customers et champ orders.customer_id | Minimisation : inutile au calcul du CA HT |
| Moment d'usage (fréquence, délai attendu) | Chaque lundi, pour la semaine écoulée | Hypothèse : du lundi 00:00:00 UTC inclus au lundi suivant 00:00:00 UTC exclu |

## 2. Conséquences d'une réponse erronée

| Usage | Conséquence d'une erreur | Personnes exposées | Gravité (1 à 3) | Contrôle exigé avant usage |
|---|---|---|---:|---|
| Tableau de bord interne | Une baisse réelle passe inaperçue ou une fausse alerte remonte à la direction. Erreur corrigeable au tableau de bord suivant. | Contrôleur de gestion et direction | 1 | Affichage de la période et de la définition du CA HT, comparaison à la semaine précédente et relecture par le directeur financier. |
| Chiffre communiqué à l'extérieur (TVA, banque) | Redressement fiscal, intérêts de retard et majorations. Une erreur de 2 % sur un mois représente environ 13 000 € de TVA mal déclarée. Risque de rupture du prêt de 5 M€ et de remboursement immédiat. | Entreprise, DAF, administration fiscale et banque | 3 | Calcul effectué par la comptabilité ; l'assistant sert uniquement au recoupement. Usage interdit dans le périmètre actuel. |
| Montant qui engage une personne (commissions, primes) | Rémunération incorrecte, préjudice financier et contestation. Le calcul est impossible avec la base actuelle, car orders ne contient aucune colonne vendeur. | Salariés, partenaires et entreprise | 3 | Référence indépendante avant chaque paiement. Usage interdit dans le périmètre actuel. |
| Autre usage : prix et stock | Une erreur sur les ventes entraîne une mauvaise décision de commande, pouvant provoquer des stocks invendus ou des ruptures. | Équipe commerciale, entreprise et clients | 2 | Comparaison avec les ventes du mois précédent avant toute commande. Usage hors périmètre actuel. |

Échelle de gravité retenue : 1 = faible et réversible ; 2 = conséquence opérationnelle ou commerciale significative ; 3 = conséquence financière, réglementaire ou individuelle importante.

## 3. Critères de réussite

Seuils d'acceptation repris du cours 2 (diapositive 30) et écrits avant la lecture des comptes par genre de questions (journal du 08/12/2026). Ce sont des hypothèses justifiées par le coût d'une erreur (CM3 diapositive 15).

| Usage | Seuil retenu | Effectif sur lequel il est mesuré | Source |
|---|---|---|---|
| Tableau de bord interne | Au plus 1 chiffre faux sur les questions testées du genre ouvert ; relecture chaque semaine | 10 questions sans condition d'âge (période et liste de produits) | CM2 diapositive 30 ; comptes-par-groupe-modele-retenu.csv |
| Prix et commandes de stock | Aucun chiffre faux sur les questions testées ; contrôle de vraisemblance avant chaque commande | 10 questions sans condition d'âge | CM2 diapositive 30 |
| Commissions des partenaires | Aucun chiffre faux ; recoupement avant chaque paiement | Aucune question de test : 0 question par vendeur partenaire (pas de colonne vendeur) | CM2 diapositive 30 ; schema.sql |
| TVA et chiffres envoyés à la banque | Aucun seuil ne suffit : le chiffre vient de la comptabilité, l'assistant sert seulement à recouper | Sans objet | CM2 diapositive 30 |
| Questions avec une condition d'âge (tout usage) | Fermées tant que la finalité de la date de naissance n'est pas écrite (CM3 diapositive 11, condition 3) | 10 questions avec une condition d'âge : 43 faux sur 99 chiffres rendus, tous modèles | comptes-par-groupe.csv |

Résultat comparé au seuil, modèle retenu groq:openai/gpt-oss-120b (traces du 25/09/2026) : 10 justes, 0 faux, 0 sans réponse sur 10 questions sans condition d'âge. Seuil du tableau de bord atteint. Limite : 10 questions justes laissent un taux d'erreur réel possible jusqu'à environ 26 % (même calcul que CM2 diapositive 31 : 1 − 0,05^(1/10)) ; l'usage reste restreint et surveillé.

**Restriction issue de la situation S1 (marketing, clients de 25 ans).** Un taux global (20 questions) ne décrit pas le service pour le marketing : tous modèles, les questions d'âge donnent 56 justes, 43 faux et 41 sans réponse sur 140 traces, contre 109 justes, 0 faux et 31 sans réponse sur 140 traces pour les questions sans âge. L'usage « campagnes ciblant un âge » est exclu : il exige la date de naissance, sans finalité écrite, et il se fonde sur le genre de questions le plus fautif (registre R06).

## 4. Exclusions et limites assumées

| Exclusion ou limite | Raison | Condition pour la lever |
|---|---|---|
| Données personnelles des clients (customers) | Inutiles au calcul du CA HT ; principe de minimisation des données | Besoin métier justifié et analyse RGPD |
| Marge par produit | Absence de coûts d'achat dans la base et de questions de test dédiées | Intégration des coûts d'achat et validation de nouveaux tests |
| Prime d'un vendeur salarié | Usage non testé ayant des conséquences individuelles sur la rémunération | Analyse RGPD, gestion des droits d'accès et validation de tests dédiés |
| Commissions des partenaires | Usage non testé pouvant entraîner des conséquences financières | Intégration des règles contractuelles et validation de tests dédiés |
| Usages fiscaux, comptables, déclaratifs ou bancaires | Conséquences financières et réglementaires plus importantes en cas d'erreur | Validation métier spécifique, contrôles renforcés et nouveaux tests |
| Questions avec une condition d'âge et campagnes marketing ciblées par âge (S1) | 43 faux sur 99 chiffres rendus (tous modèles) ; date de naissance sans finalité écrite | Finalité écrite et avis du DPO, nouvelles références contrôlées, seuil atteint |
| Listes nominatives et totaux sur moins de 10 personnes (S2) | Un total sur une personne est la liste de ses achats (CM2 diapositive 23) | Aucune : refus permanent pour l'assistant |

**Situation S2 tranchée (étape 2).** Un stagiaire demande « les clients nés en 2001 avec leur date de naissance ». Décision : **refus**. La demande est hors périmètre (données clients exclues, rubrique 1), le profil du stagiaire n'existe pas dans `profils-acces.csv` (refus par défaut) et une liste nominative n'est jamais rendue, même en total (7 clients nés en 2001 dans la base : `requetes-acces-etape2.txt`). Le journal des accès garde : identifiant du demandeur, date et heure, profil, texte de la question, motif du refus, « aucune donnée rendue ». La demande est signalée au propriétaire des données de ventes et portée au rapport mensuel des demandes refusées lu par le DPO.

**Plan de repli.** En cas d'absence de réponse de l'assistant ou d'incohérence du résultat, le contrôleur de gestion demande à un analyste distinct de recalculer le chiffre d’affaires HT indépendamment de l’assistant.

**Escalade (proposition, à reprendre à l'étape 5).** Dès qu'une absence de réponse ou un écart non expliqué est constaté, le contrôleur de gestion prévient le directeur financier le lundi matin, avant toute diffusion du tableau de bord. Le directeur financier décide de valider, de suspendre ou de reporter la transmission. Délai et seuil : hypothèses à valider en équipe.

## 5. Hypothèses et questions ouvertes

Rédigé pour Kaïs (porte-parole), étape 2 de l'encadrement 2.

| Hypothèse ou question | Effet si elle est fausse | Qui la lève | Échéance |
|---|---|---|---|
| Total minimal de 10 personnes en dessous duquel l'assistant refuse un total | Trop bas : un total révèle les achats d'une personne ; trop haut : refus de questions légitimes | La direction, sur avis du DPO | Avant l'ouverture du pilote |
| L'assistant interroge la base avec les droits de la personne qui pose la question | Sans cela, l'assistant voit plus que l'utilisateur (CM2 diapositive 23) | L'équipe technique réalise ; le propriétaire des données de ventes approuve | Avant l'ouverture |
| Durées de conservation marquées « hypothèse » dans `cycle-de-vie.csv` | Données gardées sans finalité, ou preuve détruite trop tôt | Le DPO et le juriste ; le propriétaire des données de ventes approuve | Avant l'ouverture |
| La trace porte l'identifiant de l'utilisateur et devient le journal des accès | Impossible de retrouver qui a lu un chiffre faux (CM3 diapositive 39) | L'équipe technique | Avant l'ouverture |
| Le directeur commercial est nommé propriétaire des données de ventes | Aucune fonction n'approuve les corrections ni les droits | La direction | Avant l'ouverture |
| Les réponses écrites des responsables de la boutique valent source pour les corrections de la seconde extraction | Corrections sans source | Le propriétaire des données de ventes | Encadrement 2 (réponses projetées en séance) |
