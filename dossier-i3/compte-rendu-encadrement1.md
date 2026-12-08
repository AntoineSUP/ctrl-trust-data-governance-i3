# Compte rendu de l’encadrement 1

**Équipe** Ctrl+Trust (BDML2) · **Version** v1.1 · **Date** 8 décembre 2026  
Séance BDML2 du 25 novembre 2026. Décision proposée à l’équipe.

## 1. Périmètre et décision provisoire

Décision provisoire : restreindre le pilote au tableau de bord interne du lundi, pour le contrôleur de gestion, sur le chiffre d’affaires HT par période et par liste de produits. Il sert à décider s’il faut signaler une baisse d’activité à la direction. L’ouverture du pilote suppose que la recette démontre le rejet d’une demande hors périmètre et le blocage d’un chiffre erroné. Le pilote reste soumis aux contrôles de la politique v1.1 et à l’autorisation de la direction générale. Les données clients, le filtrage par âge, la TVA, les chiffres bancaires, les commissions et primes, les prix et les commandes de stock sont exclus.

## 2. Preuve

Sur C11, le CA HT de référence est de **446 690 centimes**, soit **4 466,90 € HT**. Dans `reference-i3.csv`, Adem a consigné un second calcul par tableur à partir des CSV, avec âge révolu au 1er décembre 2026. La trace `L2:groq:openai/gpt-oss-20b:C11` rend **0 € HT**. Son SQL exige une naissance le 1er décembre 2001 exactement, ce qui exclut les autres dates admissibles du 2 décembre 2000 au 1er décembre 2001 inclus. North Mini Code rend aussi 0 pour une autre erreur de bornes. Sources : `c11.sql`, `reference-i3.csv`, `comparaison-modele-question.csv` et `rejeu-lot2.csv`.

## 3. Contrôle et incident

Le contrôleur de gestion prépare le tableau et s’assure que les contrôles d’exécution, de plausibilité et d’affichage sont passés. Un analyste distinct recalcule et compare le montant avant diffusion. Le directeur financier approuve la diffusion. Le contrôleur retient la réponse si un contrôle échoue, suspend l’usage affecté en cas d’écart confirmé et fait qualifier l’incident. Si un usage grave est touché ou si des données personnelles sont exposées, alerter la direction générale et le DPO le jour même. La direction générale autorise la reprise sur preuve d’un contrôle réussi.

## 4. Maturité de départ de la boutique (CM1, diapo 42)

| Sujet | Niveau estimé et fait du cas | Ce qui manque | Test de progrès |
|---|---|---|---|
| Responsabilités | Niveau 1. Dans le cas, personne n’est nommé responsable des tables. | Un propriétaire nommé par table, avec un suppléant et un circuit de correction. | Simuler une anomalie dans `orders`. Le propriétaire et son suppléant sont identifiables, et la prise en charge est consignée. |
| Définitions | Niveau 1. La définition métier est écrite nulle part dans la boutique. | Une définition approuvée qui précise le calcul, les données et la période. | Faire recalculer le même indicateur par deux personnes à partir de la définition et vérifier qu’elles obtiennent le même montant. |
| Contrôles | Niveau 1. C’est un vendeur partenaire qui a signalé sa commission erronée. | Un recoupement indépendant avant communication ou paiement et un suivi des causes d’écart. | Injecter un montant de commission erroné dans un test du circuit métier. Vérifier son blocage avant communication et paiement, et consigner la cause. |

## 5. Actions pour l’encadrement 2

| Ordre | Responsable | Livrable | Critère d’acceptation | Charge estimée | Dépendance |
|---|---|---|---|---|---|
| 1 | Jacky | Rapport de qualité des champs de ventes sur base et variante | Chaque règle rend un nombre d’écarts reproductible et nomme l’action si le seuil est franchi | 1 h 30 | Dictionnaire, kit et variante |
| 2 | Noé | Recette des contrôles avant diffusion | Les cas autorisés de recette passent, une valeur fausse et une demande hors périmètre sont bloquées avec preuve et délai | 2 h | Action 1 et compte rendu du passage P4 indépendant |
| 3 | Antoine, avec Adem | Décision révisée et fiche d’incident testée | La fiche d’incident contient blocage, alerte, preuve de correction et décision de reprise par la fonction compétente | 1 h 30 | Action 2, validation des règles par l’équipe |

## 6. Capacité de contrôle (CM3, diapo 18)

Hypothèse de pilote : 1 tableau par semaine et 10 chiffres à recouper. L’analyste chargé du recoupement indépendant dispose de 2 heures le lundi, avec 12 minutes par chiffre. Capacité : 120 ÷ 12 = **10 vérifications par semaine**. File en fin de créneau : max(0, 10 − 10) = **0**, avec une marge de zéro vérification. Si deux chiffres demandent chacun une reprise de 12 minutes, le besoin monte à 144 minutes. Il manque 24 minutes : réserver un second créneau ou reporter la diffusion. Le temps d’approbation du directeur financier s’ajoute à ces deux heures. Les chiffres sont des hypothèses à chronométrer sur le pilote.

## 7. Contributions, IA et revue

- Antoine : périmètre, propriétaires, règle et contrôle du compte rendu. Jacky : données, preuve C11, revue du registre et passage P4. Noé : taux, scénarios, calcul de capacité. Adem : risques, niveaux d’escalade, maturité, actions et tenue de la déclaration IA. Kaïs : limites des modèles, journal de versions, mise en commun et assemblage. La répartition prévue et les travaux assistés documentés figurent dans `contributions.csv`.
- Les usages Codex documentés figurent dans `declaration-ia.csv`. Les vérifications humaines et l’identification des déclarants restent à compléter par les intéressés. Les usages du 25 novembre et les identifiants des déclarants restent à documenter à partir des relevés individuels.
- Références en écart : aucun écart signalé par les seconds calculs consignés dans les 20 lignes de `reference-i3.csv`. Retour enseignant sur P2 à confirmer. Les écarts des modèles restent dans le fichier de comparaison.
- Questions à l’enseignant : quel identifiant BDML2-E… correspond à Ctrl+Trust ? Quelle fonction de la boutique possède le référentiel clients ? Quel délai de revue retenir quand une demande dépasse la capacité du lundi ?

### Mise en commun préparée pour Kaïs

Usage ouvert proposé : suivi interne du CA HT par période et produits. Chiffre faux : 0 € sur C11 contre 4 466,90 € HT, cellule citée au point 2. Responsable : le directeur financier approuve la diffusion. Règle appliquée sur E2 : bloquer les chiffres divergents et recalculer indépendamment. Limite : vingt cas sur une base fictive et des traces d’une seule journée. Une simulation P4 a été faite avec Codex sur E2 et E7 et a donné lieu à deux précisions en v1.1. Le passage par un membre indépendant, la revue croisée et la présentation à l’enseignant restent à attester. `equipe.csv` contient Ctrl+Trust dans la colonne `equipe` ; le numéro officiel est à confirmer avant correction.
