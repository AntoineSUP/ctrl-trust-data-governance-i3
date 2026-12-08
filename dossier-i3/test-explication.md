# Test d'une explication auprès d'un utilisateur

Supports réalisés avec assistance IA (Claude et Codex).

Équipe : BDML2-E1 Ctrl+Trust
Version : v1 (rubriques 1 et 2 préparées ; rubriques 3 à 5 à remplir pendant le test)
Date : 2026-12-08
Rédigé par : Kaïs (porte-parole de la décision) — brouillon préparé avec l'assistant Claude, à relire et assumer par Kaïs avant le test

Méthode du cours 3, diapositive 33 : écrire, fixer le critère, faire lire, corriger, garder la preuve. Le test vérifie ce que le lecteur a compris du chiffre, pas l'exactitude du chiffre.

## 1. La phrase affichée avec le chiffre, version 1

Usage : tableau de bord interne du lundi
Utilisateur : contrôleur de gestion
Question posée à l'assistant : C01, « Quel est le chiffre d'affaires de mars à mai 2026 ? »

Phrase affichée : « Chiffre d'affaires hors taxes de mars à mai 2026 : 7 928,00 €. Commandes passées du 1er mars 2026 à 0 h au 1er juin 2026 à 0 h exclu (heure UTC), quantités × prix du catalogue, retours non déduits. Données extraites le 25 septembre 2026. »

Référence : 792 800 centimes (`reference-i3.csv`, ligne C01, contrôlée au tableur par Kaïs). Conventions : `kit-i3/protocole-analyse-traces.md`.

## 2. Le critère, fixé avant le test

Trois questions fermées : le lecteur répond par oui ou par non. Le test réussit si les trois réponses sont justes.

| N° | Question posée au lecteur | Réponse attendue |
|---|---|---|
| 1 | Ce chiffre contient-il la TVA ? | Non |
| 2 | Les commandes passées le 31 mai 2026 sont-elles comptées ? | Oui |
| 3 | Les commandes retournées ou remboursées sont-elles déduites du chiffre ? | Non |

## 3. La lecture

Le lecteur n'a pas écrit la phrase. Il lit la phrase, et rien d'autre.

| Lecteur (équipe, rôle) | Réponse 1 | Réponse 2 | Réponse 3 | Réponses justes sur 3 |
|---|---|---|---|---|
| | | | | |
| | | | | |

## 4. La correction

Réponse fausse constatée, et mot de la phrase qui l'explique : 

Phrase affichée, version 2 : 

Nouveau lecteur, qui n'a pas vu la version 1 :

| Lecteur (équipe, rôle) | Réponse 1 | Réponse 2 | Réponse 3 | Réponses justes sur 3 |
|---|---|---|---|---|
| | | | | |

## 5. La preuve gardée

Les deux versions, les trois questions, les réponses et la date restent dans ce fichier. Conclusion en une phrase :
