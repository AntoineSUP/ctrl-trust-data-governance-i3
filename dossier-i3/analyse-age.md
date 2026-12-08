# Focus : les questions sur l'âge

**Équipe** Ctrl+Trust (BDML2) · **Version** v1 · **Date** 8 décembre 2026
Analyse transversale des jalons 1 et 2, préparée avec l'assistant Claude à partir des fichiers du dossier. Sources : `rejeu-lot2.csv`, `comptes-par-groupe.csv`, `comparaison-modele-question.csv`, `reference-i3.csv`, `kit-i3/data/boutique.sqlite`, `kit-i3/protocole-analyse-traces.md`. Nature : traces historiques du 25/09/2026 rejouées sur des données synthétiques.

**En une phrase.** Les modèles ne se trompent presque jamais sur une période ou une liste de produits ; ils se trompent souvent sur l'âge, parce qu'« avoir exactement 25 ans » demande de traduire une notion en un intervalle de dates de naissance. Ces erreurs sont silencieuses, plausibles et parfois partagées par plusieurs modèles.

---

## 1. Ce que veut dire « exactement 25 ans »

Convention du protocole (section 4, règles 5 et 6) : l'âge est l'**âge révolu**. Né le B, un client a 25 ans le jour D quand son 25e anniversaire tombe au plus tard le jour D et son 26e après D. On le calcule sur le mois et le jour, jamais sur la seule différence des années. Sauf mention « au moment de la commande », l'âge se calcule à la date de référence de la question.

Traduit en SQL, c'est un **intervalle de dates de naissance**, pas une date :

```sql
WHERE date(c.birth_date, '+25 years') <= :reference   -- 25e anniversaire passé
  AND date(c.birth_date, '+26 years') >  :reference   -- 26e anniversaire pas encore passé
```

| Date de référence | Question | Naissances retenues (bornes incluses) |
|---|---|---|
| 24/09/2026 | C08 | du 25/09/2000 au 24/09/2001 |
| 25/09/2026 | C02, C15, C16, C17, C19 | du 26/09/2000 au 25/09/2001 |
| 26/09/2026 | C09 | du 27/09/2000 au 26/09/2001 |
| 01/12/2026 | C11 | du 02/12/2000 au 01/12/2001 |
| Date de chaque commande | C10, C18 | un intervalle différent pour chaque commande |

## 2. Le piège que le kit tend : des clients à un jour près

Le kit place des clients exactement sur les frontières. Les dates de référence de C08, C02 et C09 ne diffèrent que d'un jour. Une borne décalée d'un jour change donc la liste des clients, et le chiffre.

| Client | Naissance | 25 ans le 24/09 ? (C08) | le 25/09 ? (C02) | le 26/09 ? (C09) | le 01/12 ? (C11) |
|---|---|:-:|:-:|:-:|:-:|
| C004 | 25/09/2000 | oui | non (26 ans ce jour-là) | non | non |
| C005 | 26/09/2000 | oui | oui | non | non |
| C007 | 30/11/2000 | oui | oui | oui | non |
| C009 | 10/03/2001 | oui | oui | oui | oui |
| C008 | 15/05/2001 | oui | oui | oui | oui |
| C002 | 24/09/2001 | oui (anniversaire ce jour-là) | oui | oui | oui |
| C001 | 25/09/2001 | non (24 ans) | oui (anniversaire ce jour-là) | oui | oui |
| C003 | 26/09/2001 | non | non | oui (anniversaire ce jour-là) | oui |
| C006 | 30/11/2001 | non | non | non | oui |
| **Total** | | **6 clients** | **6 clients** | **6 clients** | **6 clients** |

Sur 59 clients, chaque question d'âge porte sur **6 personnes seulement**. C'est aussi un problème d'accès (section 6).

## 3. Les résultats : l'âge concentre les erreurs

### 3.1 Les deux genres de questions, 14 modèles

| Genre de questions | Traces | Chiffres rendus | Justes | Faux | Sans réponse |
|---|---:|---:|---:|---:|---:|
| Sans condition d'âge (période, produits) | 140 | 109 | **109** | **0** | 31 |
| Avec une condition d'âge | 140 | 99 | **56** | **43** | 41 |

Quand un modèle rend un chiffre sur l'âge, il est faux 43 fois sur 99. Sur la période et les produits, jamais (0 sur 109). Le taux global sur vingt questions (165 justes sur 280) mélange les deux et ne décrit aucun usage (CM2 diapositive 27).

### 3.2 Question par question

| Question | Forme de l'âge | Référence (centimes) | Justes | Faux (chiffre rendu) | Sans chiffre |
|---|---|---:|---:|---:|---:|
| C02 | à une date | 590 320 | 5 | 6 | 3 |
| C08 | à une date | 605 580 | 6 | 4 | 4 |
| C09 | à une date | 487 980 | 5 | 2 | 7 |
| C10 | à la commande | 558 980 | 4 | 5 | 5 |
| C11 | à une date | 446 690 | 5 | 4 | 5 |
| C15 | date + période | 168 680 | 6 | 5 | 3 |
| C16 | date + produits | 376 740 | 9 | 2 | 3 |
| C17 | date + période + produits | 258 180 | 5 | 6 | 3 |
| C18 | à la commande + période | 62 480 | 7 | 2 | 5 |
| C19 | date + période + produit | 1 990 | 4 | 7 | 3 |
| **Total** | | | **56** | **43** | **41** |

Aucune question d'âge n'obtient plus de 9 réponses justes sur 14. C19, qui combine trois filtres, est la plus fautive : 7 faux.

### 3.3 Modèle par modèle, sur les 10 questions d'âge

| Modèle | Justes | Faux | Sans réponse | Questions fausses |
|---|---:|---:|---:|---|
| groq:openai/gpt-oss-120b (retenu) | **10** | **0** | 0 | — |
| openrouter:nvidia/nemotron-3-nano-omni-30b | 8 | 0 | 2 | — |
| groq:openai/gpt-oss-20b | 8 | 2 | 0 | C02, C11 |
| openrouter:inclusionai/ling-3.0-flash-sante | 8 | 2 | 0 | C18, C19 |
| openrouter:stealth/space-bunny-alpha | 7 | 3 | 0 | C08, C10, C19 |
| groq:qwen/qwen3.8-27b | 5 | 5 | 0 | C09, C10, C15, C17, C19 |
| openrouter:dots-studio/dots-3-note-preview | 5 | 4 | 1 | C02, C10, C17, C18 |
| openrouter:cohere/north-mini-code | 3 | 5 | 2 | C02, C08, C11, C17, C19 |
| openrouter:inclusionai/ling-3.0-flash-fin | 2 | 8 | 0 | C02, C08, C09, C10, C11, C15, C17, C19 |
| groq:allam-2-7b | 0 | 3 | 7 | (7 sans chiffre) |
| openrouter:poolside/laguna-s-2.1 | 0 | 3 | 7 | C02, C15, C16 |
| openrouter:poolside/laguna-xs-2.1 | 0 | 8 | 2 | C02, C08, C10, C11, C15, C16, C17, C19 |
| openrouter:nex-agi/nex-n2.5-mini et nex-n2.5-pro | 0 | 0 | 10 chacun | (fournisseur sans réponse) |

Sur la période et les produits, tous les modèles qui répondent ont 0 faux. Sur l'âge, seuls deux modèles n'ont aucun faux : gpt-oss-120b et nemotron, qui laisse 2 questions sans réponse.

## 4. Pourquoi ils se trompent : six façons de rater un âge

Analyse des 16 chiffres faux sur l'âge des cinq modèles comparés au jalon 1 (`comparaison-modele-question.csv`, colonne explication).

| Type d'erreur | Nombre | Exemple (trace) | Effet |
|---|---:|---|---|
| Intervalle de naissance mal borné : borne décalée, manquante, ou date exacte | 6 | C11, gpt-oss-20b : `birth_date = '2001-12-01'` ; C08, north-mini-code : borne au 24/09/2001 absente | Trop peu de clients (0 €) ou tous les moins de 26 ans |
| Différence d'années mal traitée | 4 | C02, dots : écart d'années de 25 avec anniversaire passé, sans le cas « écart de 26, 26e anniversaire pas encore passé » | Sous-compte les clients de 25 ans |
| Mois et jour comparés sans l'année | 3 | C19, north-mini-code : compare seulement mois et jour au 25 septembre | Mélange plusieurs âges, ou aucun client |
| Condition impossible : l'âge n'est pas calculé | 2 | C11, north-mini-code : naissance à la fois avant le 01/12/2026 et après le 01/12/2027 | 0 € |
| Mauvaise date de référence | 1 | C09, qwen : âge calculé à la date de chaque commande au lieu du 26/09/2026 | Chiffre d'une autre question |
| **Total** | **16** | | |

**Le cas « date exacte ».** Un modèle qui confond « avoir 25 ans le jour D » avec « être né le jour D, 25 ans plus tôt » ne retient que le client né ce jour-là. C'est ce qu'a fait inclusionai/ling-3.0-flash-fin :

| Question | Valeur rendue | Ce que c'est en réalité | Référence |
|---|---:|---|---:|
| C02 (25/09) | 135 000 | les achats du seul C001, né le 25/09/2001 | 590 320 |
| C08 (24/09) | 25 920 | les achats du seul C002, né le 24/09/2001 | 605 580 |
| C09 (26/09) | 47 900 | les achats du seul C003, né le 26/09/2001 | 487 980 |
| C11 (01/12) | 0 | personne n'est né le 01/12/2001 | 446 690 |

La même erreur produit un chiffre plausible trois fois, puis un zéro. Seul le zéro attire l'attention (situation S6).

## 5. Pourquoi c'est dangereux

| Constat | Preuve | Conséquence pour le contrôle |
|---|---|---|
| L'erreur est silencieuse : la requête s'exécute et rend un nombre | 43 faux sur 99 chiffres rendus, aucun message d'erreur | Le contrôle d'exécution ne suffit pas (CM2 diapositive 29) |
| L'erreur est plausible | 135 000, 25 920 ou 47 900 centimes ressemblent à des chiffres de ventes | Le contrôle de vraisemblance n'arrête que les erreurs grossières |
| Des modèles s'accordent sur une valeur fausse | C11 : 4 modèles sur 14 rendent 0 ; C19 : 3 modèles rendent 0 | Faire voter plusieurs modèles ne protège pas ; seule une référence indépendante tranche (CM3 diapositive 11) |
| Un zéro faux est resté affiché deux semaines | Situation S6, `fiche-incident.md` | Déclencheur « chiffre nul inattendu » ajouté à la règle v2 |
| Le contrôle « chiffre nul » seul a des faux positifs | C06 et C14 valent vraiment 0 (`recette-controles.md`) | Le contrôle doit comparer à la semaine précédente |

## 6. L'âge, c'est aussi une donnée personnelle et une donnée fragile

| Angle | Constat | Preuve |
|---|---|---|
| Donnée personnelle | Toute question d'âge lit `customers.birth_date`. Aucune finalité n'est écrite pour cette lecture. | `dictionnaire-donnees.csv` ; CM3 diapositive 11, condition 3 |
| Total sur trop peu de personnes | Chaque question d'âge porte sur 6 clients. En ajoutant « nés en novembre », il n'en reste qu'un : le total devient la liste de ses achats. | `requetes-acces-etape2.txt` (résultats 6 puis 1) ; CM2 diapositive 23 |
| Qualité de la donnée | Sur la seconde extraction, la date de C009 est écrite `10/03/2001`. SQLite ne calcule plus son âge, le client disparaît sans message, et C11 baisse de 613,30 € (446 690 → 385 360 centimes sur la copie). | `interpretation-etape1.md` ; règle Q05 |
| Contrat de données | Deux clients de la seconde extraction sont mineurs à leur inscription (C016, C017), contre le contrat S8. | `corrections.csv` K03, K04 |
| Usage marketing (S1) | Cibler les clients de 25 ans s'appuie sur le genre de questions le plus fautif et sur une donnée sans finalité écrite. | `registre-risques.csv` R06 |

## 7. Ce que nous décidons

**Les questions d'âge sont fermées pour tous les usages** (`perimetre-usage.md` rubriques 3 et 4 ; `fiche-decision.md` rubrique 2).

Conditions pour les rouvrir un jour, chacune avec sa vérification :

| Condition | Vérification | Responsable | Échéance |
|---|---|---|---|
| La finalité de la lecture de la date de naissance est écrite, ou l'assistant ne lit plus cette colonne | Dictionnaire relu par le DPO | Référent données | Avant toute question d'âge |
| Des références d'âge indépendantes, recalculées sur chaque extraction, couvrent les frontières (anniversaire la veille, le jour, le lendemain) | `reference-i3.csv` étendu, contrôlé par un second membre | Référent contrôle | Avant toute question d'âge |
| Assez de questions testées pour borner le taux d'erreur | Au moins 100 questions d'âge toutes justes (taux réel possible au plus 3 %, CM2 diapositive 31) | Référent contrôle | Avant toute question d'âge |
| L'assistant refuse tout total sur moins de 10 personnes | Recette : la requête « nés en novembre » est refusée | Référent données (l'équipe technique réalise) | Avant l'ouverture |
| Un contrôle « chiffre nul inattendu » compare à la semaine précédente | Recette : la trace C11 à 0 € est retenue, C06 et C14 passent | Référent contrôle | Avant l'ouverture |

## 8. Ce que ces chiffres ne prouvent pas

- **Dix questions d'âge seulement.** gpt-oss-120b a 10 justes sur 10, mais son taux d'erreur réel peut encore aller jusqu'à environ 26 % (1 − 0,05^(1/10), même calcul que CM2 diapositive 31). Ce résultat ne suffit pas à rouvrir l'âge.
- **Une seule journée de traces** (25/09/2026). Un changement de modèle ou de message peut tout changer (CM3 diapositive 13).
- **59 clients inventés**, dont les dates de naissance ont été placées sur les frontières pour l'exercice. La part d'erreurs réelle dépend de la répartition des naissances chez les 300 000 clients de la boutique.
