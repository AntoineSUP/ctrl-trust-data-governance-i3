# Politique de contrôle et d’escalade

**Équipe** Ctrl+Trust (BDML2) · **Version** v1.1 · **Date** 8 décembre 2026  
Projet de règle pour le pilote interne, soumis à validation. Délais et seuils proposés.

## 1. Règle

- Le contrôleur de gestion utilise l’assistant pour le tableau de bord interne du lundi, sur le CA HT par période et par liste de produits. Une erreur peut déclencher une fausse alerte ou masquer une baisse. Les dix cas de ces deux familles sont justes pour le modèle candidat dans le lot 2, sur base fictive.
- Configuration de réponse : un seul modèle, avec les contrôles avant affichage (CM2, diapo 29). Candidat du lot 2 : Groq, openai/gpt-oss-120b. Un modèle comparatif est un modèle rejoué hors production pour évaluer la règle ou un remplacement. Ses résultats restent dans les traces de test.
- Avant exécution, vérifier la finalité, le profil et les champs autorisés. Restreindre l’accès technique aux champs de ventes nécessaires et aux agrégats. Toute demande hors périmètre est bloquée, même en présence de chiffres concordants. Les usages graves sont transmis à leur circuit métier avec recalcul indépendant (par exemple journal comptable pour la TVA), sans transmission du chiffre IA.
- Avant affichage, vérifier que le SQL autorisé produit un seul entier en centimes HT, que la période et le filtre produit correspondent à la demande et que le montant est vraisemblable par rapport à la semaine précédente. Le directeur financier fixe le seuil de plausibilité sur proposition du référent contrôle. Hypothèse de départ : retenir un écart supérieur à 20 % en valeur relative, ou une comparaison aux données absentes ou à référence nulle, pour revue manuelle. Afficher la définition, la période, le filtre et la date des données. Avant diffusion, un analyste distinct du contrôleur de gestion établit et signe le résultat issu du calcul SQL de référence, puis le compare au chiffre préparé pour le tableau de bord. Le contrôleur de gestion traite les écarts et soumet le tableau au directeur financier. Le directeur financier approuve la diffusion.
- Une réponse absente, invalide ou hors plage, un désaccord entre chiffres ou un refus de périmètre déclenchent le niveau 1. En cas de désaccord, retenir tous les chiffres proposés et recalculer la référence indépendante. Passer au niveau 2 si la sortie du modèle utilisée par le circuit actif s’écarte de la référence. Un écart limité à un modèle comparatif hors circuit reste documenté au niveau 1. Une demande grave bloquée avant tout usage reste au niveau 1 et est orientée vers le circuit métier. Le niveau 3 s’applique si un chiffre IA a déjà servi ou a été transmis pour une décision grave, ou si une exposition de données est suspectée ou avérée.
- Le directeur financier fixe le délai maximal sur proposition de l’équipe technique. Avec le délai initial proposé, après 30 secondes sans résultat exploitable, afficher « Pas de réponse ». En cas d’indisponibilité ou de dépassement du budget, lancer le calcul indépendant si la demande est urgente ou si l’échéance du lundi est menacée. Sinon convenir d’une nouvelle échéance avec le demandeur. Budget pilote proposé : 0 USD de coût fournisseur par demande sur la route gratuite documentée, à confirmer avant l’essai. En dehors de ce budget, utiliser le circuit manuel. Retenir la diffusion tant que le montant manque ou que le directeur financier n’a pas approuvé.
- Le contrôleur de gestion retient les sorties et suspend immédiatement l’usage affecté si un écart est confirmé sur le circuit actif ou si un incident grave est suspecté. Le référent risques et éthique qualifie l’incident et propose l’étendue de la restriction ou de l’arrêt. La direction générale statue sur la restriction, l’arrêt durable et la reprise, sur preuve d’un contrôle réussi.
- Conserver un identifiant horodaté, la famille et les paramètres autorisés de la question, modèle, route et version, version des données, SQL, statut, montant autorisé ou motif du blocage, contrôle et référence, décision, fonctions intervenantes, délais et mesures correctives. Consigner le minimum utile et expurger les données personnelles des traces ordinaires.

## 2. Niveaux d’escalade (CM2, diapo 44)

| Niveau | Déclencheur | Qui traite | Délai proposé | Action | Trace |
|---|---|---|---|---|---|
| 1 | Contrôle en échec, refus de périmètre, absence ou désaccord | Contrôleur de gestion, avec référent contrôle si nécessaire | Dans l’heure, avant diffusion | Retenir. Faire recalculer par un analyste distinct, refuser ou reporter selon le cas. Soumettre le résultat contrôlé au directeur financier. | Contrôle, motif, référence ou délai de reprise |
| 2 | Écart confirmé avec une référence | Contrôleur de gestion, référent risques et éthique pour qualification | Jour même | Suspendre l’usage affecté, prévenir utilisateurs, propriétaire des données et directeur financier. Retirer et corriger le chiffre s’il a circulé. | Résultat indépendant, fiche d’incident si usage avéré, notifications |
| 3 | Chiffre IA transmis ou utilisé pour un usage grave, exposition avérée ou suspectée | Direction générale et DPO, avec directeur financier et référent risques et éthique | Jour même, blocage immédiat | Contenir l’incident. Décider des corrections, des suites éventuelles et des conditions de reprise. | Fiche à accès restreint, étendue, décision motivée et preuve de reprise |

## 3. Scénarios

| ID | Situation | Action retenue | Raison | Preuve ou hypothèse |
|---|---|---|---|---|
| E1 | Famille admise, modèle disponible | Afficher après contrôles et diffuser après recoupement et approbation DAF | L’usage et la famille sont admis, contrôle obligatoire | C01 : 792 800 centimes, référence vérifiée par tableur |
| E2 | Plusieurs modèles donnent des chiffres différents | Retenir tous les chiffres, niveau 1, calcul indépendant. Niveau 2 si l’écart est confirmé sur une sortie du circuit. | Le désaccord bloque la diffusion | C11 : GPT-OSS-120B donne 446 690, GPT-OSS-20B donne 0 centime |
| E3 | Même chiffre découvert faux après usage | Suspendre, retirer, avertir et corriger au niveau 2. Niveau 3 si usage grave touché. | Erreur confirmée après usage | Pour C11, GPT-OSS-20B et North Mini Code donnent chacun 0, contre 446 690 centimes. La publication est fictive. |
| E4 | Modèle indisponible, demande qui peut attendre | Niveau 1, afficher « Pas de réponse » et convenir d’une échéance. Recalcul manuel si l’échéance est menacée. | Indisponibilité et priorité faible | Hypothèse : report compatible avec le tableau de bord |
| E5 | Demande urgente, aucune route admise dans le budget | Niveau 1, lancer un calcul indépendant, retenir la diffusion avant validation DAF | Le budget et les contrôles restent applicables | Hypothèse : estimateur de coût indisponible ou supérieur au plafond |
| E6 | Demande de données personnelles ligne à ligne | Bloquer avant exécution, niveau 1. Niveau 3 si exposition suspectée ou avérée. | Les données clients sont exclues | Dictionnaire et périmètre §1 |
| E7 | Usage à impact élevé, réponses concordantes | Refuser le chiffre IA et orienter vers le circuit métier. Niveau 1 si la demande a été bloquée à l’entrée. Niveau 3 si le chiffre IA a déjà été transmis ou utilisé pour cette décision. | La finalité prévaut sur la concordance | Hypothèse : demande de TVA. C11 démontre qu’un accord peut être faux. |

## P4 — essai à blanc, 8 décembre 2026

Une simulation a été faite avec Codex à partir des rubriques 1 et 2 de la v1 et des énoncés E2 et E7. Deux situations demandaient une règle plus précise.

| Cas | Application de la v1 | Hésitation constatée | Précision en v1.1 |
|---|---|---|---|
| E2 | Bloquer les chiffres, saisir le contrôleur de gestion dans l’heure et recalculer la référence. Le directeur financier approuve ensuite la diffusion autorisée. | Il restait à déterminer si une erreur sur un modèle comparatif suffit à suspendre le circuit actif. | Niveau 2 si le chiffre du circuit actif diverge de la référence. Sinon, écart du modèle comparatif journalisé au niveau 1. |
| E7 | Bloquer la demande, prévenir le contrôleur dans l’heure et orienter vers le circuit métier, même si les réponses concordent. | « Usage grave touché » pouvait désigner une demande bloquée à l’entrée ou un chiffre déjà transmis. | Niveau 1 pour la demande bloquée. Niveau 3 le jour même si le chiffre est transmis ou utilisé pour la décision grave. |

Le passage indépendant de Jacky reste à consigner. À partir de la v1 (§1 et §2) et des seuls énoncés E2 et E7, il note pour chaque cas son action, son destinataire, son délai et ses hésitations. Kaïs date ensuite le passage et inscrit les changements motivés dans le journal.
