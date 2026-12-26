"""Outils communs aux exercices à compléter."""


def N(r, k=None, suite=None):
    """Case « nombre ». r=None : case à laisser vide. suite=(clé, écart) : report d'erreur accepté."""
    c = {"t": "n", "r": r}
    if k:
        c["k"] = k
    if suite:
        c["suite"] = list(suite)
    return c


def C(r, options, ordre=False):
    """Liste de choix. ordre=True : garder l'ordre donné (sinon il est mélangé, toujours de la même façon)."""
    return {"t": "c", "r": r, "o": list(options), "ordre": ordre}


def X(r, *autres):
    """Texte à taper. autres : autres écritures acceptées."""
    return {"t": "x", "r": r, "alt": list(autres)} if autres else {"t": "x", "r": r}


def P(notion, titre, consigne, colonnes, lignes, aide, explication, source, empile=False):
    p = {"notion": notion, "titre": titre, "consigne": consigne, "colonnes": colonnes, "lignes": lignes,
         "aide": aide, "explication": explication, "source": source}
    if empile:
        p["empile"] = True
    return p


def fiche_de_stock(depart, mouvements, prefixe="s"):
    """mouvements : [(entrée, sortie)] -> (cases « stock » chaînées, stocks)."""
    stock, cases, stocks = depart, [], []
    avant = None
    for i, (e, s) in enumerate(mouvements):
        ecart = (e or 0) - (s or 0)
        stock += ecart
        cle = f"{prefixe}{i}"
        cases.append(N(stock, k=cle, suite=(avant, ecart) if avant else None))
        stocks.append(stock)
        avant = cle
    return cases, stocks


OUI_NON = ["Oui", "Non"]


# ---------------------------------------------------------------- outils ajoutés pour les dossiers 2 à 15
from datetime import date, timedelta

ENT = {
    "lumen": ("Papeterie Lumen", "magasin de fournitures", "à la Papeterie Lumen"),
    "barnier": ("Cycles Barnier", "magasin de cycles", "chez Cycles Barnier"),
    "sport": ("Sport Altitude", "magasin de sport", "chez Sport Altitude"),
    "montel": ("Garage Montel", "garage automobile", "au Garage Montel"),
    "lacombe": ("Biscuiterie Lacombe", "biscuiterie", "à la Biscuiterie Lacombe"),
    "azur": ("Savonnerie Azur", "savonnerie artisanale", "à la Savonnerie Azur"),
    "maelle": ("Chocolaterie Maëlle", "chocolaterie", "à la Chocolaterie Maëlle"),
    "arlequin": ("Textiles Arlequin", "atelier de couture", "chez Textiles Arlequin"),
    "graphea": ("Imprimerie Graphéa", "imprimerie", "à l'Imprimerie Graphéa"),
    "morvan": ("Ébénisterie Morvan", "fabricant de meubles", "à l'Ébénisterie Morvan"),
    "opale": ("Jardins d'Opale", "jardinerie", "chez Jardins d'Opale"),
}
VF = ["Vrai", "Faux"]
MOIS = ["", "janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
SEM = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def EX(niveau, titre, ent, contexte, documents, parties):
    nom, secteur, chez = ENT[ent] if isinstance(ent, str) else ent
    return dict(niveau=niveau, titre=titre, entreprise=nom, secteur=secteur,
                contexte=f"Tu es assistant(e) {chez}. {contexte}", documents=documents, parties=parties)


def num(x):
    x = round(float(x) + (1e-9 if x >= 0 else -1e-9), 2)
    return int(x) if x == int(x) else x


def L(r, cle=None, cste=0, pct=None, **coefs):
    """Nombre calculé. coefs : clé=coefficient -> erreur de report acceptée. pct=1 : pourcentage à une décimale."""
    c = {"t": "n", "r": num(r)}
    if cle:
        c["k"] = cle
    if coefs:
        c["lin"] = [[v, n] for n, v in coefs.items()]
        if cste:
            c["cste"] = num(cste)
    if pct:
        c["d"] = pct
    return c


def _mil(n):
    return f"{n:,}".replace(",", "\u202f")


def M(x):
    """1 234,50 (toujours deux décimales)"""
    x = num(x)
    s = f"{abs(x):.2f}"
    return ("−" if x < 0 else "") + _mil(int(s[:-3])) + "," + s[-2:]


def E(x):
    return M(x) + "\u00a0€"


def I(x):
    """Nombre sans décimale inutile : 1 234 ou 1 234,50"""
    x = num(x)
    return M(x) if x != int(x) else ("−" if x < 0 else "") + _mil(abs(int(x)))


def EI(x):
    return I(x) + "\u00a0€"


def jj(d):
    return d.strftime("%d/%m/%Y")


def lettres(d, jour=False):
    j = "1er" if d.day == 1 else str(d.day)
    return (SEM[d.weekday()] + " " if jour else "") + f"{j} {MOIS[d.month]}"


def DT(d):
    """Date à taper au format jj/mm/aaaa (écritures courantes acceptées)."""
    a, m, j = d.year, d.month, d.day
    alt = {f"{x}/{y}/{z}" for x in (j, f"{j:02d}") for y in (m, f"{m:02d}") for z in (a, a % 100)}
    alt |= {f"{x}/{y}" for x in (j, f"{j:02d}") for y in (m, f"{m:02d}")} | {lettres(d), f"{lettres(d)} {a}", f"{j} {MOIS[m]}", f"{j} {MOIS[m]} {a}"}
    c = X(jj(d), *sorted(alt - {jj(d)}))
    c["court"] = 1
    return c


def tab(titre, colonnes, lignes, empile=False):
    d = dict(titre=titre, colonnes=colonnes, lignes=[[str(c) for c in l] for l in lignes])
    if empile:
        d["empile"] = True
    return d


def txt(titre, *paragraphes):
    return dict(titre=titre, texte=list(paragraphes))


def lst(titre, *points):
    return dict(titre=titre, liste=list(points))


def chp(titre, *champs):
    return dict(titre=titre, champs=[list(c) for c in champs])


def vf(notion, affirmations, aide, explication, source, titre="Vrai ou faux ?", consigne="Réponds par vrai ou faux."):
    return P(notion, titre, consigne, ["Affirmation", "Réponse"], [[t, C("Vrai" if r else "Faux", VF, True)] for t, r in affirmations],
             aide, explication, source, True)


def choix(notion, titre, consigne, colonnes, couples, options, aide, explication, source, ordre=False):
    """couples : [(texte, réponse)] ou [(texte, réponse 1, réponse 2)] avec options = liste, ou liste de listes."""
    multi = isinstance(options[0], (list, tuple))
    return P(notion, titre, consigne, colonnes, [[c[0]] + [C(r, options[i] if multi else options, ordre) for i, r in enumerate(c[1:])] for c in couples],
             aide, explication, source, True)


def ouvre(d, n=0):
    """n jours ouvrés après d (d ramené au lundi si week-end)."""
    while d.weekday() > 4:
        d += timedelta(1)
    for _ in range(n):
        d += timedelta(1)
        while d.weekday() > 4:
            d += timedelta(1)
    return d


def ECR(notion, titre, consigne, lignes, comptes, aide, explication, source, col="Élément"):
    """Écriture : lignes = [(libellé, compte, débit, crédit)] ; montant ou case déjà faite, vide = None."""
    def cel(x):
        return N(None) if x is None else x if isinstance(x, dict) else L(x)
    return P(notion, titre, consigne, [col, "Compte", "Débit", "Crédit"], [[t, C(c, comptes, True), cel(d), cel(k)] for t, c, d, k in lignes],
             aide, explication, source, True)


def somme(depart, montants):
    """« 1 200,00 + 300,00 − 45,00 = 1 455,00 € »"""
    return M(depart) + "".join((" + " if m >= 0 else " − ") + M(abs(m)) for m in montants) + " = " + E(depart + sum(montants))


def DC(notion, titre, consigne, ops, comptes, aide, explication, source, col="Opération"):
    """Écritures à deux comptes : ops = [(texte, compte débité, compte crédité, montant)]."""
    return P(notion, titre, consigne, [col, "Compte débité", "Compte crédité", "Montant"],
             [[t, C(d, comptes, True), C(c, comptes, True), m if isinstance(m, (dict, str)) else L(m)] for t, d, c, m in ops], aide, explication, source, True)
