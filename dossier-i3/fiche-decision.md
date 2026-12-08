# Fiche de décision de mise en service

Supports réalisés avec assistance IA (Claude et Codex).

Équipe : BDML2-E1 Ctrl+Trust
Version : v1, décision intermédiaire de l'encadrement 2 (jalon 2)
Date : 2026-12-08
Instance de décision (fictive) : direction générale de la boutique, sur proposition de l'équipe de gouvernance
Rédaction : rubriques 1 et 2 Antoine ; 3 et 4 Noé ; 5 Adem ; 6 et 7 Jacky ; recommandation Kaïs. Brouillon préparé avec l'assistant Claude, à relire par chaque auteur.

## 1. Décision

Cocher une option :

- [ ] Mise en service dans le périmètre défini
- [x] Mise en service restreinte, avec les conditions ci-dessous
- [ ] Report jusqu'à la levée des conditions ci-dessous

| Usage | Décision | Raison principale | Preuve |
|---|---|---|---|
| Tableau de bord interne du lundi (CA HT par période et par liste de produits) | **Mettre en service**, dans le périmètre écrit, après les conditions 1 à 3 | Seuil atteint : 10 justes, 0 faux, 0 sans réponse sur 10 questions sans condition d'âge ; une erreur coûte 50 € HT | `comptes-par-groupe-modele-retenu.csv` ; `couts-et-capacite.csv` |
| Commandes de stock (CA HT par produit et par période, responsable des achats) | **Restreindre** : chiffres d'ensemble seulement, contrôle de vraisemblance puis relecture de chaque chiffre avant commande ; ouverture après le pilote du tableau de bord | Seuil « aucun faux » atteint sur 10 questions, mais 10 questions laissent un taux réel possible jusqu'à environ 26 % ; la relecture vaut son prix (20 000 € d'erreurs contre 2 000 € de relecture) | `couts-et-capacite.csv` ; CM2 diapositive 31 |
| Commissions des partenaires | **Attendre** | Aucune colonne vendeur dans `orders`, aucune référence indépendante par partenaire ; relecture impossible en capacité (40 h pour 10 h) | `schema.sql` ; `couts-et-capacite.csv` |
| TVA et chiffres envoyés à la banque | **Exclure** comme source ; l'assistant peut seulement recouper un chiffre produit par la comptabilité | Aucun seuil ne suffit (CM2 diapositive 30) : redressement fiscal, prêt de 5 M€ | `perimetre-usage.md` rubrique 2 |
| Primes des vendeurs salariés | **Exclure** | Décision qui touche une personne, aucune donnée vendeur, droit de revue humaine (RGPD article 22, CM3 diapositive 11) | `perimetre-usage.md` rubrique 4 |

Recommandation en deux phrases : Nous recommandons d'ouvrir l'assistant au seul contrôleur de gestion, pour le chiffre d'affaires HT par période et par liste de produits du tableau de bord du lundi, dès que la personne qui arrête l'usage est nommée, que les références sont recalculées sur chaque nouvelle extraction et que le compte de l'assistant ne lit plus les données clients. Les questions d'âge, les commissions, la TVA, la banque et les primes restent fermées ; les commandes de stock s'ouvriront ensuite, avec un contrôle de vraisemblance et une relecture avant chaque commande.

## 2. Périmètre retenu

Les quatre leviers du cours 3 (diapositive 10).

| Élément | Retenu | Exclu |
|---|---|---|
| Utilisateurs | Le contrôleur de gestion ; relecture par le directeur financier ; analystes pour le contrôle indépendant | Toutes les autres équipes pour l'instant (marketing, partenaires, service client, stagiaires) ; le responsable des achats après le pilote seulement |
| Familles de questions | CA HT par période (C01, C04-C07, C20) et par liste de produits (C03, C12-C14) | Toute question avec une condition d'âge (43 faux sur 99 chiffres rendus, tous modèles) ; marge ; commissions ; totaux sur moins de 10 personnes |
| Usages des réponses | Tableau de bord interne du lundi : décider s'il faut signaler une baisse d'activité | TVA, banque, commissions, primes, campagnes ciblées par âge, tout usage fiscal, comptable ou déclaratif |
| Données | `orders` (date, product_id, quantity_product) et `product` (price), via une vue agrégée en lecture seule | Table `customers`, `orders.customer_id`, date de naissance ; lignes en quarantaine de la seconde extraction |

## 3. Conditions

Les quatre conditions à remplir avant d'ouvrir (CM3 diapositive 11) : (1) une personne nommée peut arrêter → condition 1 ; (2) les références sont contrôlées par d'autres que ceux qui ont construit l'assistant → condition 2 ; (3) chaque donnée personnelle a une finalité écrite → condition 3 (l'usage ouvert n'en lit aucune) ; (4) une personne peut revoir une décision qui touche une personne → sans objet pour le tableau de bord, qui ne décide pour aucune personne ; c'est pourquoi les primes sont exclues.

| Condition | Vérification | Responsable | Échéance |
|---|---|---|---|
| 1. Le référent contrôle est nommé comme fonction qui suspend l'usage, avec le contrôleur de gestion pour suppléant, et la direction pour la reprise | Matrice approuvée (`responsabilites.csv`, ligne « Décider d'une restriction ou d'un arrêt ») et politique v2 signées ; un exercice de suspension chronométré en moins d'une heure | Responsable de gouvernance | Avant l'ouverture |
| 2. Chaque question ouverte a une référence indépendante, recalculée et contrôlée par une autre personne à chaque nouvelle extraction | `reference-i3.csv` (colonnes `controle_par` et extraction) ; rejeu sur la copie corrigée avec 0 écart non expliqué (`interpretation-etape1.md`) | Référent contrôle | Avant l'ouverture, puis à chaque extraction |
| 3. Le compte de l'assistant ne lit ni `customers` ni `orders.customer_id`, et refuse tout total sur moins de 10 personnes | Test de recette : la requête S2 est refusée et journalisée ; une requête sur `customers` échoue avec le compte de l'assistant ; dictionnaire relu par le DPO | Référent données (l'équipe technique réalise) | Avant l'ouverture |
| 4. Les quatre contrôles avant affichage tournent, dont le contrôle de chiffre nul ou d'écart de plus de 20 % | Test : la trace `L2:groq:openai/gpt-oss-20b:C11` (0 €) est retenue, pas affichée | Référent contrôle (l'équipe technique réalise) | Avant l'ouverture |
| 5. Le contrôleur de gestion sait ce que le chiffre contient | Explication testée auprès de deux lecteurs, trois réponses justes sur trois (`test-explication.md`) | Référent risques et éthique | Deux semaines après l'ouverture |

## 4. Preuves

| Affirmation du dossier | Preuve (fichier, requête, trace, source datée) | Nature (synthétique, historique, proposition) |
|---|---|---|
| Sur les questions ouvertes, le modèle retenu atteint le seuil : 10 justes, 0 faux, 0 sans réponse sur 10 | `comptes-par-groupe-modele-retenu.csv` ; `rejeu-lot2.csv` | Trace historique du 25 septembre 2026, rejouée sur données synthétiques |
| Les questions d'âge restent fermées : tous modèles, 56 justes, 43 faux et 41 sans réponse sur 140 traces ; C11 rendu à 0 par 4 modèles contre 446 690 centimes | `comptes-par-groupe.csv` ; `rejeu-lot2.csv` (C11) ; `reference-i3.csv` | Trace historique du 25 septembre 2026 |
| Une nouvelle extraction peut fausser des chiffres justes : 12 règles sur 17 en écart, justes passées de 165 à 45 sur 280 traces | `regles-qualite.csv` ; `bilan-variante.txt` ; `bilan-lot2.json` | Données synthétiques (seconde extraction du kit) |
| Deux analystes vérifient 50 réponses par jour pour 400 questions | `plan-de-controle.csv` ; CM2 diapositive 33 | Hypothèse du cours 2, calcul d'Antoine |

## 5. Limites et risques résiduels acceptés

| Limite ou risque | Raison de l'accepter | Mesure de suivi |
|---|---|---|
| Vingt questions seulement, dix par genre : 10 justes sur 10 laissent un taux d'erreur réel possible jusqu'à environ 26 % | Usage restreint, erreur corrigeable la semaine suivante (50 € HT) | Questions étalons rejouées chaque semaine ; carottage ; passer à 100 questions avant tout élargissement (CM2 diapositive 31) |
| Données inventées et petit extrait (59 clients, une boutique fictive) | Le projet simplifie le réel ; les décisions portent sur l'entreprise réelle (40 M€ de CA HT) | Recette sur une extraction réelle anonymisée avant l'ouverture |
| Coûts et capacité sont des hypothèses du cours 3 | Ordres de grandeur suffisants pour comparer relire ou ne pas relire | Chronométrer les vérifications pendant le pilote |
| Réponses des modèles d'une seule journée (25/09/2026) ; un modèle peut changer sans préavis | Les traces sont la seule preuve disponible | Révision à chaque changement de modèle ; risque R05 |
| Lignes en quarantaine non tranchées (356,40 € HT, plus la commande O0058 au prix inconnu) | La boutique n'a pas encore répondu | Le propriétaire des données de ventes décide avant le tableau du 14/12/2026 (hypothèse d'échéance) |

## 6. Responsabilités

La colonne « Rôle » se lit « Responsabilité ».

| Rôle | Fonction qui l'exerce | Décision qu'il peut prendre |
|---|---|---|
| Responsable du service | Le contrôleur de gestion (DAF) ; le directeur financier approuve l'usage d'un chiffre | Utiliser ou non un chiffre dans le tableau ; le directeur financier approuve la diffusion et le choix d'un modèle |
| Contrôle indépendant | Le référent contrôle, avec les analystes (qui n'ont pas produit le chiffre) | Refuser un chiffre ; suspendre l'usage sans attendre la direction |
| Escalade et incident | Le référent risques et éthique pilote ; la direction générale et le DPO au niveau 3 | Qualifier l'incident ; la direction décide de la restriction durable, de l'arrêt et de la reprise |
| Données | Le propriétaire des données de ventes (directeur commercial) ; le référent données propose | Approuver une correction ou une quarantaine ; accorder les droits d'accès |

Lignes de la matrice relues, cohérentes avec cette rubrique : « Accepter une réponse de l'assistant pour un usage donné » (contrôleur de gestion réalise, directeur financier approuve) ; « Choisir ou remplacer un modèle » (équipe technique réalise, directeur financier approuve) ; « Modifier le message envoyé au modèle ou les conventions » (équipe technique réalise, référent contrôle approuve, DPO consulté).

## 7. Révision

Date de révision : **lundi 8 mars 2027** (trois mois après la décision), ou plus tôt sur l'un des déclencheurs.

| Déclencheur de révision | Qui la lance | Délai |
|---|---|---|
| Changement de modèle, de fournisseur ou de message | Référent contrôle | Avant la mise en production du changement : rejeu des questions étalons |
| Nouvelle extraction de la base (vu à l'étape 1 : 12 règles en écart) | Référent données | Avant toute publication calculée sur cette extraction : règles de qualité, corrections approuvées, références recalculées |
| Nouvel usage ou nouvelle famille de questions | Responsable de gouvernance | Nouvelle décision avant l'ouverture, avec de nouvelles références |
| Incident ou accord erroné constaté | Référent risques et éthique | L'usage reste suspendu jusqu'à un contrôle réussi et la décision écrite de la direction |
| Échéance périodique | Responsable de gouvernance | Tous les trois mois : résultats, incidents, charge de relecture |
