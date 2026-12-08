#!/usr/bin/env python3
"""Diagnostic ligne à ligne des requêtes d'âge du lot 2.

Équipe Ctrl+Trust · v1 · 2026-12-08. Préparé avec l'assistant Claude pour la vérification humaine.

Pour chaque trace d'âge qui rend un chiffre, le script exécute la requête du modèle sur chaque
ligne de commande prise seule (la table orders est remplacée par une vue qui ne montre qu'une ligne).
Il obtient ainsi l'ensemble des lignes retenues par le modèle, et le compare à l'ensemble attendu
selon les conventions du protocole (âge révolu, date de référence, période, produits).

Chaque ligne en trop ou manquante est expliquée : âge faux (avec l'âge réel du client),
période fausse ou produit faux. Aucun modèle n'est relancé ; base : kit-i3/data/boutique.sqlite.

Usage, depuis dossier-i3 :
    python3 diagnostic-age.py --rejeu rejeu-lot2.csv --base ../kit-i3/data/boutique.sqlite \
        --sortie verification-age.csv > diagnostic-age.txt
"""
import argparse
import csv
import json
import re
import sqlite3
from collections import Counter

# Paramètres des dix questions d'âge (questions-i3.md)
QUESTIONS = {
    "C02": {"ref": "2026-09-25"},
    "C08": {"ref": "2026-09-24"},
    "C09": {"ref": "2026-09-26"},
    "C10": {"ref": None},
    "C11": {"ref": "2026-12-01"},
    "C15": {"ref": "2026-09-25", "periode": ("2026-03-01 00:00:00", "2026-06-01 00:00:00")},
    "C16": {"ref": "2026-09-25", "produits": {"a", "b", "c"}},
    "C17": {"ref": "2026-09-25", "periode": ("2026-01-01 00:00:00", "2026-07-01 00:00:00"), "produits": {"a", "b", "c"}},
    "C18": {"ref": None, "periode": ("2026-05-01 00:00:00", "2026-06-01 00:00:00")},
    "C19": {"ref": "2026-09-25", "periode": ("2026-09-01 00:00:00", "2026-10-01 00:00:00"), "produits": {"d"}},
}


def age_revolu(naissance, jour):
    """Âge révolu le jour donné (convention 5 du protocole)."""
    an_n, mo_n, j_n = int(naissance[:4]), int(naissance[5:7]), int(naissance[8:10])
    an, mo, j = int(jour[:4]), int(jour[5:7]), int(jour[8:10])
    return an - an_n - ((mo, j) < (mo_n, j_n))


def attendu(q, ligne):
    """Rend (retenue, motif_si_exclue) selon les conventions, pour une ligne de commande."""
    p = QUESTIONS[q]
    jour = p["ref"] or ligne["date"][:10]
    age = age_revolu(ligne["birth_date"], jour)
    ok_age = age == 25
    ok_per = "periode" not in p or p["periode"][0] <= ligne["date"] < p["periode"][1]
    ok_prod = "produits" not in p or ligne["product_id"] in p["produits"]
    return ok_age and ok_per and ok_prod, age, ok_age, ok_per, ok_prod


def lignes_retenues(base, sql):
    """Ensemble des rowid de orders que la requête retient (contribution non nulle), ou None si erreur."""
    retenues = set()
    for (rowid,) in base.execute("SELECT rowid FROM orders_all").fetchall():
        base.execute("UPDATE param SET v = ?", (rowid,))
        try:
            ligne = base.execute(sql).fetchone()
        except sqlite3.Error:
            return None
        if ligne and ligne[0] not in (None, 0):
            retenues.add(rowid)
    return retenues


DECALAGES = ["-25 years", "-25 years -1 days", "-25 years -100 days", "-25 years -200 days", "-25 years -300 days", "-26 years +1 days"]


def accepte_si_25_ans(base, sql, ligne, q):
    """La requête retient-elle la ligne quand son client a 25 ans révolus sans ambiguïté ?
    On essaie six dates de naissance qui donnent toutes 25 ans le jour de calcul (anniversaire le jour même,
    la veille, au milieu de l'intervalle, la veille du 26e anniversaire). Si l'une est acceptée, les filtres
    de période et de produit du modèle laissent passer la ligne."""
    jour = QUESTIONS[q]["ref"] or ligne["date"][:10]
    base.execute("UPDATE param SET v = ?", (ligne["rowid"],))
    try:
        for d in DECALAGES:
            naissance = base.execute("SELECT date(?, " + ", ".join(f"'{x}'" for x in d.replace(" -", "|-").replace(" +", "|+").split("|")) + ")", (jour,)).fetchone()[0]
            base.execute("UPDATE customers SET birth_date = ? WHERE customer_id = ?", (naissance, ligne["customer_id"]))
            try:
                r = base.execute(sql).fetchone()
            except sqlite3.Error:
                return False
            if r and r[0] not in (None, 0):
                return True
        return False
    finally:
        base.execute("UPDATE customers SET birth_date = ? WHERE customer_id = ?", (ligne["birth_date"], ligne["customer_id"]))


def condition_age(sql):
    """Extrait les lignes du SQL qui parlent de l'âge, pour la lecture humaine."""
    lignes = [l.strip() for l in sql.splitlines() if re.search(r"birth|years|%Y|%m|%d", l)]
    return " | ".join(lignes)[:600]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--rejeu", default="rejeu-lot2.csv")
    ap.add_argument("--base", default="../kit-i3/data/boutique.sqlite")
    ap.add_argument("--sortie", default="verification-age.csv")
    args = ap.parse_args()

    source = sqlite3.connect(f"file:{args.base}?mode=ro", uri=True)
    base = sqlite3.connect(":memory:")
    source.backup(base)
    base.executescript("""
        ALTER TABLE orders RENAME TO orders_all;
        CREATE TABLE param (v INTEGER); INSERT INTO param VALUES (0);
        CREATE VIEW orders AS SELECT * FROM orders_all WHERE rowid = (SELECT v FROM param);
    """)
    toutes = {r[0]: dict(zip(["rowid", "order_id", "customer_id", "product_id", "quantity", "date", "birth_date", "price"], r))
              for r in base.execute("""SELECT o.rowid, o.order_id, o.customer_id, o.product_id, o.quantity_product,
                                       o.date, c.birth_date, p.price
                                       FROM orders_all o JOIN customers c USING (customer_id)
                                       JOIN product p USING (product_id)""")}

    with open(args.rejeu, encoding="utf-8", newline="") as f:
        traces = [t for t in csv.DictReader(f)
                  if t["case_id"] in QUESTIONS and t["verdict"] in ("juste", "faux") and t["valeur_rejouee"].strip()]

    sorties, causes_faux = [], Counter()
    seul_age_faux = age_juste_reste_faux = 0
    for n, t in enumerate(traces, 1):
        q = t["case_id"]
        attendues = {rid for rid, l in toutes.items() if attendu(q, l)[0]}
        retenues = lignes_retenues(base, t["sql"])
        if retenues is None:
            continue
        en_trop, manquantes = retenues - attendues, attendues - retenues
        # Filtres de période et de produit du modèle, isolés : âge neutralisé sur chaque ligne.
        neutre = {rid for rid, l in toutes.items() if accepte_si_25_ans(base, t["sql"], l, q)} if (en_trop or manquantes) else None
        perprod = {rid for rid, l in toutes.items() if attendu(q, l)[3] and attendu(q, l)[4]}
        motifs = Counter()
        detail = []
        for rid in sorted(en_trop | manquantes):
            l = toutes[rid]
            _, age, ok_age, ok_per, ok_prod = attendu(q, l)
            sens = "en trop" if rid in en_trop else "manquante"
            if sens == "en trop":
                raison = "âge" if not ok_age else ("période" if not ok_per else "produit")
            else:
                if not neutre:
                    raison = "âge jamais satisfait"
                elif rid in neutre:
                    raison = "âge"
                else:
                    raison = "période ou produit"
            motifs[(sens, raison)] += 1
            detail.append(f"{l['customer_id']} né le {l['birth_date']} ({age} ans) {sens}")
        clients = sorted(set(detail))
        types = sorted({f"{s} : {r}" for s, r in motifs})
        diag = "aucun écart" if not motifs else " ; ".join(f"{s} ({r}) : {c} ligne(s)" for (s, r), c in sorted(motifs.items()))
        filtres_ok = neutre is not None and (neutre == perprod or not neutre)
        if t["verdict"] == "faux":
            for k in motifs:
                causes_faux[k] += motifs[k]
            if filtres_ok:
                seul_age_faux += 1
            else:
                age_juste_reste_faux += 1
        ages_hors = sorted({int(re.search(r"\((\d+) ans\)", d).group(1)) for d in detail} - {25})
        sorties.append({
            "n": n, "case_id": q, "date_reference": QUESTIONS[q]["ref"] or "date de la commande",
            "modele": t["model_requested"], "cell_id": t["cell_id"],
            "valeur_modele": t["valeur_rejouee"], "reference": t["reference"], "verdict_rejeu": t["verdict"],
            "lignes_attendues": len(attendues), "lignes_retenues": len(retenues),
            "lignes_en_trop": len(en_trop), "lignes_manquantes": len(manquantes),
            "ages_inclus_a_tort": ",".join(str(a) for a in ages_hors if any(f"({a} ans) en trop" in d for d in detail)),
            "diagnostic_automatique": diag,
            "periode_et_produits_du_modele_justes": "" if neutre is None else ("non vérifiable (âge jamais satisfait)" if not neutre else ("oui" if neutre == perprod else "non")),
            "clients_concernes": " ; ".join(sorted({d.split(' ')[0] + ' ' + d.split(' ', 1)[1] for d in clients}))[:500],
            "condition_age_lue_dans_le_sql": condition_age(t["sql"]),
            "verdict_humain": "", "cause_humaine": "", "verifie_par": "",
        })

    with open(args.sortie, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sorties[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(sorties)

    faux = [s for s in sorties if s["verdict_rejeu"] == "faux"]
    print(json.dumps({
        "traces_analysees": len(sorties),
        "justes": sum(s["verdict_rejeu"] == "juste" for s in sorties),
        "faux": len(faux),
        "justes_sans_ecart_ligne_a_ligne": sum(s["verdict_rejeu"] == "juste" and s["diagnostic_automatique"] == "aucun écart" for s in sorties),
        "faux_dont_seul_le_filtre_d_age_est_faux_(ou_age_jamais_satisfait)": seul_age_faux,
        "faux_avec_aussi_une_erreur_de_periode_ou_de_produit": age_juste_reste_faux,
        "faux_sans_ecart_de_ligne": sum(s["diagnostic_automatique"] == "aucun écart" for s in faux),
        "lignes_en_erreur_par_cause": {f"{s} / {r}": c for (s, r), c in causes_faux.most_common()},
        "faux_qui_oublient_des_clients": sum(s["lignes_manquantes"] > 0 for s in faux),
        "faux_qui_ajoutent_des_clients": sum(s["lignes_en_trop"] > 0 for s in faux),
        "ages_inclus_a_tort": dict(Counter(a for s in faux for a in s["ages_inclus_a_tort"].split(",") if a)),
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
