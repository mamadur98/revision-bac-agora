"""Dossier 14 · Rendre compte de la situation économique de l'organisation : 10 QCM, un compte de résultat par entreprise fictive."""
from commun import Q, distincts, choisir_extras, eur, nombre, D, arrondi

COMPETENCE = "2.2.6"

VOCA = "D14 · Fiche élève, partie 1 « Le vocabulaire »"
METH = "D14 · Fiche élève, partie 2 « La méthode en 4 étapes »"
EX = "D14 · Fiche élève, partie 3 « L'exemple résolu »"
FORM = "D14 · Fiche élève, partie 4 « Les formules »"
PIEGES = "D14 · Fiche élève, partie 5 « Les pièges à éviter »"
Q3 = "D14 · Dossier élève, question 3 et fiche élève, partie 4"

# entreprise, secteur, CA HT 2025, CA HT 2026, résultat d'exploitation 2026, intérêts d'emprunt, impôt,
# immobilisation achetée en 2026 (bien, prix, durée en années, premier mois, nombre de mois jusqu'à décembre)
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", "500 000", "520 000", "24 600", "1 100", "5 900", ("une scie à format", "18 000", 5, "septembre", 4)),
    ("Biscuiterie Lacombe", "biscuiterie", "400 000", "430 000", "18 300", "1 300", "4 250", ("un four à sole", "24 000", 5, "mai", 8)),
    ("Cycles Barnier", "magasin de cycles", "380 000", "361 000", "9 400", "400", "2 250", ("un banc de réglage", "12 000", 4, "octobre", 3)),
    ("Imprimerie Graphéa", "imprimerie", "600 000", "660 000", "41 500", "1 800", "9 925", ("un massicot", "36 000", 6, "juillet", 6)),
    ("Savonnerie Azur", "savonnerie artisanale", "200 000", "230 000", "15 200", "500", "3 675", ("une mélangeuse", "9 000", 3, "avril", 9)),
    ("Garage Montel", "garage automobile", "480 000", "456 000", "11 800", "900", "2 725", ("un pont élévateur", "19 200", 8, "juin", 7)),
    ("Chocolaterie Maëlle", "chocolaterie", "450 000", "495 000", "33 900", "700", "8 300", ("une tempéreuse", "30 000", 5, "août", 5)),
    ("Textiles Arlequin", "atelier de couture", "300 000", "315 000", "10 600", "800", "2 450", ("une brodeuse", "16 800", 7, "mars", 10)),
    ("Papeterie Lumen", "magasin de fournitures", "520 000", "546 000", "19 800", "300", "4 875", ("un meuble de caisse", "12 000", 10, "novembre", 2)),
    ("Atelier Cuir Marin", "maroquinerie", "250 000", "240 000", "8 100", "600", "1 875", ("une machine à coudre le cuir", "14 400", 4, "avril", 9)),
]


def M(s):
    return D(s.replace(" ", ""))


def signe(x):
    return ("+" if x > 0 else "") + nombre(x, 1) + " %"


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, ca1, ca2, rex, inter, impot, (bien, prix, duree, mois, nb_mois) = e
        ca1, ca2, rex, inter, impot, prix = map(M, (ca1, ca2, rex, inter, impot, prix))
        charges = ca2 - rex
        rnet = rex - inter - impot
        t_ca = arrondi((ca2 - ca1) / ca1 * 100, 1)
        dot = prix / duree
        dot_mois = dot / 12
        assert dot == dot.to_integral_value() and dot_mois == dot_mois.to_integral_value(), nom
        dot_2026 = dot_mois * nb_mois
        gain = arrondi(rnet / ca2 * 100, 1)
        donnees = [["Compte de résultat simplifié",
                    [f"Chiffre d'affaires HT 2025 : {eur(ca1)}", f"Chiffre d'affaires HT 2026 : {eur(ca2)}",
                     f"Total des charges d'exploitation 2026 : {eur(charges)}", f"Intérêts d'emprunt 2026 : {eur(inter)}",
                     f"Impôt sur les bénéfices 2026 : {eur(impot)}"]],
                   ["Achat de 2026", f"{bien[0].upper() + bien[1:]} : {eur(prix)} HT, début {mois} 2026, amorti sur {duree} ans"]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. Les associés veulent savoir si l'entreprise a bien travaillé en 2026. "
                    "Tu étudies son compte de résultat. Les ventes sont ses seuls produits d'exploitation.")
        q_rex = Q("Résultat d'exploitation", "Quel est le résultat d'exploitation de 2026 ?", eur(rex),
                  distincts(eur(rex), [eur(rnet), eur(ca2 + charges), eur(ca1 - charges), eur(rex - impot)]),
                  f"Résultat d'exploitation = produits − charges de l'activité normale = {eur(ca2)} − {eur(charges)} = {eur(rex)}.", VOCA)
        q_rnet = Q("Résultat net", "Quel est le résultat net de 2026 ?", eur(rnet),
                   distincts(eur(rnet), [eur(rex - impot), eur(rex + inter - impot), eur(rex - inter), eur(rex)]),
                   f"Résultat net = résultat d'exploitation + résultat financier − impôt = {eur(rex)} − {eur(inter)} − {eur(impot)} = {eur(rnet)}. "
                   "Piège : oublier les intérêts d'emprunt et l'impôt.", FORM)
        faux_taux = arrondi((ca2 - ca1) / ca2 * 100, 1)
        q_taux = Q("Taux d'évolution", "Quel est le taux d'évolution du chiffre d'affaires entre 2025 et 2026 ?", signe(t_ca),
                   distincts(signe(t_ca), [signe(faux_taux), signe(-t_ca), signe(t_ca * 10)]),
                   f"({eur(ca2)} − {eur(ca1)}) ÷ {eur(ca1)} × 100 = {signe(t_ca)}. Piège : diviser par l'année N au lieu de N-1.", EX)
        q_dot = Q("Dotation aux amortissements", f"Quelle est la dotation aux amortissements pour une année complète ({bien}) ?", eur(dot),
                  distincts(eur(dot), [eur(prix), eur(prix * duree), eur(prix / 12), eur(dot * 2)]),
                  f"Dotation annuelle = valeur du bien ÷ durée = {eur(prix)} ÷ {duree} = {eur(dot)}.", FORM)
        q_prorata = Q("Dotation de la première année",
                      f"En 2026, le bien sert de {mois} à décembre, soit {nb_mois} mois. Quelle est la dotation de 2026 ?", eur(dot_2026),
                      distincts(eur(dot_2026), [eur(dot), eur(dot_mois), eur(dot - dot_2026), eur(dot_mois * (nb_mois + 1)), eur(prix)]),
                      f"{eur(dot)} par an ÷ 12 = {eur(dot_mois)} par mois ; {eur(dot_mois)} × {nb_mois} mois = {eur(dot_2026)}.", Q3)
        q_gain = Q("Résultat et ventes", "Combien l'entreprise gagne-t-elle (résultat net) sur 100 € de ventes en 2026 ?",
                   f"Environ {nombre(gain, 1)} €",
                   distincts(f"Environ {nombre(gain, 1)} €", [f"Environ {nombre(gain * 10, 1)} €", f"Environ {nombre(arrondi(rex / ca2 * 100, 1), 1)} €",
                                                             f"Environ {nombre(100 - gain, 1)} €"]),
                   f"{eur(rnet)} ÷ {eur(ca2)} × 100 ≈ {nombre(gain, 1)} : environ {nombre(gain, 1)} € gagnés sur 100 € de ventes.", EX)

        q_benef = Q("Résultat et trésorerie", "Un collègue dit : « On a fait un bénéfice, donc on a cet argent en banque. » A-t-il raison ?",
                    "Non : des clients n'ont pas encore payé, par exemple",
                    ["Oui : le bénéfice est versé en banque", "Oui, si le chiffre d'affaires a augmenté aussi",
                     "Non : un bénéfice est une perte de trésorerie"],
                    "Amortissements, provisions, clients pas encore payés : le résultat n'est pas la trésorerie.", PIEGES)
        q_photo = Q("Compte de résultat et bilan", "Quelle est la différence entre le compte de résultat et le bilan ?",
                    "Le compte de résultat est le film de l'année ; le bilan, une photo à une date",
                    ["Le bilan est le film de l'année ; le compte de résultat, une photo à une date",
                     "Le compte de résultat montre les dettes ; le bilan montre les ventes de l'année",
                     "Il n'y en a pas : ils montrent la même chose"],
                    "Compte de résultat : le film de l'année (produits − charges). Bilan : une photo à une date.", VOCA)
        q_ht = Q("Chiffre d'affaires", "Quel chiffre d'affaires inscrit-on dans le compte de résultat ?",
                 "Le montant hors taxes des ventes",
                 ["Le montant TTC payé par les clients", "Le montant des ventes déjà encaissées", "Le montant HT des ventes et des achats"],
                 "Piège : prendre le chiffre d'affaires TTC. Le compte de résultat est hors taxes.", PIEGES)
        q_comment = Q("Commenter", "Un associé dit : « Quand le chiffre d'affaires monte, le bénéfice monte toujours. » Que réponds-tu ?",
                      "C'est faux : il faut aussi regarder l'évolution des charges",
                      ["C'est vrai : le bénéfice suit toujours les ventes", "C'est vrai, si l'entreprise n'a pas d'emprunt",
                       "C'est faux : le bénéfice baisse quand les ventes montent"],
                      "Piège : croire qu'un CA qui monte donne toujours un bénéfice qui monte. On regarde aussi l'évolution des charges.", PIEGES)
        q_prov = Q("Dotation aux provisions", "Un client en grande difficulté risque de ne pas payer sa facture. Que fait l'entreprise dans son compte de résultat ?",
                   "Elle inscrit une dotation aux provisions",
                   ["Elle inscrit une dotation aux amortissements", "Elle inscrit un produit financier", "Elle attend la fin du contrat du client"],
                   "Dotation aux provisions : une perte probable, inscrite à l'avance.", VOCA)
        q_decaisse = Q("Charge non décaissée", "Quelle charge ne fait sortir aucun argent ?",
                       "La dotation aux amortissements",
                       ["Les salaires et les charges sociales", "Les intérêts d'emprunt", "Les achats de matières premières"],
                       "La dotation constate la perte de valeur annuelle d'un bien durable : aucun argent ne sort.", VOCA)
        q_fin = Q("Résultat financier", "L'entreprise n'a pas de produits financiers. Quel est son résultat financier de 2026 ?", eur(-inter),
                  distincts(eur(-inter), [eur(inter), eur(-impot), eur(-(inter + impot))]),
                  f"Résultat financier = produits financiers − charges financières (intérêts d'emprunt) = 0 − {eur(inter)} = {eur(-inter)}.", VOCA)
        pool = [q_benef, q_photo, q_ht, q_comment, q_prov, q_decaisse, q_fin]
        extras = choisir_extras(pool, i, 4)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_rex, q_rnet, q_taux, q_dot, q_prorata, q_gain] + extras})
    return sortie
