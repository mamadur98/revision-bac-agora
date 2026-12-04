"""Thème 2.2.6 · Rendre compte de l'équilibre financier et de la situation économique (D13 et D14)."""
from commun import Q, distincts, choisir_extras, eur, nombre, D, arrondi

COMPETENCE = "2.2.6"

B_VOCA = "D13 · Fiche élève, partie 1 « Le vocabulaire »"
B_METH = "D13 · Fiche élève, partie 2 « La méthode en 4 étapes »"
B_EX = "D13 · Fiche élève, partie 3 « L'exemple résolu »"
B_PIEGES = "D13 · Fiche élève, partie 5 « Les pièges à éviter »"
R_VOCA = "D14 · Fiche élève, partie 1 « Le vocabulaire »"
R_FORM = "D14 · Fiche élève, partie 4 « Les formules »"
R_EX = "D14 · Fiche élève, partie 3 « L'exemple résolu »"
R_PIEGES = "D14 · Fiche élève, partie 5 « Les pièges à éviter »"


def M(s):
    return D(str(s).replace(" ", ""))


# entreprise, secteur, bilan au 31/12/2026 : capitaux propres, emprunts, actif immobilisé net (valeur brute),
# stocks, créances clients, dettes d'exploitation, découvert ;
# compte de résultat : CA 2025, CA 2026, résultat d'exploitation 2026, intérêts d'emprunt, impôt ;
# investissement envisagé (bien, prix, durée d'amortissement)
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", ("96 000", "24 000", "72 000", "110 000"), ("38 000", "41 000", "52 000", "0"),
     ("500 000", "520 000", "24 600", "1 100", "5 900"), ("une scie à format", "18 000", 5)),
    ("Biscuiterie Lacombe", "biscuiterie", ("64 000", "30 000", "58 000", "95 000"), ("12 000", "34 000", "40 000", "0"),
     ("400 000", "430 000", "18 300", "1 300", "4 250"), ("un four à sole", "20 000", 5)),
    ("Cycles Barnier", "magasin de cycles", ("52 000", "10 000", "31 000", "48 000"), ("46 000", "8 000", "52 000", "3 000"),
     ("380 000", "361 000", "9 400", "400", "2 250"), ("un banc de réglage", "12 000", 4)),
    ("Imprimerie Graphéa", "imprimerie", ("118 000", "40 000", "104 000", "160 000"), ("26 000", "58 000", "61 000", "0"),
     ("600 000", "660 000", "41 500", "1 800", "9 925"), ("un massicot", "30 000", 6)),
    ("Savonnerie Azur", "savonnerie artisanale", ("41 000", "12 000", "33 000", "50 000"), ("18 000", "9 000", "20 000", "0"),
     ("200 000", "230 000", "15 200", "500", "3 675"), ("une mélangeuse", "9 000", 3)),
    ("Garage Montel", "garage automobile", ("74 000", "20 000", "70 000", "120 000"), ("42 000", "38 000", "50 000", "8 000"),
     ("480 000", "456 000", "11 800", "900", "2 725"), ("un pont élévateur", "16 000", 8)),
    ("Chocolaterie Maëlle", "chocolaterie", ("88 000", "16 000", "61 000", "90 000"), ("30 000", "27 000", "43 000", "0"),
     ("450 000", "495 000", "33 900", "700", "8 300"), ("une tempéreuse", "25 000", 5)),
    ("Textiles Arlequin", "atelier de couture", ("47 000", "18 000", "42 000", "70 000"), ("21 000", "16 000", "36 000", "2 000"),
     ("300 000", "315 000", "10 600", "800", "2 450"), ("une brodeuse", "14 000", 7)),
    ("Papeterie Lumen", "magasin de fournitures", ("58 000", "8 000", "28 000", "45 000"), ("49 000", "11 000", "51 000", "0"),
     ("520 000", "546 000", "19 800", "300", "4 875"), ("des rayonnages", "10 000", 10)),
    ("Atelier Cuir Marin", "maroquinerie", ("39 000", "14 000", "36 000", "60 000"), ("19 000", "12 000", "25 000", "0"),
     ("250 000", "240 000", "8 100", "600", "1 875"), ("une machine à coudre le cuir", "12 000", 4)),
]


def taux(n, n1):
    return arrondi((n - n1) / n1 * 100, 1)


def signe(x):
    return ("+" if x > 0 else "") + nombre(x, 1) + " %"


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, (cp, emp, ai, ai_brut), (st, cr, de, dec), (ca1, ca2, rex, inter, impot), (bien, prix, duree) = e
        cp, emp, ai, ai_brut, st, cr, de, dec, ca1, ca2, rex, inter, impot, prix = map(M, (cp, emp, ai, ai_brut, st, cr, de, dec,
                                                                                         ca1, ca2, rex, inter, impot, prix))
        rs = cp + emp
        fr = rs - ai
        bfr = st + cr - de
        treso = fr - bfr
        dispo = treso + dec
        assert dispo >= 0, nom
        rnet = rex - inter - impot
        t_ca = taux(ca2, ca1)
        dot = prix / duree
        assert dot == dot.to_integral_value(), nom
        donnees = [["Bilan au 31/12/2026 (grandes masses)",
                    [f"Capitaux propres : {eur(cp)}", f"Emprunts à long terme : {eur(emp)}",
                     f"Actif immobilisé : {eur(ai)} en valeur nette ({eur(ai_brut)} en valeur d'achat)",
                     f"Stocks : {eur(st)}", f"Créances clients : {eur(cr)}", f"Dettes d'exploitation : {eur(de)}",
                     f"Disponibilités : {eur(dispo)}", f"Découvert bancaire : {eur(dec)}"]],
                   ["Compte de résultat", [f"Chiffre d'affaires HT : 2025 {eur(ca1)} · 2026 {eur(ca2)}",
                                           f"Résultat d'exploitation 2026 : {eur(rex)}",
                                           f"Intérêts d'emprunt 2026 : {eur(inter)} · impôt : {eur(impot)}"]]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. Le gérant te demande de rendre compte de l'équilibre financier "
                    "et de la situation économique de l'entreprise pour 2026.")

        q_fr = Q("Fonds de roulement",
                 "Quel est le fonds de roulement (FR) ?",
                 eur(fr),
                 distincts(eur(fr), [eur(cp - ai), eur(rs - ai_brut), eur(rs + dec - ai), eur(rs), eur(fr + emp + 1000)]),
                 f"FR = ressources stables − actif immobilisé = ({eur(cp)} + {eur(emp)}) − {eur(ai)} = {eur(fr)}. "
                 "Pièges : oublier l'emprunt ; prendre la valeur d'achat au lieu de la valeur nette.",
                 B_EX)
        q_bfr = Q("Besoin en fonds de roulement",
                  "Quel est le besoin en fonds de roulement (BFR) ?",
                  eur(bfr),
                  distincts(eur(bfr), [eur(st + cr + dispo - de), eur(st + cr), eur(st + cr - de - dec), eur(de - st - cr), eur(bfr + 1000)]),
                  f"BFR = (stocks + créances) − dettes d'exploitation = ({eur(st)} + {eur(cr)}) − {eur(de)} = {eur(bfr)}. "
                  "Piège : mettre les disponibilités dans le BFR.",
                  B_EX)
        q_treso = Q("Trésorerie nette",
                    "Quelle est la trésorerie nette ?",
                    eur(treso),
                    distincts(eur(treso), [eur(fr + bfr), eur(-treso), eur(dispo + dec), eur(treso + dec * 2 + 500), eur(bfr - fr)]),
                    f"Trésorerie = FR − BFR = {eur(fr)} − {eur(bfr)} = {eur(treso)}. Vérification : disponibilités − découvert = "
                    f"{eur(dispo)} − {eur(dec)} = {eur(treso)}.",
                    B_METH)
        if fr > 0 and treso > 0:
            bonne = "Oui : le FR est positif et couvre le BFR, la trésorerie est positive"
            faux = ["Non : le FR ne couvre pas le BFR, la trésorerie est négative", "Non : il faudrait que le BFR soit plus grand que le FR",
                    "On ne peut pas savoir sans le chiffre d'affaires"]
        elif fr > 0:
            bonne = "Pas tout à fait : le FR est positif, mais il ne couvre pas tout le BFR, la trésorerie est négative"
            faux = ["Oui : le FR couvre le BFR, la trésorerie est positive", "Non : les ressources stables ne financent pas les immobilisations",
                    "On ne peut pas savoir sans le chiffre d'affaires"]
        else:
            bonne = "Non : les ressources stables ne financent même pas les immobilisations"
            faux = ["Oui : le FR couvre le BFR", "Oui : la trésorerie est positive", "On ne peut pas savoir sans le chiffre d'affaires"]
        q_equi = Q("Équilibre financier",
                   f"L'entreprise {nom} est-elle équilibrée financièrement ?", bonne, faux,
                   "Équilibre : le FR finance les immobilisations et couvre le BFR, la trésorerie est positive.", B_VOCA)
        fr_comptant = fr - prix
        q_invest = Q("Effet d'un investissement",
                     f"{nom} achète {bien} à {eur(prix)}, payé comptant avec sa trésorerie. Que devient le FR ?",
                     f"Il baisse de {eur(prix)} : {eur(fr_comptant)}",
                     [f"Il ne change pas : {eur(fr)}", f"Il augmente : {eur(fr + prix)}", f"Il baisse de moitié : {eur(fr / 2)}"],
                     f"L'actif immobilisé augmente de {eur(prix)} sans ressource stable en face : FR = {eur(fr)} − {eur(prix)} = {eur(fr_comptant)}. "
                     "Financé par un emprunt, le FR ne changerait pas. Règle d'or : un investissement durable se finance par une ressource durable.",
                     B_EX)
        q_rnet = Q("Résultat net",
                   "Quel est le résultat net de 2026 ?",
                   eur(rnet),
                   distincts(eur(rnet), [eur(rex), eur(rex - impot), eur(rex + inter - impot), eur(rex - inter), eur(rnet + 1000)]),
                   f"Résultat net = résultat d'exploitation + résultat financier − impôt = {eur(rex)} − {eur(inter)} − {eur(impot)} = {eur(rnet)}. "
                   "Piège : oublier les intérêts d'emprunt et l'impôt.",
                   R_FORM)
        mauvais_taux = arrondi((ca2 - ca1) / ca2 * 100, 1)
        q_taux = Q("Taux d'évolution",
                   "Quel est le taux d'évolution du chiffre d'affaires entre 2025 et 2026 ?",
                   signe(t_ca),
                   distincts(signe(t_ca), [signe(mauvais_taux), signe(-t_ca), signe(t_ca * 10), signe(t_ca + 1)]),
                   f"({eur(ca2)} − {eur(ca1)}) ÷ {eur(ca1)} × 100 = {signe(t_ca)}. Piège : diviser par l'année N au lieu de N-1.",
                   R_EX)
        q_dot = Q("Dotation aux amortissements",
                  f"{bien[0].upper() + bien[1:]} coûte {eur(prix)} et s'amortit sur {duree} ans. Quelle est la dotation annuelle ?",
                  eur(dot),
                  distincts(eur(dot), [eur(prix), eur(prix / (duree + 1)), eur(prix * duree), eur(prix / 10), eur(dot * 2)]),
                  f"Dotation annuelle = valeur du bien ÷ durée = {eur(prix)} ÷ {duree} = {eur(dot)}. Aucun argent ne sort : c'est une charge non décaissée.",
                  R_FORM)
        q_benef = Q("Résultat et trésorerie",
                    f"Un collègue dit : « {nom} a fait un bénéfice, donc elle a cet argent en banque. » A-t-il raison ?",
                    "Non : amortissements, provisions, clients pas encore payés… résultat et trésorerie sont différents",
                    ["Oui : le bénéfice est toujours sur le compte bancaire", "Oui, mais seulement en fin d'année",
                     "Non : un bénéfice est toujours une perte de trésorerie"],
                    "Piège : croire qu'un bénéfice, c'est de l'argent en banque. Le résultat va dans les capitaux propres ; la trésorerie, c'est FR − BFR.",
                    R_PIEGES)
        q_decouvert = Q("Découvert",
                        "Où classe-t-on le découvert bancaire dans le bilan en grandes masses ?",
                        "Avec les dettes de trésorerie : ce n'est pas une ressource stable",
                        ["Dans les ressources stables, avec les emprunts", "Dans le BFR, avec les créances", "Dans l'actif immobilisé"],
                        "Concours bancaires courants : le découvert est une dette de trésorerie, pas une ressource stable.", B_PIEGES)
        q_photo = Q("Bilan et compte de résultat",
                    "Quelle est la différence entre le bilan et le compte de résultat ?",
                    "Le bilan est une photo du patrimoine à une date ; le compte de résultat est le film de l'année",
                    ["Ils montrent exactement la même chose", "Le bilan donne le bénéfice ; le compte de résultat, les dettes",
                     "Le compte de résultat est une photo à une date"],
                    "Compte de résultat : le film de l'année (produits − charges). Bilan : une photo à une date (actif, passif).", R_VOCA)
        q_ht = Q("Chiffre d'affaires",
                 "Le chiffre d'affaires du compte de résultat est-il TTC ou HT ?",
                 "Hors taxes : le compte de résultat est hors taxes",
                 ["TTC : c'est ce que paient les clients", "TTC, sauf pour les services", "Cela dépend du mois"],
                 "Piège : prendre le chiffre d'affaires TTC. Le compte de résultat est hors taxes.", R_PIEGES)
        rex_monte = "baisse" if ca2 < ca1 else "monte"
        q_comment = Q("Commenter",
                      f"Le chiffre d'affaires de {nom} {rex_monte} ({signe(t_ca)}). Que faut-il regarder aussi pour commenter le résultat ?",
                      "L'évolution des charges : un CA qui monte ne donne pas toujours un bénéfice qui monte",
                      ["Rien d'autre : le CA suffit", "Le nombre de clients seulement", "La TVA collectée"],
                      "Piège : croire qu'un CA qui monte donne toujours un bénéfice qui monte. On regarde aussi les charges.", R_PIEGES)
        pool = [q_benef, q_decouvert, q_photo, q_ht, q_comment]
        extras = choisir_extras(pool, i, 2)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_fr, q_bfr, q_treso, q_equi, q_invest, q_rnet, q_taux, q_dot] + extras})
    return sortie
