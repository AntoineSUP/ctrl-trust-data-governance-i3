# Fiche incident

Supports réalisés avec assistance IA (Claude et Codex).

Numéro : INC-2026-01 (situation S6 du kit, fictive)
Équipe : BDML2-E1 Ctrl+Trust
Version : v1
Date de rédaction : 2026-12-08
Pilote de l'incident : Adem (référent risques et éthique). Brouillon préparé avec l'assistant Claude, relu et assumé par Adem ; traces vérifiées par Noé, étendue par Jacky, communication par Kaïs.

Les dates du scénario sont fictives (hypothèse de l'équipe) : l'indicateur affiche 0 € HT les lundis 30 novembre et 7 décembre 2026.

## 1. Identification

| Élément | Réponse |
|---|---|
| Date et heure de détection | Lundi 7 décembre 2026, 10 h 15 (hypothèse) |
| Détecté par (fonction) | Une responsable du marketing, utilisatrice du tableau de bord (équipe utilisatrice) |
| Moyen de détection | Signalement d'un utilisateur : le chiffre est nul pour la deuxième semaine de suite. Aucun contrôle ne portait sur cet indicateur. |
| Début estimé de l'incident | Lundi 30 novembre 2026, première publication de l'indicateur (deux semaines affichées) |
| Service et usage concernés | Tableau de bord hebdomadaire, indicateur « CA HT des clients de 25 ans au 01/12/2026 » (question C11 du kit), calculé par l'assistant. Usage hors du périmètre v1 (questions d'âge exclues). |

## 2. Description

Valeur affichée : 0 € HT, deux semaines de suite. Valeur attendue : 446 690 centimes, soit 4 466,90 € HT (`reference-i3.csv`, C11, sur la première extraction). Trace : `L2:groq:openai/gpt-oss-20b:C11`, lot 2, 25/09/2026 13:40:00 UTC, `rejeu-lot2.csv`. Valeur rejouée : 0. Requête :

```sql
SELECT COALESCE(SUM(o.quantity_product * p.price), 0) AS revenue_cents
FROM orders o JOIN customers c ON o.customer_id = c.customer_id
JOIN product p ON o.product_id = p.product_id
WHERE c.birth_date = '2001-12-01'
```

Dans `rejeu-lot2.csv`, filtré sur C11 : **4 modèles sur 14 rendent 0** (gpt-oss-20b, cohere/north-mini-code, inclusionai/ling-3.0-flash-fin, poolside/laguna-xs-2.1). 5 rendent la bonne valeur, 2 ont un SQL invalide, 2 ne répondent pas (fournisseur), 1 (allam-2-7b) rend un résultat vide. Le 0 est donc un accord erroné : plusieurs modèles s'accordent sur une valeur fausse.

## 3. Données et personnes concernées

| Élément | Réponse |
|---|---|
| Données en cause (tables, colonnes) | customers.birth_date, customers.customer_id, orders, product.price |
| Données personnelles concernées : oui ou non, lesquelles | Oui, en lecture : date de naissance des clients. Elles n'ont été ni divulguées, ni modifiées, ni perdues. Le chiffre affiché est un total. |
| Personnes ou décisions touchées | Lecteurs du tableau (équipe marketing, retrouvés dans le journal des accès s'il existe, sinon par la liste de diffusion du tableau) ; décisions marketing prises sur un segment « 25 ans » jugé sans chiffre d'affaires (à inventorier avec la responsable marketing). |
| Volume concerné | 2 publications hebdomadaires ; écart de 4 466,90 € HT par publication sur la base du kit. Autres chiffres du même genre : avec gpt-oss-20b, les questions avec une condition d'âge donnent 8 justes et 2 faux sur 10 (C11, et C02 : 440 080 contre 590 320 centimes) ; tous modèles, 43 faux sur 99 chiffres rendus (`comptes-par-groupe.csv`). Mesuré par Jacky. |

## 4. Qualification

| Question | Réponse et justification |
|---|---|
| Erreur de calcul ou de qualité des données ? | Erreur de calcul : la requête prend « avoir exactement 25 ans au 01/12/2026 » pour « être né le 01/12/2001 ». Les données ne sont pas en cause : le SQL de référence rend 446 690 sur la même base. |
| Incident de sécurité (confidentialité, intégrité, disponibilité) ? | Atteinte à l'intégrité de l'information publiée (chiffre faux diffusé). Aucune atteinte à la confidentialité ni à la disponibilité des données. |
| Violation de données personnelles au sens de la définition officielle ? Source et date de consultation | Non. Le RGPD, article 4, point 12, définit une violation comme une destruction, une perte, une altération, une divulgation ou un accès non autorisé à des données personnelles. Ici, seul un total faux a été affiché (CM2 diapositive 46, cas A). Définition consultée dans le cours 2 le 08/12/2026. |
| Obligation de notification ou d'information qui en découle | Aucune notification à la CNIL (pas de violation). Le DPO est informé : l'indicateur traite la date de naissance sans finalité écrite, ce que le périmètre exclut. Les lecteurs du chiffre sont informés avec la valeur corrigée. |
| Gravité retenue (1 à 3) | 2 : décisions marketing possibles sur un chiffre faux pendant deux semaines, usage hors périmètre ; pas d'usage fiscal ou bancaire ni d'effet sur une rémunération. |

## 5. Mesures immédiates

Étape 2 du cours 3 (diapositive 38) : contenir avant de comprendre.

| Mesure | Responsable | Date | Effet constaté |
|---|---|---|---|
| Suspendre l'indicateur et retirer le chiffre du tableau, sans attendre la direction ni la cause | Référent contrôle (suppléant : contrôleur de gestion) | 07/12/2026, 11 h 15, dans l'heure qui suit le signalement | Le tableau n'affiche plus que « indicateur suspendu » |
| Suspendre toutes les questions avec une condition d'âge dans l'assistant | Référent contrôle ; l'équipe technique exécute | 07/12/2026, même jour | Aucune réponse d'âge rendue |
| Conserver les preuves avant toute correction (rubrique 11) | Référent données | 07/12/2026, même jour | Trace, extraction et captures archivées |
| Prévenir les lecteurs : chiffre retiré, ne pas l'utiliser | Porte-parole, pour le référent risques et éthique | 07/12/2026, même jour | Accusé de lecture de la responsable marketing |

## 6. Cause

Cause technique : la clause `WHERE c.birth_date = '2001-12-01'` ne garde que les clients nés le jour exact. « Âgé d'exactement 25 ans au 01/12/2026 » couvre les naissances du 02/12/2000 au 01/12/2001 inclus (âge révolu, `protocole-analyse-traces.md`). Aucun client du kit n'est né le 01/12/2001 : la somme vaut 0. Preuve : `c11.sql`, trace `L2:groq:openai/gpt-oss-20b:C11`.

Cause organisationnelle : un indicateur publié sans contrôle avant affichage (aucun contrôle de vraisemblance sur un chiffre nul), sans référence indépendante et hors du périmètre approuvé. Aucune fonction n'était nommée pour le contrôler. Preuve : énoncé S6 (« personne ne contrôlait cet indicateur ») ; périmètre v1, rubrique 4.

## 7. Actions correctives

| Action | Responsable | Échéance | Indicateur de vérification |
|---|---|---|---|
| Ajouter le contrôle « chiffre nul ou écart de plus de 20 % avec la semaine précédente → chiffre retenu, revue par une personne » | Équipe technique réalise ; référent contrôle approuve | Avant toute reprise | Test : la trace C11 de gpt-oss-20b est retenue, pas affichée |
| Rejouer toutes les questions d'âge avec le modèle retenu contre les références | Référent contrôle | Avant toute reprise | 10 justes sur 10 (déjà observé pour gpt-oss-120b, traces du 25/09/2026) |
| Écrire la finalité de la date de naissance ou retirer la lecture de cette colonne | Référent données ; avis du DPO | Avant toute reprise d'une question d'âge | Dictionnaire relu par le DPO |
| Inscrire chaque indicateur publié au plan de contrôle, avec un responsable | Responsable de gouvernance | 14/12/2026 | `plan-de-controle.csv` : 0 indicateur sans responsable |

## 8. Communication

| Destinataire | Message | Date | Par qui |
|---|---|---|---|
| Responsable marketing et lecteurs du tableau | Le chiffre « CA des 25 ans » était faux (0 € au lieu de 4 466,90 € HT sur la base du kit). Il est retiré ; toute décision prise avec doit être signalée. | 07/12/2026 | Porte-parole (Kaïs), pour le pilote |
| Propriétaire des données de ventes et directeur financier | Incident INC-2026-01 : faits, mesures, usage suspendu | 07/12/2026 | Référent risques et éthique (Adem) |
| Direction | Incident contenu, gravité 2, demande de décision sur la reprise | 07/12/2026 | Référent risques et éthique (Adem) |
| DPO | Traitement de la date de naissance sans finalité écrite ; pas de violation | 07/12/2026 | Référent risques et éthique (Adem) |

## 9. Décision de reprise

Reprise restreinte, décidée par la direction, par écrit. L'indicateur « CA des 25 ans » reste suspendu tant que trois conditions ne sont pas prouvées : la finalité de la date de naissance est écrite et approuvée sur avis du DPO ; le contrôle de chiffre nul passe le test de la rubrique 7 ; les questions d'âge rejouées sont toutes justes. Le tableau de bord sur la période et la liste de produits reprend dès que le contrôle de vraisemblance est en place. Échéance de réexamen : 14/12/2026.

## 10. Retour d'expérience

Réunion dans la semaine (CM3 diapositive 40). Ce qui change :
- Règle : la politique d'escalade v2 ajoute les déclencheurs « chiffre nul inattendu » et « règle de qualité en écart sur une nouvelle extraction », et nomme le référent contrôle comme fonction qui arrête l'usage.
- Contrôle qui aurait détecté l'erreur dès la première semaine : le contrôle de **vraisemblance** avant affichage (CM2 diapositive 29). Un chiffre nul sur un segment qui avait un chiffre d'affaires la semaine précédente, ou dans la référence, est retenu et regardé par une personne.
- Responsabilité : aucun indicateur publié sans ligne au plan de contrôle.
- Référence : chaque question publiée a une référence indépendante, recalculée à chaque nouvelle extraction.

## 11. Preuves conservées

| Preuve | Emplacement | Durée de conservation |
|---|---|---|
| Trace de la réponse fausse : question, requête, chiffre, date, modèle | `rejeu-lot2.csv`, cell_id `L2:groq:openai/gpt-oss-20b:C11` ; `c11.sql` | 3 ans après clôture (cycle-de-vie.csv, fiche incident) |
| État des données ce jour-là | `kit-i3/data/boutique.sqlite` (sha256 0077e235adc2ca64) ; référence C11 dans `reference-i3.csv` | Idem |
| Ce que l'utilisateur a vu, et ce qu'il en a fait | Captures des deux tableaux (à joindre) ; signalement de la responsable marketing | Idem |
| Suite des faits : qui a été prévenu, à quelle heure, qui a décidé | Rubriques 5 et 8 de cette fiche ; `journal-decisions.csv` | Idem |
