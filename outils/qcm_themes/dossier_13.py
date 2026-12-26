"""Dossier 13 · Rendre compte de l'équilibre financier de l'organisation : 10 QCM, un bilan par entreprise fictive."""
from commun import Q, distincts, choisir_extras, eur, D

COMPETENCE = "2.2.6"

VOCA = "D13 · Fiche élève, partie 1 « Le vocabulaire »"
METH = "D13 · Fiche élève, partie 2 « La méthode en 4 étapes »"
EX = "D13 · Fiche élève, partie 3 « L'exemple résolu »"
FORM = "D13 · Fiche élève, partie 4 « Les formules »"
PIEGES = "D13 · Fiche élève, partie 5 « Les pièges à éviter »"
COURS = "D13 · Dossier élève, question 3 et fiche élève, partie 1"

# entreprise, secteur, (capitaux propres, emprunts, actif immobilisé net, valeur d'achat),
# (stocks, créances clients, dettes d'exploitation, découvert), investissement envisagé (bien, prix)
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", ("96 000", "24 000", "72 000", "110 000"), ("38 000", "41 000", "52 000", "0"), ("une scie à format", "18 000")),
    ("Biscuiterie Lacombe", "biscuiterie", ("64 000", "30 000", "58 000", "95 000"), ("12 000", "34 000", "40 000", "0"), ("un four à sole", "20 000")),
    ("Cycles Barnier", "magasin de cycles", ("52 000", "10 000", "31 000", "48 000"), ("46 000", "8 000", "52 000", "3 000"), ("un banc de réglage", "12 000")),
    ("Imprimerie Graphéa", "imprimerie", ("118 000", "40 000", "104 000", "160 000"), ("26 000", "58 000", "61 000", "0"), ("un massicot", "30 000")),
    ("Savonnerie Azur", "savonnerie artisanale", ("41 000", "12 000", "33 000", "50 000"), ("18 000", "9 000", "20 000", "0"), ("une mélangeuse", "9 000")),
    ("Garage Montel", "garage automobile", ("74 000", "20 000", "70 000", "120 000"), ("42 000", "38 000", "50 000", "8 000"), ("un pont élévateur", "16 000")),
    ("Chocolaterie Maëlle", "chocolaterie", ("88 000", "16 000", "61 000", "90 000"), ("30 000", "27 000", "43 000", "0"), ("une tempéreuse", "25 000")),
    ("Textiles Arlequin", "atelier de couture", ("47 000", "18 000", "42 000", "70 000"), ("21 000", "16 000", "36 000", "2 000"), ("une brodeuse", "14 000")),
    ("Papeterie Lumen", "magasin de fournitures", ("58 000", "8 000", "28 000", "45 000"), ("49 000", "11 000", "51 000", "0"), ("des rayonnages", "10 000")),
    ("Atelier Cuir Marin", "maroquinerie", ("39 000", "14 000", "36 000", "60 000"), ("19 000", "12 000", "25 000", "0"), ("une machine à coudre le cuir", "12 000")),
]


def M(s):
    return D(s.replace(" ", ""))


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, masses, cycle, (bien, prix) = e
        cp, emp, ai, ai_brut = map(M, masses)
        st, cr, de, dec = map(M, cycle)
        prix = M(prix)
        rs = cp + emp
        fr = rs - ai
        bfr = st + cr - de
        treso = fr - bfr
        dispo = treso + dec
        assert dispo >= 0 and fr > 0 and treso != 0, nom
        assert ai + st + cr + dispo == cp + emp + de + dec, nom  # le bilan est équilibré
        donnees = [["Actif au 31/12/2026",
                    [f"Actif immobilisé : {eur(ai)} en valeur nette ({eur(ai_brut)} en valeur d'achat)", f"Stocks : {eur(st)}",
                     f"Créances clients : {eur(cr)}", f"Disponibilités (banque, caisse) : {eur(dispo)}"]],
                   ["Passif au 31/12/2026",
                    [f"Capitaux propres : {eur(cp)}", f"Emprunts à long terme : {eur(emp)}", f"Dettes d'exploitation : {eur(de)}",
                     f"Découvert bancaire : {eur(dec) if dec else 'aucun'}"]]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. Le gérant a rendez-vous à la banque : "
                    "il te demande d'analyser l'équilibre financier de l'entreprise à partir de son bilan simplifié.")
        q_rs = Q("Ressources stables", "Quel est le total des ressources stables ?", eur(rs),
                 distincts(eur(rs), [eur(cp), eur(rs + de), eur(rs + dec), eur(cp + de), eur(rs + dispo)]),
                 f"Ressources stables = capitaux propres + emprunts = {eur(cp)} + {eur(emp)} = {eur(rs)}. Piège : oublier l'emprunt.", PIEGES)
        q_fr = Q("Fonds de roulement", "Quel est le fonds de roulement (FR) ?", eur(fr),
                 distincts(eur(fr), [eur(cp - ai), eur(rs - ai_brut), eur(rs + ai), eur(fr + de)]),
                 f"FR = ressources stables − actif immobilisé = {eur(rs)} − {eur(ai)} = {eur(fr)}. "
                 "On prend la valeur nette des immobilisations, pas la valeur d'achat.", EX)
        q_bfr = Q("Besoin en fonds de roulement", "Quel est le besoin en fonds de roulement (BFR) ?", eur(bfr),
                  distincts(eur(bfr), [eur(st + cr + dispo - de), eur(st + cr), eur(st + cr + de), eur(cr - de)]),
                  f"BFR = (stocks + créances) − dettes d'exploitation = ({eur(st)} + {eur(cr)}) − {eur(de)} = {eur(bfr)}. "
                  "Piège : mettre les disponibilités dans le BFR.", EX)
        q_treso = Q("Trésorerie nette", "Quelle est la trésorerie nette ?", eur(treso),
                    distincts(eur(treso), [eur(fr + bfr), eur(-treso), eur(dispo + dec), eur(rs - bfr)]),
                    f"Trésorerie = FR − BFR = {eur(fr)} − {eur(bfr)} = {eur(treso)}. Vérification : disponibilités − découvert = "
                    f"{eur(dispo)} − {eur(dec)} = {eur(treso)}.", METH)
        if treso > 0:
            bonne = "Oui : le FR couvre le BFR, la trésorerie est positive"
            faux = ["Non : le FR ne couvre pas le BFR, la trésorerie est négative", "Non : le BFR devrait être plus grand que le FR",
                    "Impossible à dire sans le chiffre d'affaires de l'année"]
            expl = f"Le FR ({eur(fr)}) finance les immobilisations et couvre le BFR ({eur(bfr)}) : la trésorerie est positive ({eur(treso)})."
        else:
            bonne = "Non : le FR ne couvre pas le BFR, la trésorerie est négative"
            faux = ["Oui : le FR couvre le BFR, la trésorerie est positive", "Oui : le FR est positif, et cela suffit pour être équilibré",
                    "Impossible à dire sans le chiffre d'affaires de l'année"]
            expl = f"Le FR ({eur(fr)}) est plus petit que le BFR ({eur(bfr)}) : la trésorerie est négative ({eur(treso)}). La banque finance le manque par le découvert."
        q_equi = Q("Équilibre financier", f"{nom} : l'entreprise est-elle équilibrée financièrement ?", bonne, faux, expl, VOCA)
        fr_comptant = fr - prix
        q_comptant = Q("Investissement payé comptant",
                       f"L'entreprise achète {bien} à {eur(prix)}, payé comptant avec sa trésorerie. Que devient le FR ?",
                       f"Il baisse : {eur(fr_comptant)}",
                       [f"Il ne change pas : {eur(fr)}", f"Il augmente : {eur(fr + prix)}", f"Il baisse : {eur(fr - prix / 2)}"],
                       f"L'actif immobilisé augmente de {eur(prix)} sans ressource stable en face : FR = {eur(fr)} − {eur(prix)} = {eur(fr_comptant)}.", EX)
        q_emprunt = Q("Investissement financé par emprunt",
                      f"Si cet achat de {eur(prix)} est financé par un emprunt à long terme du même montant, que devient le FR ?",
                      f"Il ne change pas : {eur(fr)}",
                      [f"Il baisse : {eur(fr_comptant)}", f"Il augmente : {eur(fr + prix)}", f"Il double : {eur(fr * 2)}"],
                      f"Les ressources stables et l'actif immobilisé augmentent ensemble de {eur(prix)} : le FR reste à {eur(fr)}. "
                      "Règle d'or : un investissement durable se finance par une ressource durable.", EX)

        q_dec = Q("Découvert", "Dans quelle grande masse classes-tu un découvert bancaire ?",
                  "Les dettes de trésorerie",
                  ["Les ressources stables", "Les disponibilités", "L'actif circulant, avec les créances"],
                  "Concours bancaires courants : le découvert est une dette de trésorerie, pas une ressource stable.", PIEGES)
        q_stock = Q("Grandes masses du bilan", "Dans quelle grande masse classes-tu les stocks ?",
                    "L'actif circulant",
                    ["L'actif immobilisé", "Les ressources stables", "Les disponibilités"],
                    "Actif circulant : ce qui « tourne » avec l'activité, les stocks et les créances.", VOCA)
        q_creances = Q("Effet sur le BFR", "Si les clients payaient plus vite, que se passerait-il ?",
                       "Le BFR baisserait et la trésorerie augmenterait",
                       ["Le BFR augmenterait et la trésorerie baisserait", "Le FR et le BFR baisseraient tous les deux",
                        "Rien : les créances ne sont pas dans le BFR"],
                       "Les créances clients baissent, donc le BFR aussi : comme trésorerie = FR − BFR, la trésorerie augmente.", FORM)
        q_benef = Q("Résultat et bilan", "Où se trouve le bénéfice de l'année dans le bilan ?",
                    "Au passif, dans les capitaux propres",
                    ["À l'actif, dans les disponibilités", "Au passif, dans les dettes d'exploitation", "À l'actif, dans les créances clients"],
                    "Le résultat va dans les capitaux propres. Piège : croire qu'un bénéfice, c'est de la trésorerie.", PIEGES)
        q_pourquoi = Q("Besoin en fonds de roulement", "Pourquoi une entreprise a-t-elle un besoin en fonds de roulement ?",
                       "Elle paie ses achats avant d'être payée par ses clients",
                       ["Elle est payée par ses clients avant d'acheter", "Elle a trop de machines dans son actif immobilisé",
                        "Elle a remboursé tous ses emprunts à long terme"],
                       "De l'argent est bloqué par l'activité, dans les stocks et les créances : c'est le BFR.", COURS)
        q_valeur = Q("Actif immobilisé", "Quelle valeur prends-tu pour les immobilisations dans le calcul du FR ?",
                     f"La valeur nette : {eur(ai)}",
                     [f"La valeur d'achat : {eur(ai_brut)}", f"Les amortissements : {eur(ai_brut - ai)}", f"L'actif circulant : {eur(st + cr)}"],
                     "Piège : prendre la valeur d'achat des machines. On prend la valeur nette, après amortissements.", PIEGES)
        q_photo = Q("Bilan", "Que montre un bilan ?",
                    "Ce que l'entreprise possède et comment c'est financé, à une date",
                    ["Ce que l'entreprise a gagné et consommé pendant toute l'année", "Les encaissements et les décaissements prévus pour chaque mois",
                     "Le chiffre d'affaires réalisé avec chaque client de l'entreprise"],
                    "Bilan : photo du patrimoine à une date. Actif : ce que l'entreprise possède. Passif : comment c'est financé.", VOCA)
        pool = [q_dec, q_stock, q_creances, q_benef, q_pourquoi, q_valeur, q_photo]
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_rs, q_fr, q_bfr, q_treso, q_equi, q_comptant, q_emprunt] + choisir_extras(pool, i, 3)})
    return sortie
