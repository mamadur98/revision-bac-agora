"""Outils communs aux générateurs de QCM « S'entraîner à un thème ».

Chaque thème (module theme_X_Y_Z.py) fournit :
  COMPETENCE = "2.1.1"
  def cas() -> liste de 10 dicts {entreprise, secteur, contexte, donnees, questions}
où questions est une liste de 10 dicts créés avec Q(...).

Les entreprises et les chiffres sont fictifs ; les méthodes, formules et règles
sont celles des cours du professeur (la source de chaque question l'indique).
"""
from decimal import Decimal, ROUND_HALF_UP

NB = " "  # espace insécable


def D(x):
    return x if isinstance(x, Decimal) else Decimal(str(x))


def arrondi(x, dec=2):
    q = Decimal(1).scaleb(-dec)
    return D(x).quantize(q, rounding=ROUND_HALF_UP)


def nombre(x, dec=None):
    """1234.5 -> '1 234,50' (dec=2) ; entiers sans décimales si dec est None."""
    x = D(x)
    if dec is None:
        dec = 0 if x == x.to_integral_value() else 2
    x = arrondi(x, dec)
    signe = "−" if x < 0 else ""
    x = abs(x)
    ent, _, frac = f"{x:.{dec}f}".partition(".")
    groupes = []
    while len(ent) > 3:
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    groupes.insert(0, ent)
    s = NB.join(groupes)
    if dec:
        s += "," + frac
    return signe + s


def eur(x, dec=None):
    x = D(x)
    if dec is None:
        dec = 0 if x == x.to_integral_value() else 2
    return nombre(x, dec) + NB + "€"


def eur2(x):
    """Montant toujours avec 2 décimales (factures, trésorerie)."""
    return nombre(x, 2) + NB + "€"


def pct(x):
    return nombre(x) + NB + "%"


def Q(notion, question, bonne, faux, explication, source):
    """Une question : la bonne réponse est toujours le premier choix (l'appli mélange)."""
    faux = list(faux)
    choix = [bonne] + faux
    if len(choix) != 4:
        raise ValueError(f"Il faut 4 choix : {question[:80]} -> {choix}")
    if len(set(choix)) != 4:
        raise ValueError(f"Choix en double : {question[:80]} -> {choix}")
    for c in choix:
        if not str(c).strip():
            raise ValueError(f"Choix vide : {question[:80]}")
    return {"notion": notion, "question": question, "choix": [str(c) for c in choix],
            "explication": explication, "source": source}


def distincts(bonne, candidats, n=3):
    """Garde les n premiers candidats différents de la bonne réponse et entre eux."""
    vus = {bonne}
    sortie = []
    for c in candidats:
        if c not in vus:
            vus.add(c)
            sortie.append(c)
        if len(sortie) == n:
            return sortie
    raise ValueError(f"Pas assez de distracteurs distincts pour {bonne!r} : {candidats!r}")


def choisir_extras(pool, i, n):
    """Choisit n questions « en rotation » dans un pool, différentes selon le numéro du QCM."""
    k = len(pool)
    pas = 5 if k % 5 else 3
    debut = (i * pas) % k
    choisis = []
    j = debut
    while len(choisis) < n:
        if pool[j % k] not in choisis:
            choisis.append(pool[j % k])
        j += 1
    return choisis
