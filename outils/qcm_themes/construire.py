"""Construit data/themes.js à partir des générateurs theme_*.py et dossier_*.py.

Usage : python3 outils/qcm_themes/construire.py
- Un module par dossier du livre (10 QCM chacun).
- Vérifie chaque QCM (10 questions, 4 choix différents, textes non vides).
- Garde le statut et la remarque de relecture déjà présents dans data/themes.js
  (ou dans un fichier de relecture exporté, passé en argument).
"""
import importlib
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
SORTIE = os.path.join(RACINE, "data", "themes.js")
sys.path.insert(0, ICI)

# dossier du livre -> (module, début du code des QCM). Les codes T2.x.y sont gardés pour ne pas perdre
# les résultats déjà enregistrés sur les téléphones des élèves.
DOSSIERS = {
    "D1": ("theme_2_1_1", "T2.1.1"), "D2": ("dossier_02", "TD2"), "D3": ("theme_2_1_2", "T2.1.2"), "D4": ("theme_2_1_3", "T2.1.3"),
    "D5": ("theme_2_1_4", "T2.1.4"), "D6": ("theme_2_1_5", "T2.1.5"), "D7": ("theme_2_2_1", "T2.2.1"),
    "D8": ("theme_2_2_2", "T2.2.2"), "D9": ("theme_2_2_3", "T2.2.3"), "D10": ("dossier_10", "TD10"),
    "D11": ("dossier_11", "TD11"), "D12": ("theme_2_2_5", "T2.2.5"), "D13": ("dossier_13", "TD13"),
    "D14": ("dossier_14", "TD14"), "D15": ("theme_2_3_1", "T2.3.1"), "D16": ("theme_2_3_2", "T2.3.2"),
}
NB_CAS = 10
NB_Q = 10
# Part maximale de questions où la bonne réponse est la plus longue (le hasard donnerait environ 25 %) :
# au-dessus, un élève pourrait deviner sans connaître le cours.
BIAIS_MAX = 0.35


def statuts_existants(chemins):
    """id -> (statut, remarque), lus dans les fichiers déjà publiés ou exportés."""
    connus = {}
    for chemin in chemins:
        if not os.path.exists(chemin):
            continue
        texte = open(chemin, encoding="utf-8").read()
        m = re.search(r"window\.QUESTIONS_THEMES\s*=\s*(\[.*?\]);\s*$", texte, re.S | re.M)
        if not m:
            continue
        for q in json.loads(m.group(1)):
            connus[q["id"]] = (q.get("statut", "a_relire"), q.get("remarque", ""))
    return connus


def elisions(t):
    """Typographie : « de avril » -> « d'avril », « de le » -> « du »… (les textes sont fabriqués par morceaux)."""
    if isinstance(t, list):
        return [elisions(x) for x in t]
    t = re.sub(r"\b([Dd])e ([aeiouyéèêâîôûAEIOUYÉÈÊÂÎÔ][a-zà-ÿ])", lambda m: m.group(1) + "'" + m.group(2), t)
    t = re.sub(r"\b([Qq])ue ([aeiouyéèê][a-zà-ÿ])", lambda m: m.group(1) + "u'" + m.group(2), t)
    for a, b in ((" de le ", " du "), (" de les ", " des "), (" à le ", " au "), (" à les ", " aux "),
                 (" de Les ", " des "), (" à Les ", " aux ")):  # nom d'entreprise : « de Les Jouets » -> « des Jouets »
        t = t.replace(a, b)
    return t


def verifier_texte(t, ou):
    if "  " in t or re.search(r" [.,](\s|$)", t) or "{" in t or "}" in t:
        raise ValueError(f"Texte suspect ({ou}) : {t!r}")


def main():
    connus = statuts_existants([SORTIE] + sys.argv[1:])
    cas_js = {}
    questions_js = []
    resume = []
    trop_longues = []
    for dossier, (nom_module, prefixe) in DOSSIERS.items():
        module = importlib.import_module(nom_module)
        code = module.COMPETENCE
        plus_longues = 0
        liste = module.cas()
        for c in liste:
            c["contexte"] = elisions(c["contexte"])
            c["donnees"] = [[elisions(k), elisions(v)] for k, v in c.get("donnees", [])]
            for q in c["questions"]:
                for cle in ("question", "explication", "notion", "source"):
                    q[cle] = elisions(q[cle])
                q["choix"] = elisions(q["choix"])
                if len(set(q["choix"])) != 4:
                    raise ValueError(f"Choix en double après élision : {q['question']}")
        assert len(liste) == NB_CAS, f"{code} : {len(liste)} QCM"
        entreprises = [c["entreprise"] for c in liste]
        assert len(set(entreprises)) == NB_CAS, f"{code} : entreprises en double"
        enonces = set()
        for i, c in enumerate(liste, start=1):
            serie = f"{prefixe}-{i:02d}"
            assert len(c["questions"]) == NB_Q, f"{serie} : {len(c['questions'])} questions"
            verifier_texte(c["contexte"], serie)
            cas_js[serie] = {"dossier": dossier, "competence": code, "numero": i, "entreprise": c["entreprise"],
                             "secteur": c["secteur"], "contexte": c["contexte"], "donnees": c.get("donnees", [])}
            vus = set()
            for j, q in enumerate(c["questions"], start=1):
                qid = f"{serie}-{j:02d}"
                for t in [q["question"], q["explication"]] + q["choix"]:
                    verifier_texte(t, qid)
                assert q["question"] not in vus, f"{qid} : question en double dans le QCM"
                vus.add(q["question"])
                enonces.add(q["question"])
                m = re.match(r"D\d+", q["source"])
                assert m and m.group(0) == dossier, f"{qid} : source {q['source']!r} hors du {dossier}"
                longueurs = [len(c) for c in q["choix"]]
                plus_longues += longueurs[0] > max(longueurs[1:])
                statut, remarque = connus.get(qid, ("a_relire", ""))
                questions_js.append({
                    "id": qid, "dossier": dossier, "competence": code, "serie": serie, "notion": q["notion"],
                    "question": q["question"], "choix": q["choix"], "bonne": 0,
                    "explication": q["explication"], "source": q["source"],
                    "statut": statut, "remarque": remarque,
                })
        part = plus_longues / (NB_CAS * NB_Q)
        if part > BIAIS_MAX:
            trop_longues.append(f"{dossier} ({part:.0%})")
        resume.append(f"{dossier} : bonne réponse la plus longue {part:.0%} · {len(liste)} QCM, {sum(len(c['questions']) for c in liste)} questions, {len(enonces)} énoncés différents")

    print("\n".join(resume))
    if trop_longues and "--sans-equilibre" not in sys.argv:
        raise SystemExit("ARRÊT : la bonne réponse est trop souvent la plus longue : " + ", ".join(trop_longues))
    temp = SORTIE + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        f.write("// QCM par dossier du livre — Bac Pro AGOrA, Bloc 2 (E2)\n")
        f.write("// Fichier GÉNÉRÉ par outils/qcm_themes/construire.py : ne pas le modifier à la main.\n")
        f.write("// Entreprises et chiffres FICTIFS ; méthodes, formules et règles tirées des cours (voir « source »).\n")
        f.write("// La bonne réponse est le premier choix (bonne = 0) ; l'appli mélange l'ordre à l'affichage.\n")
        f.write("// Statuts de relecture : a_relire, relue, a_corriger, retiree (seules les « retiree » sont cachées).\n")
        f.write("window.CAS_THEMES = " + json.dumps(cas_js, ensure_ascii=False, indent=1) + ";\n")
        f.write("window.QUESTIONS_THEMES = [\n")
        f.write(",\n".join(json.dumps(q, ensure_ascii=False) for q in questions_js))
        f.write("\n];\n")
    os.replace(temp, SORTIE)
    print(f"Total : {len(cas_js)} QCM, {len(questions_js)} questions -> {SORTIE}")


if __name__ == "__main__":
    main()
