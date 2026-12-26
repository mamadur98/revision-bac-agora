"""Fabrique data/exercices.js à partir des fichiers dossier_XX.py.   Usage : python3 outils/exercices/construire.py"""
import importlib, json, os, random, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
SORTIE = os.path.normpath(os.path.join(ICI, "..", "..", "data", "exercices.js"))
MODULES = {f"D{n}": f"dossier_{n:02d}" for n in range(1, 17)}
NIVEAUX = [1, 1, 1, 2, 2, 2, 2, 3, 3, 3]


def anciens():
    """Statuts et remarques de relecture déjà enregistrés."""
    if not os.path.exists(SORTIE):
        return {}
    m = re.search(r"window\.EXERCICES = (\[.*\]);", open(SORTIE, encoding="utf-8").read(), re.S)
    return {e["id"]: (e["statut"], e["remarque"]) for e in json.loads(m.group(1))} if m else {}


def textes(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from textes(v)
    elif isinstance(o, list):
        for v in o:
            yield from textes(v)


def controler(ex, dossier):
    i = ex["id"]
    cles, calculs = {}, []
    for t in textes([ex["contexte"], ex["titre"], ex["documents"], ex["parties"]]):
        assert "  " not in t and "None" not in t and "{" not in t and t == t.strip(), f"{i} : texte à revoir {t!r}"
    for p in ex["parties"]:
        assert re.match(r"D\d+", p["source"]).group(0) == dossier, f"{i} : source {p['source']}"
        assert p["aide"] and p["explication"], i
        n = 0
        for l in p["lignes"]:
            assert len(l) == len(p["colonnes"]), f"{i} : {p['titre']} : nombre de colonnes"
            for c in l:
                if not isinstance(c, dict):
                    continue
                n += c["r"] is not None
                if c.get("suite"):
                    cle, ecart = c["suite"]
                    assert cles[cle] + ecart == c["r"], f"{i} : enchaînement faux"
                if c.get("lin"):
                    calculs.append((p["titre"], c))
                if c.get("k"):
                    assert c["k"] not in cles, f"{i} : clé {c['k']} en double"
                    cles[c["k"]] = c["r"]
                if c["t"] == "c":
                    assert c["r"] in c["o"] and len(set(c["o"])) == len(c["o"]) >= 2, f"{i} : choix {c}"
                    if not c.pop("ordre", False):
                        o = sorted(c["o"])
                        random.Random("|".join(o)).shuffle(o)
                        c["o"] = o
        assert n, f"{i} : partie sans case à remplir"
    for titre, c in calculs:
        v = sum(co * cles[k] for co, k in c["lin"]) + c.get("cste", 0)
        assert abs(v - c["r"]) < (0.051 if c.get("d") else 0.0051), f"{i} : {titre} : calcul faux {v} / {c['r']}"


def typo(o):
    """Nombres et unités insécables : « 1 200 € » ne se coupe pas en fin de ligne."""
    if isinstance(o, str):
        o = re.sub(r"(?<!\d)(?<!\d )(\d{1,3})((?: \d{3})+)(?!\d)", lambda m: m.group(1) + m.group(2).replace(" ", "\u202f"), o)
        return re.sub(r"(\d) (?=[€%])", "\\1\u00a0", o)
    if isinstance(o, list):
        return [typo(x) for x in o]
    if isinstance(o, dict):
        return {k: v if k in ("id", "k", "lin") else typo(v) for k, v in o.items()}
    return o


def main():
    connus, tous = anciens(), []
    for dossier, nom in MODULES.items():
        if not os.path.exists(os.path.join(ICI, nom + ".py")):
            print(f"{dossier} : pas encore écrit")
            continue
        module = importlib.import_module(nom)
        liste = module.exercices()
        assert [e["niveau"] for e in liste] == NIVEAUX, f"{dossier} : 3 faciles, 4 moyens, 3 niveau bac attendus"
        assert len({e["titre"] for e in liste}) == len({e["entreprise"] for e in liste}) == 10, f"{dossier} : titres ou entreprises en double"
        nb = []
        for n, e in enumerate(liste, 1):
            code = f"{dossier}-E{n:02d}"
            statut, remarque = connus.get(code, ("a_relire", ""))
            ex = {"id": code, "dossier": dossier, "competence": module.COMPETENCE, "numero": n, **typo(e), "statut": statut, "remarque": remarque}
            controler(ex, dossier)
            nb.append(sum(isinstance(c, dict) and c["r"] is not None for p in ex["parties"] for l in p["lignes"] for c in l))
            tous.append(ex)
        print(f"{dossier} : {len(liste)} exercices, cases à remplir : {nb} = {sum(nb)}")
    with open(SORTIE + ".tmp", "w", encoding="utf-8") as f:
        f.write("// Exercices à compléter, par dossier du livre — Bac Pro AGOrA, Bloc 2 (E2)\n"
                "// Fichier GÉNÉRÉ par outils/exercices/construire.py : ne pas le modifier à la main.\n"
                "// Entreprises et chiffres FICTIFS ; méthodes et règles tirées des cours (voir « source »).\n")
        f.write("window.EXERCICES = [\n" + ",\n".join(json.dumps(e, ensure_ascii=False) for e in tous) + "\n];\n")
    os.replace(SORTIE + ".tmp", SORTIE)


if __name__ == "__main__":
    main()
