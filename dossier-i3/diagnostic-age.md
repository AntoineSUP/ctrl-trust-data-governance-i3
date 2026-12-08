# Diagnostic ligne à ligne des erreurs d'âge

**Équipe** Ctrl+Trust (BDML2) · **Version** v1 · **Date** 8 décembre 2026
Script et première exécution préparés avec l'assistant Claude ; vérification à l'œil par l'équipe dans `verification-age.csv` (colonnes `verdict_humain`, `cause_humaine`, `verifie_par`).

Fichiers : `diagnostic-age.py` (script), `verification-age.csv` (99 lignes à vérifier), `diagnostic-age.txt` (bilan). Commande, depuis `dossier-i3` :

```
python3 diagnostic-age.py --rejeu rejeu-lot2.csv --base ../kit-i3/data/boutique.sqlite --sortie verification-age.csv > diagnostic-age.txt
```

## Question posée

Les erreurs sur l'âge viennent-elles d'un problème d'intervalle de dates, qu'une règle fixe corrigerait ? Ou les modèles se trompent-ils aussi ailleurs (période, produits) ?

## Méthode

1. **Les traces étudiées.** Les 99 traces d'âge du lot 2 qui rendent un chiffre (56 justes, 43 faux), tirées de `rejeu-lot2.csv`. Aucun modèle n'est relancé.
2. **Les lignes retenues par chaque requête.** On exécute la requête du modèle sur chacune des 400 lignes de commande prise seule : on sait ainsi exactement quelles lignes elle compte.
3. **La comparaison.** On compare ces lignes à celles attendues par les conventions du protocole : âge révolu, date de référence, période, produits. Chaque ligne en trop ou manquante reçoit une cause, avec l'âge réel du client.
4. **L'isolement des filtres de période et de produits.** On rejoue la requête en donnant à chaque client un âge de 25 ans sans ambiguïté. Six dates de naissance sont essayées, de l'anniversaire du jour même à la veille du 26e. Si le modèle retient alors exactement les bonnes lignes, ses filtres de période et de produits sont justes, et seule sa traduction de l'âge est fausse.

Contrôle de la méthode : **les 56 réponses justes ne montrent aucun écart, ligne à ligne.**

## Résultat principal

| Sur les 43 réponses fausses | Nombre |
|---|---:|
| Période et produits justes, **seul le filtre d'âge est faux** | **31** |
| Filtre d'âge jamais vrai : aucun client, ou presque, n'est retenu (période et produits non vérifiables, mais le défaut est dans l'âge) | **10** |
| Erreur d'âge et erreur de produit ou de période (allam-2-7b, C17 et C19) | 2 |

**41 erreurs sur 43 viennent uniquement de la traduction de l'âge.** Les modèles savent filtrer une période et une liste de produits. Ils ratent l'intervalle de naissance.

## Les quatre façons de rater l'intervalle

| Type | Erreurs | Ce que fait la requête | Exemples (trace) |
|---|---:|---|---|
| D. Intervalle trop étroit | 20 | Oublie des clients de 25 ans : borne décalée de quelques jours ou mois, ou date de naissance exacte au lieu d'un intervalle | C11 gpt-oss-20b (`birth_date = '2001-12-01'`) ; C02 gpt-oss-20b (début au 01/10/2000 au lieu du 26/09/2000) ; C02, C17, C18 dots |
| A. Condition jamais vraie | 10 | Ne retient aucun client : condition impossible, ou date exacte où personne n'est né | C11 north-mini-code (naissance avant le 01/12/2026 et après le 01/12/2027) ; C11 ling-flash-fin ; C09, C15 qwen |
| C. Borne manquante ou âge non contrôlé | 8 | Inclut des clients de tous âges, de 19 à 68 ans | C08 et C17 north-mini-code (tous les moins de 26 ans) ; C19 qwen ; C10 dots |
| B. Borne décalée d'un an | 5 | Inclut des clients de 24 ou de 26 ans | C17 qwen ; C15, C17, C19 allam ; C19 north-mini-code |

Dix requêtes cherchent une date de naissance exacte (`birth_date = …`) : c'est la confusion entre « avoir 25 ans le jour D » et « être né le jour D, 25 ans plus tôt ».

## Conclusion : oui, une règle de lecture fixe corrige le problème de fond

Le problème est un problème d'intervalle. **On peut donc retirer au modèle le calcul de l'âge.**

| Option | Ce qui change | Ce qu'elle corrige | Limite |
|---|---|---|---|
| 1. Écrire le fragment SQL exact dans le message envoyé au modèle | Le message donne `date(birth_date, '+25 years') <= D AND date(birth_date, '+26 years') > D` au lieu d'une définition en mots | Les erreurs d'interprétation de la définition | La définition en mots figurait déjà dans le message (protocole, section 7) et 43 chiffres sont faux : le modèle peut encore mal recopier |
| 2. **Gabarit fixe (recommandé)** | Le modèle ne fait que repérer les paramètres : âge N, date D ou « à la commande », période, produits. Le programme construit la requête avec l'intervalle canonique. | Les 41 erreurs d'âge de ce test, si les paramètres sont bien repérés | Hypothèse à tester : il faut mesurer la justesse du repérage des paramètres sur de nouvelles questions |
| 3. Afficher ce qu'on délivre | La réponse affiche l'intervalle et l'effectif : « clients ayant 25 ans révolus au 01/12/2026, nés du 02/12/2000 au 01/12/2001 : 6 clients » | Rend une erreur visible au lecteur : un intervalle faux ou un effectif nul se voient | Ne corrige rien seul ; c'est un contrôle d'affichage (CM2 diapositive 29) |

Recommandation : **options 2 et 3 ensemble.** Le programme calcule l'âge et la réponse affiche l'intervalle de naissance avec l'effectif.

## Ce que cette correction ne règle pas

- **Le total sur trop peu de personnes.** Dans le kit, chaque question d'âge porte sur 6 clients, sous notre seuil de 10 personnes : l'assistant la refuserait même avec un âge juste. Dans la boutique réelle (300 000 clients), une classe d'âge est bien plus nombreuse ; le seuil reste nécessaire pour les croisements (âge + mois + produit).
- **La finalité de la date de naissance.** La lecture de `birth_date` doit avoir une finalité écrite, sur avis du DPO (CM3 diapositive 11). Sans elle, l'âge reste fermé, même calculé juste.
- **La donnée elle-même.** Une date mal formée (C009, `10/03/2001`, sur la seconde extraction) fait disparaître un client quelle que soit la règle. La règle de qualité Q05 doit passer avant tout calcul.
- **La preuve.** Ce n'est pas une règle statistique : c'est une règle de calcul fixe. La statistique sert à dire combien de questions tester pour la valider : 100 questions toutes justes bornent le taux d'erreur réel à 3 % (CM2 diapositive 31).

## Vérification à l'œil (équipe)

Dans `verification-age.csv`, une ligne par trace. Pour chaque ligne :

1. Lire `date_reference` et retrouver l'intervalle de naissance juste (tableau de la section 1 de `analyse-age.md`).
2. Lire `condition_age_lue_dans_le_sql` : la requête retient-elle bien cet intervalle, ni plus, ni moins ?
3. Comparer avec `diagnostic_automatique` et `clients_concernes`, puis écrire `verdict_humain` (d'accord ou pas d'accord), `cause_humaine` (en une phrase) et `verifie_par`.

Priorité : les 43 lignes `faux`, puis 10 lignes `juste` tirées au hasard, comme contrôle.
