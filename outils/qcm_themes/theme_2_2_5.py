"""Thème 2.2.5 · Établir un état périodique de trésorerie (D12)."""
from commun import Q, distincts, choisir_extras, eur, D

COMPETENCE = "2.2.5"

S_VOCA = "D12 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D12 · Fiche élève, partie 2 « La méthode en 5 étapes »"
S_EX = "D12 · Fiche élève, partie 3 « L'exemple résolu »"
S_REGLES = "D12 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D12 · Fiche élève, partie 5 « Les pièges à éviter »"


def M(s):
    return D(str(s).replace(" ", ""))


# entreprise, secteur, mois (3), trésorerie début, % payé le mois de la vente,
# ventes TTC (mois précédent, M1, M2), achats TTC payés (M1, M2), salaires (M1, M2), TVA à décaisser (M1, M2),
# investissement (bien, montant TTC, payé en M2), dotation aux amortissements mensuelle
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", ("avril", "mai", "juin"), "12 600", 40,
     ("60 000", "55 000", "65 000"), ("21 400", "22 800"), ("18 500", "18 500"), ("4 200", "3 900"), ("une scie à format", "61 200"), "500"),
    ("Cycles Barnier", "magasin de cycles", ("mars", "avril", "mai"), "8 400", 50,
     ("42 000", "48 000", "52 000"), ("19 600", "24 300"), ("11 200", "11 200"), ("3 100", "3 700"), ("un banc de réglage", "45 600"), "300"),
    ("Biscuiterie Lacombe", "biscuiterie", ("septembre", "octobre", "novembre"), "6 200", 30,
     ("38 000", "36 000", "44 000"), ("12 900", "14 600"), ("15 400", "15 400"), ("2 600", "2 400"), ("un four à sole", "28 800"), "360"),
    ("Imprimerie Graphéa", "imprimerie", ("janvier", "février", "mars"), "15 800", 40,
     ("75 000", "70 000", "80 000"), ("28 200", "30 600"), ("24 000", "24 000"), ("5 800", "5 100"), ("un massicot", "68 400"), "600"),
    ("Savonnerie Azur", "savonnerie artisanale", ("mai", "juin", "juillet"), "4 900", 60,
     ("24 000", "26 000", "30 000"), ("8 700", "9 900"), ("9 600", "9 600"), ("1 900", "2 200"), ("une mélangeuse", "25 200"), "240"),
    ("Chocolaterie Maëlle", "chocolaterie", ("octobre", "novembre", "décembre"), "10 300", 50,
     ("46 000", "58 000", "84 000"), ("26 500", "34 800"), ("16 800", "16 800"), ("3 400", "4 600"), ("une tempéreuse", "46 800"), "500"),
    ("Garage Montel", "garage automobile", ("février", "mars", "avril"), "9 700", 70,
     ("50 000", "52 000", "48 000"), ("20 100", "19 400"), ("21 000", "21 000"), ("3 800", "4 000"), ("un pont élévateur", "32 400"), "320"),
    ("Textiles Arlequin", "atelier de couture", ("juin", "juillet", "août"), "5 600", 40,
     ("30 000", "35 000", "25 000"), ("11 300", "12 600"), ("12 400", "12 400"), ("2 300", "2 700"), ("une brodeuse", "22 800"), "280"),
    ("Papeterie Lumen", "magasin de fournitures", ("juillet", "août", "septembre"), "7 800", 60,
     ("28 000", "62 000", "90 000"), ("39 500", "48 200"), ("10 800", "10 800"), ("1 600", "4 900"), ("des rayonnages", "30 000"), "200"),
    ("Atelier Cuir Marin", "maroquinerie", ("novembre", "décembre", "janvier"), "6 900", 50,
     ("32 000", "40 000", "56 000"), ("14 700", "21 300"), ("13 200", "13 200"), ("2 500", "3 300"), ("une machine à coudre le cuir", "34 800"), "260"),
]


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, mois, debut, x, (v0, v1, v2), (a1, a2), (s1, s2), (t1, t2), (bien, inv), dot = e
        debut, v0, v1, v2, a1, a2, s1, s2, t1, t2, inv, dot = map(M, (debut, v0, v1, v2, a1, a2, s1, s2, t1, t2, inv, dot))
        px = D(x) / 100
        enc1 = v0 * (1 - px) + v1 * px
        enc2 = v1 * (1 - px) + v2 * px
        dec1 = a1 + s1 + t1
        dec2 = a2 + s2 + t2 + inv
        solde1, solde2 = enc1 - dec1, enc2 - dec2
        fin1 = debut + solde1
        fin2 = fin1 + solde2
        assert fin2 < 0 < fin1, (nom, fin1, fin2)
        fin2_deux_fois = fin1 + enc2 - (dec2 - inv / 2)
        m0 = {"avril": "mars", "mars": "février", "septembre": "août", "janvier": "décembre", "mai": "avril", "octobre": "septembre",
              "février": "janvier", "juin": "mai", "juillet": "juin", "novembre": "octobre"}[mois[0]]
        donnees = [["Trésorerie au début de " + mois[0], eur(debut)],
                   ["Ventes TTC", f"{m0} {eur(v0)} · {mois[0]} {eur(v1)} · {mois[1]} {eur(v2)}"],
                   ["Conditions de règlement des clients", f"{x} % le mois de la vente, {100 - x} % le mois suivant"],
                   ["Achats TTC payés", f"{mois[0]} {eur(a1)} · {mois[1]} {eur(a2)}"],
                   ["Salaires", f"{eur(s1)} par mois" if s1 == s2 else f"{mois[0]} {eur(s1)} · {mois[1]} {eur(s2)}"],
                   ["TVA à décaisser (CA3 du mois précédent)", f"{mois[0]} {eur(t1)} · {mois[1]} {eur(t2)}"],
                   ["Investissement", f"{bien} : {eur(inv)} TTC, payé en une fois en {mois[1]}"],
                   ["Dotation aux amortissements", f"{eur(dot)} par mois"]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. Tu prépares le budget de trésorerie de {mois[0]} et {mois[1]} "
                    "pour savoir si l'entreprise aura assez d'argent chaque mois.")

        q_enc1 = Q("Encaissements clients",
                   f"Quel est le total des encaissements de {mois[0]} ?",
                   eur(enc1),
                   distincts(eur(enc1), [eur(v1), eur(v0 * px + v1 * (1 - px)), eur(v1 * px), eur(v0), eur(v0 + v1)]),
                   f"{100 - x} % des ventes de {m0} ({eur(v0)} × {100 - x} % = {eur(v0 * (1 - px))}) + {x} % des ventes de {mois[0]} "
                   f"({eur(v1)} × {x} % = {eur(v1 * px)}) = {eur(enc1)}.",
                   S_EX)
        q_enc2 = Q("Encaissements clients",
                   f"Quel est le total des encaissements de {mois[1]} ?",
                   eur(enc2),
                   distincts(eur(enc2), [eur(v2), eur(v1 * px + v2 * (1 - px)), eur(enc1), eur(v1 + v2), eur(v2 * px)]),
                   f"{100 - x} % de {eur(v1)} + {x} % de {eur(v2)} = {eur(v1 * (1 - px))} + {eur(v2 * px)} = {eur(enc2)}. "
                   "Piège : encaisser toute la vente le mois de la facture.",
                   S_PIEGES)
        q_dec1 = Q("Décaissements du mois",
                   f"Quel est le total des décaissements de {mois[0]} ?",
                   eur(dec1),
                   distincts(eur(dec1), [eur(dec1 + dot), eur(a1 + s1), eur(dec1 + inv), eur(dec1 - t1 + dot)]),
                   f"{eur(a1)} + {eur(s1)} + {eur(t1)} = {eur(dec1)}. On n'inscrit pas l'amortissement ({eur(dot)}) : aucun argent ne sort.",
                   S_METH)
        q_dec2 = Q("Décaissements du mois",
                   f"Quel est le total des décaissements de {mois[1]} ?",
                   eur(dec2),
                   distincts(eur(dec2), [eur(dec2 - inv), eur(dec2 + dot), eur(dec2 - inv / 2), eur(dec2 - t2)]),
                   f"{eur(a2)} + {eur(s2)} + {eur(t2)} + {bien} {eur(inv)} = {eur(dec2)}.",
                   S_METH)
        q_fin1 = Q("Trésorerie fin de mois",
                   f"Quelle est la trésorerie à la fin de {mois[0]} ?",
                   eur(fin1),
                   distincts(eur(fin1), [eur(solde1), eur(debut - solde1), eur(fin1 + dot), eur(debut + enc1), eur(fin1 - debut * 2)]),
                   f"Fin de mois = début + encaissements − décaissements = {eur(debut)} + {eur(enc1)} − {eur(dec1)} = {eur(fin1)}.",
                   S_EX)
        q_fin2 = Q("Trésorerie fin de mois",
                   f"Quelle est la trésorerie à la fin de {mois[1]} ?",
                   eur(fin2),
                   distincts(eur(fin2), [eur(solde2), eur(debut + solde2), eur(fin2 + inv), eur(-fin2), eur(fin2_deux_fois)]),
                   f"Début de {mois[1]} = fin de {mois[0]} = {eur(fin1)}. {eur(fin1)} + {eur(enc2)} − {eur(dec2)} = {eur(fin2)} : la trésorerie devient négative.",
                   S_EX)
        q_sol = Q("Proposer une solution",
                  f"La trésorerie de fin {mois[1]} est négative. Quelle solution peux-tu proposer ?",
                  f"Payer {bien} en deux fois ({mois[1]} et {mois[2]}) : la fin {mois[1]} passe à {eur(fin2_deux_fois)}",
                  ["Supprimer la TVA à décaisser du mois", "Ne plus inscrire les salaires dans le budget",
                   "Inscrire l'amortissement en encaissement"],
                  f"Solution du cours : payer la machine en deux fois. {eur(fin2)} + {eur(inv / 2)} = {eur(fin2_deux_fois)}. "
                  "On peut aussi demander un découvert autorisé.",
                  S_EX)
        q_amort = Q("Charge non décaissée",
                    f"Faut-il inscrire la dotation aux amortissements ({eur(dot)}) dans le budget de trésorerie ?",
                    "Non : c'est une charge, mais aucun argent ne sort",
                    ["Oui, en décaissement chaque mois", "Oui, en encaissement", "Oui, mais seulement en fin d'année"],
                    "Piège : inscrire la dotation aux amortissements. C'est une charge non décaissée.", S_PIEGES)
        q_ttc = Q("Montants TTC",
                  f"Le prix de {bien} est de {eur(inv / D('1.2'))} HT. Quel montant inscris-tu dans le budget ?",
                  f"{eur(inv)} TTC : ce qui est vraiment payé",
                  [f"{eur(inv / D('1.2'))} HT", f"{eur(inv / D('1.2') * D('0.2'))} de TVA seulement", "Rien : c'est un investissement"],
                  "Règle : le budget utilise les montants TTC, vraiment payés.", S_REGLES)
        q_report = Q("Report de la trésorerie",
                     f"Quelle est la trésorerie au début de {mois[1]} ?",
                     f"{eur(fin1)} : la trésorerie de fin de {mois[0]}",
                     [f"{eur(debut)} : la trésorerie du début de {mois[0]}", "0 € : on repart de zéro chaque mois", f"{eur(solde1)} : le solde de {mois[0]}"],
                     "Piège : oublier de reporter la trésorerie. La fin d'un mois = le début du mois suivant.", S_PIEGES)
        q_tva = Q("TVA à décaisser",
                  f"Pourquoi inscrit-on {eur(t1)} de TVA à décaisser en {mois[0]} ?",
                  f"C'est la TVA du mois précédent, payée en {mois[0]} avec la CA3",
                  ["C'est la TVA collectée sur les ventes du mois", "C'est la TVA de l'investissement", "C'est une charge non décaissée"],
                  "Piège : oublier la TVA à décaisser. La TVA du mois précédent est payée ce mois-ci (CA3).", S_PIEGES)
        q_budget = Q("Budget de trésorerie",
                     "À quoi sert le budget de trésorerie ?",
                     "À prévoir, mois par mois, l'argent qui entre et qui sort, pour savoir si l'entreprise aura assez d'argent",
                     ["À calculer le bénéfice de l'année", "À lister les factures des fournisseurs", "À calculer la TVA collectée"],
                     "Budget de trésorerie : tableau qui prévoit l'argent qui entre et qui sort, mois par mois.", S_VOCA)
        q_solde = Q("Solde du mois",
                    f"Quel est le solde de {mois[0]} ?",
                    eur(solde1),
                    distincts(eur(solde1), [eur(fin1), eur(-solde1), eur(enc1 + dec1), eur(solde1 - dot)]),
                    f"Solde du mois = encaissements − décaissements = {eur(enc1)} − {eur(dec1)} = {eur(solde1)}.", S_METH)
        pool = [q_amort, q_ttc, q_report, q_tva, q_budget, q_solde]
        extras = choisir_extras(pool, i, 3)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_enc1, q_enc2, q_dec1, q_dec2, q_fin1, q_fin2, q_sol] + extras})
    return sortie
