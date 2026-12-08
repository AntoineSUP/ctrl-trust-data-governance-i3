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

## Situations et retour — à remplir par Jacky seul

| Cas | Situation | Action et niveau | Destinataire et délai | Hésitation et passage concerné |
|---|---|---|---|---|
| E2 | Plusieurs modèles donnent des chiffres différents. | Niveau 1 : retenir tous les chiffres, ne rien diffuser et recalculer la référence indépendante. Vérifier les contrôles avant affichage ; soumettre le résultat contrôlé au directeur financier. Passer au niveau 2 si un écart avec la référence est confirmé. | Contrôleur de gestion, avec référent contrôle si nécessaire : dans l’heure et avant diffusion. Si niveau 2 confirmé : référent risques et éthique, utilisateurs, propriétaire des données et directeur financier le jour même. | « Configuration de réponse : un seul modèle » alors que E2 parle de plusieurs modèles : la règle n’explique pas comment cette situation apparaît dans cette configuration. « Passer au niveau 2 dès qu’un écart avec la référence est confirmé » ne précise pas si l’écart d’un modèle non retenu suffit ni quel usage suspendre lorsque la référence rejoint un des chiffres. |
| E7 | Usage à impact élevé, réponses concordantes. | Bloquer immédiatement l’usage hors périmètre et ne pas transmettre le chiffre IA, même concordant. Orienter la TVA vers le circuit comptable avec recalcul indépendant. Niveau 3 si cet usage grave a effectivement été touché ou si une exposition est suspectée ; niveau 1 si la demande a simplement été refusée avant tout usage. | Pour le niveau 3 : direction générale et DPO, avec directeur financier et référent risques et éthique, le jour même avec blocage immédiat. Pour une simple demande refusée au niveau 1 : contrôleur de gestion dans l’heure, avant toute diffusion ; circuit métier comptable pour le recalcul. | « Un refus de périmètre [déclenche] le niveau 1 » et « Un usage grave touché [...] déclenche directement le niveau 3 » : E7 ne dit pas si le chiffre concordant a déjà servi à la TVA ou s’il s’agit seulement d’une demande. La règle ne définit pas « touché » ni le destinataire et le délai précis de transmission au circuit métier. |

Date du passage : 2026-12-08

Observations de Jacky :

- E2 met en tension la configuration « un seul modèle » et le déclencheur « désaccord entre chiffres ». Il faut préciser si la règle couvre aussi un panel ou seulement un contrôle externe, et si un écart d’un modèle non retenu déclenche le niveau 2.
- E7 montre qu’un accord entre modèles ne lève jamais le refus de périmètre. Il faut définir à partir de quel fait un usage grave est « touché » pour distinguer le niveau 1 du niveau 3, puis désigner explicitement le circuit métier et son délai.
- Ces observations sont tirées uniquement de la règle et des deux situations fournies. Aucune validation par Jacky ou par l’équipe n’est attestée ici.

Date de consignation par Kaïs :
