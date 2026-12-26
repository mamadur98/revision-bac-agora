"""Dossier 12 · Établir un état périodique de trésorerie : 10 exercices à compléter.
Méthode : cours D12. Entreprises et montants inventés."""
from commun import *

COMPETENCE = "2.2.5"
S_VOCA = "D12 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D12 · Fiche élève, partie 2 « La méthode en 5 étapes »"
S_EX = "D12 · Fiche élève, partie 3 « L'exemple résolu »"
S_REGLES = "D12 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D12 · Fiche élève, partie 5 « Les pièges à éviter »"
A_BUD = "Solde du mois = encaissements − décaissements. Fin de mois = début de mois + solde. La fin d'un mois devient le début du mois suivant."
A_ENC = "Applique les conditions de règlement : une partie des ventes entre le mois de la vente, le reste le mois suivant."
A_DEC = "Montants TTC, le mois où l'argent sort vraiment. Pas d'amortissement. La TVA d'un mois est payée le mois suivant."


def encaisse(titre, mois, ventes, pc, p="e"):
    """ventes : mois précédent + chaque mois. pc : % encaissé le mois de la vente."""
    a = [round(v * (100 - pc) / 100, 2) for v in ventes[:-1]]
    b = [round(v * pc / 100, 2) for v in ventes[1:]]
    n = range(len(mois))
    lg = [[f"{100 - pc} % des ventes du mois précédent"] + [L(a[i], f"{p}a{i}") for i in n], [f"{pc} % des ventes du mois"] + [L(b[i], f"{p}b{i}") for i in n],
          ["Total des encaissements"] + [L(a[i] + b[i], f"{p}{i}", **{f"{p}a{i}": 1, f"{p}b{i}": 1}) for i in n]]
    ex_ = [f"{mois[i]} : {I(ventes[i])} × {100 - pc} ÷ 100 = {I(a[i])} ; {I(ventes[i + 1])} × {pc} ÷ 100 = {I(b[i])} ; {I(a[i])} + {I(b[i])} = {EI(a[i] + b[i])}." for i in n]
    return P("Calculer les encaissements", titre, "Calcule les encaissements de chaque mois, en euros.", ["Ligne"] + mois, lg, A_ENC, ex_, S_EX), [a[i] + b[i] for i in n]


def decaisse(titre, mois, postes, p="d", consigne="Place chaque dépense dans le bon mois, en euros. Écris 0 s'il n'y a rien."):
    """postes = [(libellé, [montants par mois])]"""
    n = range(len(mois))
    tot = [sum(m[i] for _, m in postes) for i in n]
    lg = [[t] + [L(m[i], f"{p}{j}_{i}") for i in n] for j, (t, m) in enumerate(postes)] + [["Total des décaissements"] + [L(tot[i], f"{p}{i}", **{f"{p}{j}_{i}": 1 for j in range(len(postes))}) for i in n]]
    ex_ = [f"{mois[i]} : " + " + ".join(I(m[i]) for _, m in postes if m[i]) + f" = {EI(tot[i])}." for i in n]
    return P("Calculer les décaissements", titre, consigne, ["Dépense"] + mois, lg, A_DEC, ex_, S_REGLES), tot


def budget(titre, mois, debut, enc, dec, p="b", pe=None, pd=None, consigne="Complète le budget, en euros. Un montant négatif s'écrit avec le signe −."):
    """pe, pd : préfixes des totaux déjà calculés (à recopier) ; sinon les totaux sont donnés."""
    n = range(len(mois))
    fin, d = [], debut
    for i in n:
        d = round(d + enc[i] - dec[i], 2)
        fin.append(d)
    deb = [debut] + fin[:-1]
    def tot(v, q, i, c):
        return L(v[i], f"{p}{c}{i}", **{f"{q}{i}": 1}) if q else I(v[i])
    def sol(i):
        co, cs = {}, 0
        for v, q, c, s in ((enc, pe, "e", 1), (dec, pd, "d", -1)):
            if q:
                co[f"{p}{c}{i}"] = s
            else:
                cs += s * v[i]
        return L(enc[i] - dec[i], f"{p}s{i}", cs, **co)
    lg = [["Total des encaissements"] + [tot(enc, pe, i, "e") for i in n], ["Total des décaissements"] + [tot(dec, pd, i, "d") for i in n], ["Solde du mois"] + [sol(i) for i in n],
          ["Trésorerie début de mois"] + [I(debut)] + [L(deb[i], f"{p}o{i}", **{f"{p}f{i-1}": 1}) for i in n if i],
          ["Trésorerie fin de mois"] + [L(fin[i], f"{p}f{i}", 0 if i else debut, **({f"{p}s{i}": 1} | ({f"{p}o{i}": 1} if i else {}))) for i in n]]
    ex_ = [f"{mois[i]} : {I(enc[i])} − {I(dec[i])} = {I(enc[i] - dec[i])} ; {I(deb[i])} {'+' if enc[i] >= dec[i] else '−'} {I(abs(enc[i] - dec[i]))} = {EI(fin[i])}." for i in n]
    return P("Budget de trésorerie", titre, consigne, ["Ligne"] + mois, lg, A_BUD, ex_, S_EX), fin


def ex1():
    v = [18000, 21000, 24000, 20000]
    e, _ = encaisse("Les encaissements", ["Avril", "Mai", "Juin"], v, 40)
    return EX(1, "Calculer les encaissements", "azur", "Les clients paient 40 % le mois de la vente et 60 % le mois suivant. Tu prévois l'argent qui va entrer.", [tab("Les ventes TTC", ["Mars", "Avril", "Mai", "Juin"], [[EI(x) for x in v]])],
        [e, vf("Encaissement", [("Une vente de juin est encaissée en entier en juin.", 0), ("On utilise les montants TTC.", 1), ("60 % des ventes de juin seront encaissées en juillet.", 1)], A_ENC, ["20 000 × 60 ÷ 100 = 12 000 € entreront en juillet."], S_PIEGES)])


def ex2():
    o = [("Loyer de mai : 1 800 € TTC, payé le 5 mai", "Oui", 1800), ("Dotation aux amortissements de mai : 400 €", "Non", 0), ("Facture reçue en mai, payée en juin : 2 300 € TTC", "Non", 0), ("TVA d'avril, payée en mai : 1 950 €", "Oui", 1950), ("Ordinateur payé en mai : 1 000 € HT, soit 1 200 € TTC", "Oui", 1200), ("Salaires de mai, payés le 31 mai : 8 600 €", "Oui", 8600)]
    return EX(1, "Dans le budget ou pas ?", "lumen", "La gérante t'a laissé une liste de dépenses. Tu gardes seulement celles qui font sortir de l'argent en mai.", [],
        [P("Choisir les décaissements", "Le tri", "Faut-il l'inscrire dans le budget de mai ? Pour quel montant ? Écris 0 si non.", ["Dépense", "Dans le budget de mai ?", "Montant (€)"], [[t, C(r, OUI_NON, True), L(m, f"m{i}")] for i, (t, r, m) in enumerate(o)], A_DEC,
           ["L'amortissement est une charge non décaissée : aucun argent ne sort.", "La facture payée en juin ira dans le budget de juin.", "L'ordinateur : on prend le TTC, 1 200 €."], S_REGLES, True),
         P("Choisir les décaissements", "Le total", "Additionne les dépenses retenues.", ["Calcul", "Montant (€)"], [["Total des décaissements de mai", L(13550, m0=1, m1=1, m2=1, m3=1, m4=1, m5=1)]], "Seulement les dépenses de mai.", ["1 800 + 1 950 + 1 200 + 8 600 = 13 550 €."], S_METH)])


def ex3():
    b, f = budget("Le budget du trimestre", ["Avril", "Mai", "Juin"], 6200, [14500, 12300, 16800], [13100, 17400, 12900])
    return EX(1, "Reporter la trésorerie", "opale", "Les encaissements et les décaissements du trimestre sont déjà calculés. Il te reste à trouver la trésorerie de chaque fin de mois.", [],
        [b, P("Lire un budget", "La lecture", "Réponds.", ["Question", "Réponse"], [["Mois où il sort plus d'argent qu'il n'en entre", C("Mai", ["Avril", "Mai", "Juin"], True)], ["Mois où la trésorerie de fin est la plus basse", C("Mai", ["Avril", "Mai", "Juin"], True)], ["La trésorerie est-elle négative un mois ?", C("Non", OUI_NON, True)]], "Regarde le signe du solde, puis la dernière ligne.", ["En mai, le solde est négatif (−5 100 €), mais la trésorerie de fin reste positive (2 500 €)."], S_VOCA, True)])


def ex4():
    d, t = decaisse("Les décaissements", ["Avril", "Mai", "Juin"], [("Achats", [12000, 13200, 11400]), ("Salaires", [9500] * 3), ("Loyer", [1500] * 3), ("TVA à payer", [1850, 2100, 1700]), ("Assurance", [0, 960, 0])])
    return EX(2, "Calculer les décaissements", "lacombe", "Tu prépares la partie « argent qui sort » du budget du deuxième trimestre 2027.",
        [tab("Factures et TVA", ["Mois", "Achats TTC du mois", "TVA à décaisser du mois"], [["Mars", EI(12000), EI(1850)], ["Avril", EI(13200), EI(2100)], ["Mai", EI(11400), EI(1700)], ["Juin", EI(12600), EI(1900)]]), lst("Les règles de paiement", "Achats : payés le mois suivant.", "TVA : payée le mois suivant.", "Salaires : 9 500 € par mois, payés en fin de mois.", "Loyer : 1 500 € TTC par mois.", "Assurance de l'année : 960 €, payée en mai.", "Amortissement du four : 300 € par mois.")],
        [d, P("Charge non décaissée", "L'amortissement", "Réponds.", ["Question", "Réponse"], [["L'amortissement du four est-il dans le budget ?", C("Non", OUI_NON, True)], ["Pourquoi ?", C("Aucun argent ne sort", ["Aucun argent ne sort", "Le four est trop vieux", "Il est payé par le client"])]], A_DEC, ["C'est une charge non décaissée."], S_PIEGES)])


def ex5():
    mo = ["Septembre", "Octobre", "Novembre"]
    e, te = encaisse("Les encaissements", mo, [30000, 36000, 42000, 48000], 50)
    b, f = budget("Le budget", mo, 5400, te, [31200, 35200, 39100], pe="e")
    return EX(2, "Construire un budget", "maelle", "Avant Noël, la chocolaterie prépare son budget de trésorerie. Les clients paient 50 % le mois de la vente et 50 % le mois suivant.",
        [tab("Les ventes TTC", ["Août"] + mo, [[EI(x) for x in (30000, 36000, 42000, 48000)]]), tab("Les décaissements prévus", mo, [[EI(x) for x in (31200, 35200, 39100)]]), chp("Au 1er septembre", ["Trésorerie", EI(5400)])], [e, b])


def ex6():
    b, f = budget("Le budget", ["Octobre", "Novembre", "Décembre"], 4000, [22000, 19500, 24000], [20500, 27300, 21000])
    s = [("Demander un découvert autorisé à la banque", "Oui"), ("Relancer les clients pour être payé plus vite", "Oui"), ("Décaler un achat au mois de décembre", "Oui"), ("Payer les fournisseurs plus tôt", "Non"), ("Supprimer l'amortissement du budget", "Non")]
    return EX(2, "Repérer un problème de trésorerie", "montel", "Le gérant veut savoir s'il aura assez d'argent jusqu'à la fin de l'année.", [],
        [b, P("Lire un budget", "Le problème", "Analyse le budget.", ["Question", "Réponse"], [["Mois où la trésorerie devient négative", C("Novembre", ["Octobre", "Novembre", "Décembre"], True)], ["Somme qui manque à la fin de ce mois (€)", L(2300, bf1=-1)], ["La trésorerie redevient-elle positive en décembre ?", C("Oui", OUI_NON, True)]], "Regarde la dernière ligne du budget.", ["Fin novembre : −2 300 €. Fin décembre : 700 €."], S_VOCA, True),
         choix("Proposer des solutions", "Les solutions", "Cette idée aide-t-elle à passer le mois de novembre ?", ["Idée", "Utile ?"], s, OUI_NON, "Il faut faire entrer l'argent plus tôt, ou le faire sortir plus tard.", ["Payer plus tôt aggrave le problème.", "L'amortissement n'est pas dans un budget de trésorerie : il n'y a rien à supprimer."], "D12 · Fiche élève, parties 1 et 3 (les solutions)", True)])


def ex7():
    mo, enc, h = ["Avril", "Mai", "Juin"], [31000, 28500, 33000], [29400, 26800, 27600]
    a, fa = budget("La machine payée en une fois, en mai", mo, 9600, enc, [29400, 41200, 27600], "a")
    b, fb = budget("La machine payée en deux fois, en mai et en juin", mo, 9600, enc, [29400, 34000, 34800], "z", consigne="Les décaissements tiennent compte des deux paiements. Complète le budget, en euros.")
    assert fa[1] < 0 < min(fb)
    return EX(2, "Payer en une ou deux fois ?", "morvan", "L'ébénisterie veut acheter une machine à 14 400 € TTC. Le fournisseur accepte un paiement en deux fois égales. Tu compares les deux solutions.", [tab("Prévisions sans la machine", ["Ligne"] + mo, [["Encaissements"] + [EI(x) for x in enc], ["Décaissements"] + [EI(x) for x in h]]), chp("Au 1er avril", ["Trésorerie", EI(9600)])],
        [P("Prévoir un paiement", "Le paiement en deux fois", "Prépare le calcul.", ["Question", "Montant (€)"], [["Chaque paiement", L(7200)], ["Décaissements de mai avec un paiement", L(34000)], ["Décaissements de juin avec un paiement", L(34800)]], "14 400 € en deux parts égales.", ["14 400 ÷ 2 = 7 200 €.", "26 800 + 7 200 = 34 000 €.", "27 600 + 7 200 = 34 800 €."], S_EX), a, b,
         P("Choisir une solution", "Le conseil", "Réponds au gérant.", ["Question", "Réponse"], [["Solution à conseiller", C("Payer en deux fois", ["Payer en une fois", "Payer en deux fois"], True)], ["Pourquoi ?", C("La trésorerie reste positive chaque mois", ["La trésorerie reste positive chaque mois", "La machine coûte moins cher", "Les ventes augmentent"])], ["La trésorerie de fin juin change-t-elle ?", C("Non", OUI_NON, True)]], "Compare les trésoreries de fin mai, puis de fin juin.", [f"Fin mai : {EI(fa[1])} en une fois, {EI(fb[1])} en deux fois.", f"Fin juin : {EI(fa[2])} dans les deux cas, car la machine est entièrement payée."], S_EX, True)])


def ex8():
    mo = ["Octobre", "Novembre", "Décembre"]
    e, te = encaisse("Les encaissements", mo, [45000, 48000, 52000, 40000], 40)
    d, td = decaisse("Les décaissements", mo, [("Achats", [18000, 19200, 21600]), ("Salaires", [17500] * 3), ("Loyer", [2400] * 3), ("TVA à payer", [4100, 4300, 4700]), ("Imprimante", [0, 12000, 0])])
    b, f = budget("Le budget du trimestre", mo, 3100, te, td, pe="e", pd="d")
    assert min(f) > 0
    return EX(3, "Le budget complet d'un trimestre", "graphea", "Tu construis seul(e) le budget de trésorerie du quatrième trimestre 2027. Attention : une information de la liste ne sert pas.",
        [tab("Ventes, achats et TVA", ["Mois", "Ventes TTC", "Achats TTC", "TVA à décaisser"], [["Septembre", EI(45000), EI(18000), EI(4100)], ["Octobre", EI(48000), EI(19200), EI(4300)], ["Novembre", EI(52000), EI(21600), EI(4700)], ["Décembre", EI(40000), EI(17000), EI(3900)]]), lst("Les informations", "Trésorerie au 1er octobre : 3 100 €.", "Clients : 40 % le mois de la vente, 60 % le mois suivant.", "Achats et TVA : payés le mois suivant.", "Salaires : 17 500 € par mois. Loyer : 2 400 € TTC par mois.", "Imprimante payée en novembre : 10 000 € HT, soit 12 000 € TTC.", "Amortissement de l'imprimante : 200 € par mois.")],
        [e, d, b, P("Commenter un budget", "Le commentaire", "Réponds au responsable.", ["Question", "Réponse"], [["La trésorerie est-elle négative un mois ?", C("Non", OUI_NON, True)], ["Mois à surveiller", C("Novembre", mo, True)], ["Dépense qui explique la baisse", C("L'imprimante", ["L'imprimante", "Le loyer", "L'amortissement"])]], "Cherche la trésorerie de fin la plus basse.", [f"Fin novembre : {EI(f[1])} seulement, à cause de l'imprimante."], S_METH, True)])


def ex9():
    mo, enc, dec = ["Janvier", "Février", "Mars"], [18000, 19500, 17800], [16900, 18700, 17200]
    b2, f2 = budget("Le budget actualisé", mo, 5200, [18000, 13500, 23800], [16900, 21100, 17200], "n", consigne="Les totaux tiennent compte des deux nouvelles. Complète le budget, en euros.")
    assert f2[1] < 0
    return EX(3, "Deux mauvaises nouvelles", "arlequin", "Le budget du trimestre semblait bon. Fin janvier, deux nouvelles arrivent. Tu mets le budget à jour et tu proposes une solution.",
        [tab("Le premier budget", ["Ligne"] + mo, [["Encaissements"] + [EI(x) for x in enc], ["Décaissements"] + [EI(x) for x in dec], ["Trésorerie fin de mois", EI(6300), EI(7100), EI(7700)]]), chp("Au 1er janvier", ["Trésorerie", EI(5200)]), lst("Les nouvelles", "Le client Théâtre du Port devait payer 6 000 € en février. Il paiera en mars.", "Une machine à coudre est en panne : réparation de 2 000 € HT, soit 2 400 € TTC, à payer en février.")],
        [P("Actualiser un budget", "Les nouveaux totaux", "Corrige les totaux touchés par les nouvelles.", ["Total", "Montant (€)"], [["Encaissements de février", L(13500)], ["Encaissements de mars", L(23800)], ["Décaissements de février", L(21100)]], "L'argent du client change de mois. La réparation s'ajoute, en TTC.", ["19 500 − 6 000 = 13 500 €.", "17 800 + 6 000 = 23 800 €.", "18 700 + 2 400 = 21 100 €."], S_REGLES), b2,
         P("Proposer une solution", "La négociation", "Après une relance, le client accepte de payer 3 000 € en février et 3 000 € en mars.", ["Question", "Réponse"], [["Trésorerie de fin février avec cet accord (€)", L(1700, None, 3000, nf1=1)], ["Le problème est-il réglé ?", C("Oui", OUI_NON, True)], ["Trésorerie de fin mars (€)", L(5300, nf2=1)]], "Ajoute 3 000 € à la fin de février. En mars, le total des paiements du client est le même.", ["−1 300 + 3 000 = 1 700 €.", "Fin mars : le client a payé 6 000 € en tout, donc 5 300 € comme avant."], S_EX, True)])


def ex10():
    mo = ["Avril", "Mai"]
    J = ["Juste", "Charge non décaissée comptée", "Montant HT au lieu de TTC", "Report oublié"]
    e, te = encaisse("Les encaissements", mo, [25000, 30000, 28000], 40)
    d, td = decaisse("Les décaissements corrigés", mo, [("Achats", [14000, 15500]), ("Salaires", [9000, 9000]), ("Établi", [0, 4800])])
    b, f = budget("Le budget corrigé", mo, 8000, te, td, pd="d")
    return EX(3, "Corriger le budget d'un collègue", "barnier", "Nadia a préparé le budget d'avril et de mai. La gérante trouve les chiffres bizarres et te demande de les vérifier.",
        [lst("Les informations exactes", "Trésorerie au 1er avril : 8 000 €.", "Encaissements : 27 000 € en avril, 29 200 € en mai.", "Achats payés : 14 000 € en avril, 15 500 € en mai.", "Salaires : 9 000 € par mois.", "Établi payé en mai : 4 000 € HT, soit 4 800 € TTC.", "Amortissement de l'établi : 150 € par mois."),
         tab("Le budget de Nadia", ["Ligne"] + mo, [["Encaissements", "27 000", "29 200"], ["Achats", "14 000", "15 500"], ["Salaires", "9 000", "9 000"], ["Établi", "0", "4 000"], ["Amortissement", "150", "150"], ["Trésorerie début de mois", "8 000", "8 000"], ["Trésorerie fin de mois", "11 850", "8 550"]])],
        [choix("Contrôler un budget", "Le contrôle", "Que penses-tu de chaque ligne ?", ["Ligne", "Ton avis"], [("Encaissements", J[0]), ("Salaires", J[0]), ("Établi", J[2]), ("Amortissement", J[1]), ("Trésorerie de début mai", J[3])], J, A_DEC + " " + A_BUD, ["L'établi : on paie 4 800 € TTC.", "L'amortissement ne fait sortir aucun argent.", "Le début de mai doit être égal à la fin d'avril."], S_PIEGES, True), d, b])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
