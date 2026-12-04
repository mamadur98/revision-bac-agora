"""Construit data/themes.js à partir des générateurs theme_*.py.

Usage : python3 outils/qcm_themes/construire.py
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

THEMES = ["2.1.1", "2.1.2", "2.1.3", "2.1.4", "2.1.5",
          "2.2.1", "2.2.2", "2.2.3", "2.2.4", "2.2.5", "2.2.6",
          "2.3.1", "2.3.2"]
NB_CAS = 10
NB_Q = 10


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
    for code in THEMES:
        nom_module = "theme_" + code.replace(".", "_")
        try:
            module = importlib.import_module(nom_module)
        except ModuleNotFoundError:
            resume.append(f"{code} : pas encore écrit")
            continue
        assert module.COMPETENCE == code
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
            serie = f"T{code}-{i:02d}"
            assert len(c["questions"]) == NB_Q, f"{serie} : {len(c['questions'])} questions"
            verifier_texte(c["contexte"], serie)
            cas_js[serie] = {"competence": code, "numero": i, "entreprise": c["entreprise"],
                             "secteur": c["secteur"], "contexte": c["contexte"], "donnees": c.get("donnees", [])}
            vus = set()
            for j, q in enumerate(c["questions"], start=1):
                qid = f"{serie}-{j:02d}"
                for t in [q["question"], q["explication"]] + q["choix"]:
                    verifier_texte(t, qid)
                assert q["question"] not in vus, f"{qid} : question en double dans le QCM"
                vus.add(q["question"])
                enonces.add(q["question"])
                statut, remarque = connus.get(qid, ("a_relire", ""))
                questions_js.append({
                    "id": qid, "competence": code, "serie": serie, "notion": q["notion"],
                    "question": q["question"], "choix": q["choix"], "bonne": 0,
                    "explication": q["explication"], "source": q["source"],
                    "statut": statut, "remarque": remarque,
                })
        resume.append(f"{code} : {len(liste)} QCM, {sum(len(c['questions']) for c in liste)} questions, {len(enonces)} énoncés différents")

    temp = SORTIE + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        f.write("// QCM « S'entraîner à un thème » — Bac Pro AGOrA, Bloc 2 (E2)\n")
        f.write("// Fichier GÉNÉRÉ par outils/qcm_themes/construire.py : ne pas le modifier à la main.\n")
        f.write("// Entreprises et chiffres FICTIFS ; méthodes, formules et règles tirées des cours (voir « source »).\n")
        f.write("// La bonne réponse est le premier choix (bonne = 0) ; l'appli mélange l'ordre à l'affichage.\n")
        f.write("// Statuts de relecture : a_relire, relue, a_corriger, retiree (seules les « retiree » sont cachées).\n")
        f.write("window.CAS_THEMES = " + json.dumps(cas_js, ensure_ascii=False, indent=1) + ";\n")
        f.write("window.QUESTIONS_THEMES = [\n")
        f.write(",\n".join(json.dumps(q, ensure_ascii=False) for q in questions_js))
        f.write("\n];\n")
    os.replace(temp, SORTIE)
    print("\n".join(resume))
    print(f"Total : {len(cas_js)} QCM, {len(questions_js)} questions -> {SORTIE}")


if __name__ == "__main__":
    main()
