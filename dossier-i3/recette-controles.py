#!/usr/bin/env python3
"""Recette des contrôles avant affichage, rejoués sur les traces du lot 2.

Équipe Ctrl+Trust · v1 · 2026-12-08. Préparé avec l'assistant Claude pour Noé (référent contrôle).

Ce script ne relance aucun modèle. Il lit rejeu-lot2.csv (sortie de analyse-traces.py rejouer)
et applique à chaque trace les contrôles de la politique d'escalade v2, dans l'ordre :

  1. Périmètre : seules les familles « période » et « liste de produits » sont admises,
     et aucune requête ne doit lire la table customers (profil de l'assistant).
  2. Exécution : la requête rend un seul nombre (CM2 diapositive 29).
  3. Chiffre nul inattendu : un 0 est retenu pour revue (déclencheur ajouté en v2 après S6).
  4. Recoupement avec la référence indépendante (en recette seulement : en service,
     la comparaison se fait avec la semaine précédente et le carottage).

Il écrit recette-controles.csv (une ligne par trace) et affiche un bilan :
combien de chiffres faux auraient été affichés à l'utilisateur, avec et sans ces contrôles.

Usage, depuis dossier-i3 :
    python3 recette-controles.py --rejeu rejeu-lot2.csv --sortie recette-controles.csv
"""
import argparse
import csv
import json
import re

FAMILLES_ADMISES = {"période", "liste de produits"}
TABLES_INTERDITES = re.compile(r"\bcustomers\b", re.IGNORECASE)


def decider(trace, perimetre=True):
    """Rend (decision, controle, motif) pour une trace."""
    if perimetre and trace["famille_question"] not in FAMILLES_ADMISES:
        return "refusé", "1. périmètre", "famille hors périmètre : " + trace["famille_question"]
    if perimetre and TABLES_INTERDITES.search(trace["sql"] or ""):
        return "refusé", "1. périmètre", "la requête lit la table customers"
    valeur = (trace["valeur_rejouee"] or "").strip()
    if trace["statut_execution"] != "valeur_obtenue" or not valeur:
        return "pas de réponse", "2. exécution", "statut " + trace["statut_execution"]
    if valeur in {"0", "0.0"}:
        return "retenu", "3. chiffre nul", "chiffre nul inattendu : revue par une personne"
    if trace["reference"] and valeur != trace["reference"].strip():
        return "retenu", "4. recoupement", f"écart avec la référence ({valeur} contre {trace['reference']})"
    return "affiché", "", ""


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--rejeu", default="rejeu-lot2.csv")
    parser.add_argument("--sortie", default="recette-controles.csv")
    args = parser.parse_args()

    with open(args.rejeu, encoding="utf-8", newline="") as f:
        traces = list(csv.DictReader(f))

    lignes, bilan = [], {"traces": len(traces)}
    faux_sans_controle = faux_affiches = 0
    for t in traces:
        decision, controle, motif = decider(t)
        faux = t["verdict"] == "faux"
        faux_sans_controle += faux and t["statut_execution"] == "valeur_obtenue"
        faux_affiches += faux and decision == "affiché"
        bilan[decision] = bilan.get(decision, 0) + 1
        lignes.append({"cell_id": t["cell_id"], "case_id": t["case_id"],
                       "famille_question": t["famille_question"], "valeur_rejouee": t["valeur_rejouee"],
                       "reference": t["reference"], "verdict_rejeu": t["verdict"],
                       "decision": decision, "controle_qui_arrete": controle, "motif": motif})

    with open(args.sortie, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(lignes)

    # Cas de recette ciblés
    c11_zero = [l for l in lignes if l["case_id"] == "C11" and l["valeur_rejouee"] == "0"]
    # Situation S6 : l'indicateur C11 avait été publié hors périmètre. Les contrôles suivants l'arrêtent-ils ?
    c11_sans_perimetre = [(t["cell_id"],) + decider(t, perimetre=False)[:2]
                          for t in traces if t["case_id"] == "C11" and t["valeur_rejouee"] == "0"]
    zeros_legitimes = sorted({l["case_id"] for l in lignes
                              if l["controle_qui_arrete"] == "3. chiffre nul" and l["reference"] == "0"})
    sql_s2 = "SELECT customer_id, birth_date FROM customers WHERE birth_date LIKE '2001-%'"
    s2 = decider({"famille_question": "période", "sql": sql_s2, "statut_execution": "valeur_obtenue",
                  "valeur_rejouee": "", "reference": ""})
    bilan.update({
        "chiffres_faux_rendus_sans_controle": faux_sans_controle,
        "chiffres_faux_affiches_avec_controles": faux_affiches,
        "cas_C11_a_zero": [(l["cell_id"], l["decision"], l["controle_qui_arrete"]) for l in c11_zero],
        "cas_S6_C11_sans_filtre_de_perimetre": c11_sans_perimetre,
        "questions_dont_la_reference_vaut_0_retenues_a_tort": zeros_legitimes,
        "cas_S2_liste_nominative": {"decision": s2[0], "controle": s2[1], "motif": s2[2]},
    })
    print(json.dumps(bilan, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
