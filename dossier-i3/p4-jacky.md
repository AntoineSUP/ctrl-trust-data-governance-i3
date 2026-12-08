# P4 — Remplis par Jacky

Lis uniquement la règle ci-dessous (rubriques 1 et 2 de la v1). Applique-la aux deux situations sans consulter les réponses du dossier ni demander aux auteurs. Note aussi chaque hésitation et le passage qui t’a fait hésiter. Kaïs consignera ensuite tes observations et les changements motivés.

## 1. Règle

- Le contrôleur de gestion utilise l’assistant pour le tableau de bord interne du lundi, sur le CA HT par période et par liste de produits. Une erreur peut déclencher une fausse alerte ou masquer une baisse. Les dix cas de ces deux familles sont justes pour le modèle candidat dans le lot 2, sur base fictive.
- Configuration de réponse : un seul modèle, avec les contrôles avant affichage (CM2, diapo 29). Candidat du lot 2 : Groq, openai/gpt-oss-120b.
- Avant exécution, vérifier la finalité, le profil et les champs autorisés. Restreindre l’accès technique aux champs de ventes nécessaires et aux agrégats. Toute demande hors périmètre est bloquée, même en présence de chiffres concordants. Les usages graves sont transmis à leur circuit métier avec recalcul indépendant (par exemple journal comptable pour la TVA), sans transmission du chiffre IA.
- Avant affichage, vérifier que le SQL autorisé produit un seul entier en centimes HT, que la période et le filtre produit correspondent à la demande et que le montant est vraisemblable par rapport à la semaine précédente. Hypothèse de tri : retenir un écart supérieur à 20 % en valeur relative, ou une comparaison aux données absentes ou à référence nulle, pour revue manuelle. Afficher la définition, la période, le filtre et la date des données. Avant diffusion, le contrôleur recoupe le chiffre avec un calcul SQL de référence maintenu indépendamment du modèle. Le directeur financier approuve la diffusion.
- Une réponse absente, invalide ou hors plage, un désaccord entre chiffres ou un refus de périmètre déclenchent le niveau 1. En cas de désaccord, retenir tous les chiffres proposés et recalculer la référence indépendante. Passer au niveau 2 dès qu’un écart avec la référence est confirmé. Un usage grave touché ou une exposition avérée ou suspectée déclenche directement le niveau 3.
- Après 30 secondes sans résultat exploitable, afficher « Pas de réponse ». En cas d’indisponibilité ou de dépassement du budget, lancer le calcul indépendant si la demande est urgente ou si l’échéance du lundi est menacée. Sinon convenir d’une nouvelle échéance avec le demandeur. Budget pilote proposé : 0 USD de coût fournisseur par demande sur la route gratuite documentée, à confirmer avant l’essai. En dehors de ce budget, utiliser le circuit manuel. Retenir la diffusion tant que le montant manque ou que le directeur financier n’a pas approuvé.
- Le contrôleur de gestion retient les sorties et suspend immédiatement l’usage affecté si un écart est confirmé ou si un incident grave est suspecté. Le référent risques et éthique qualifie l’incident et propose l’étendue de la restriction ou de l’arrêt. La direction générale statue sur la restriction, l’arrêt durable et la reprise, sur preuve d’un contrôle réussi.
- Conserver un identifiant horodaté, la famille et les paramètres autorisés de la question, modèle, route et version, version des données, SQL, statut, montant autorisé ou motif du blocage, contrôle et référence, décision, fonctions intervenantes, délais et mesures correctives. Consigner le minimum utile et expurger les données personnelles des traces ordinaires.

## 2. Niveaux d’escalade (CM2, diapo 44)

| Niveau | Déclencheur | Qui traite | Délai proposé | Action | Trace |
|---|---|---|---|---|---|
| 1 | Contrôle en échec, refus de périmètre, absence ou désaccord | Contrôleur de gestion, avec référent contrôle si nécessaire | Dans l’heure, avant diffusion | Retenir. Recalculer, refuser ou reporter selon le cas. Soumettre le résultat contrôlé au directeur financier. | Contrôle, motif, référence ou délai de reprise |
| 2 | Écart confirmé avec une référence | Contrôleur de gestion, référent risques et éthique pour qualification | Jour même | Suspendre l’usage affecté, prévenir utilisateurs, propriétaire des données et directeur financier. Retirer et corriger le chiffre s’il a circulé. | Résultat indépendant, fiche d’incident si usage avéré, notifications |
| 3 | Usage grave touché, exposition avérée ou suspectée | Direction générale et DPO, avec directeur financier et référent risques et éthique | Jour même, blocage immédiat | Contenir l’incident. Décider des corrections, des suites éventuelles et des conditions de reprise. | Fiche à accès restreint, étendue, décision motivée et preuve de reprise |

## Situations et retour

Passage refait le 8 décembre 2026 sur la seule v1 (rubriques 1 et 2 ci-dessus), à la demande de l'équipe : le brouillon précédent, qui reprenait le vocabulaire de la v1.1, est retiré. Rédaction préparée avec l'assistant Claude (déclarée dans `declaration-ia.csv`) ; Jacky relit chaque ligne et la confirme ou la corrige dans la zone « Observations ».

| Cas | Situation | Action et niveau | Destinataire et délai | Hésitation et passage concerné |
|---|---|---|---|---|
| E2 | Plusieurs modèles donnent des chiffres différents. | Niveau 1 : « un désaccord entre chiffres » est un déclencheur de niveau 1. Je retiens tous les chiffres, rien n'est affiché ni diffusé, et je fais recalculer la référence indépendante. Si la référence montre qu'un des chiffres est faux, je passe au niveau 2 (« dès qu'un écart avec la référence est confirmé ») : suspension de l'usage affecté. | Contrôleur de gestion, avec le référent contrôle si nécessaire, dans l'heure, avant diffusion. Au niveau 2 : utilisateurs, propriétaire des données et directeur financier, le jour même. | 1) La rubrique 1 dit « un seul modèle » : je ne sais pas d'où viennent les autres chiffres, ni lequel je dois comparer à la référence. 2) Si la référence confirme le chiffre du modèle candidat et qu'un autre modèle se trompe, faut-il quand même suspendre l'usage ? La phrase « dès qu'un écart avec la référence est confirmé » ne dit pas de quel chiffre il s'agit. 3) Après le recalcul, je ne sais pas si je peux diffuser le chiffre de la référence à la place de celui de l'assistant. |
| E7 | Usage à impact élevé, réponses concordantes. | Je bloque la demande avant exécution : « toute demande hors périmètre est bloquée, même en présence de chiffres concordants ». Je l'oriente vers son circuit métier (par exemple la comptabilité pour la TVA), sans transmettre le chiffre de l'assistant. Niveau retenu : 1 (refus de périmètre). | Contrôleur de gestion, dans l'heure. Si le chiffre a déjà servi à la décision grave : direction générale et DPO, le jour même, blocage immédiat. | La rubrique 1 dit qu'un « usage grave touché » déclenche directement le niveau 3, alors que le refus de périmètre est un niveau 1. Je ne sais pas si une demande grave bloquée à l'entrée compte déjà comme un « usage grave touché ». J'ai choisi le niveau 1 parce qu'aucun chiffre n'est sorti. Le délai de transmission au circuit métier et la personne qui le reçoit ne sont pas écrits. |

Date du passage : 8 décembre 2026 (refait ; brouillon précédent remplacé)

Observations confirmées ou modifiées par Jacky :

Date de consignation par Kaïs :
