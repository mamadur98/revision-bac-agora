"""Thème 2.2.4 · Déterminer les éléments nécessaires à l'élaboration de la déclaration de TVA (D10 et D11).

Les QCM impairs : réel normal (CA3 mensuelle, D10). Les QCM pairs : réel simplifié (CA12 et acomptes, D11),
comme le professeur l'a demandé (règles du réel simplifié pour l'année 2026).
"""
from commun import Q, distincts, choisir_extras, eur2, eur, D, arrondi

COMPETENCE = "2.2.4"

N_VOCA = "D10 · Fiche élève, partie 1 « Le vocabulaire »"
N_CALC = "D10 · Fiche élève, partie 2 « Les calculs »"
N_METH = "D10 · Fiche élève, partie 3 « La méthode en 5 étapes »"
N_EX = "D10 · Fiche élève, partie 4 « L'exemple résolu : la CA3 »"
N_REGLES = "D10 · Fiche élève, partie 5 « Les règles à connaître »"
N_PIEGES = "D10 · Fiche élève, partie 6 « Les pièges à éviter »"
S_VOCA = "D11 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D11 · Fiche élève, partie 2 « La méthode en 5 étapes »"
S_EX = "D11 · Fiche élève, partie 3 « L'exemple résolu : la CA12 »"
S_REGLES = "D11 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D11 · Fiche élève, partie 5 « Les pièges à éviter »"
T20 = D("0.20")

# Réel normal : entreprise, secteur, mois, ventes HT du mois, TVA sur immobilisations (bien), TVA sur ABS,
# crédit du mois précédent, TVA d'une voiture de tourisme, une vente TTC
NORMAL = [
    ("Imprimerie Graphéa", "imprimerie", "mars", "96 400", ("d'un massicot", "1 840"), "8 960", "620", "3 800", "2 940"),
    ("Garage Montel", "garage automobile", "avril", "78 250", ("d'un pont élévateur", "2 300"), "9 120", "0", "4 100", "1 476"),
    ("Sport Altitude", "magasin de sport", "décembre", "142 500", ("d'une machine d'affûtage", "3 120"), "12 870", "1 450", "4 600", "3 312"),
    ("Ébénisterie Morvan", "fabricant de meubles", "mai", "74 300", ("d'une scie à format", "4 260"), "11 240", "380", "3 900", "5 640"),
    ("Cycles Barnier", "magasin de cycles", "juin", "88 750", ("d'ordinateurs", "760"), "10 980", "0", "4 400", "1 980"),
]
# Réel simplifié (année 2026) : entreprise, secteur, CA HT 2026, TVA nette due 2025, TVA collectée 2026,
# TVA déductible ABS 2026, TVA déductible immobilisations 2026, une vente TTC
SIMPLIFIE = [
    ("Électro Dumas", "magasin d'électroménager", "212 000", "9 000", "34 860", "21 340", "920", "4 380"),
    ("Atelier Cuir Marin", "maroquinerie", "168 000", "7 400", "28 150", "18 630", "460", "2 196"),
    ("Savonnerie Azur", "savonnerie artisanale", "143 000", "11 200", "25 620", "15 190", "1 280", "1 524"),
    ("Papeterie Lumen", "magasin de fournitures", "305 000", "13 600", "47 300", "33 480", "740", "3 750"),
    ("Bricol'Ouest", "magasin de bricolage", "256 000", "8 400", "30 940", "24 310", "2 150", "2 640"),
]


def M(s):
    return D(s.replace(" ", ""))


def commun(i, nom, ttc_txt):
    ttc = M(ttc_txt)
    ht = arrondi(ttc / D("1.20"))
    assert ht * D("1.20") == ttc
    tva = ttc - ht
    q_ht = Q("Du TTC au HT",
             f"{nom} vend un produit {eur(ttc)} TTC, avec une TVA à 20 %. Quel est le montant HT ?",
             eur(ht),
             distincts(eur(ht), [eur(arrondi(ttc * D("0.8"))), eur(ttc - arrondi(ttc * T20)), eur(arrondi(ttc / D("1.1"))), eur(ttc + tva)]),
             f"HT = TTC ÷ 1,20 = {eur(ttc)} ÷ 1,20 = {eur(ht)} ; TVA = TTC − HT = {eur(tva)}. "
             "Piège : multiplier le TTC par 20 %.",
             N_CALC)
    q_tva = Q("Du TTC à la TVA",
              f"Sur cette vente de {eur(ttc)} TTC (TVA à 20 %), quel est le montant de la TVA ?",
              eur(tva),
              distincts(eur(tva), [eur(arrondi(ttc * T20)), eur(ht), eur(tva * 2), eur(arrondi(ttc * D("0.055"))), eur(tva + 10)]),
              f"On divise d'abord par 1,20 : HT = {eur(ht)}. TVA = TTC − HT = {eur(ttc)} − {eur(ht)} = {eur(tva)}.",
              N_PIEGES)
    return q_ht if i % 2 == 0 else q_tva


def cas_normal(i, e):
    nom, secteur, mois, ventes, (immo, tva_immo), tva_abs, credit, tva_voiture, ttc = e
    ventes, tva_immo, tva_abs, credit, tva_voiture = M(ventes), M(tva_immo), M(tva_abs), M(credit), M(tva_voiture)
    collectee = ventes * T20
    total_ded = tva_immo + tva_abs + credit
    net = collectee - total_ded
    donnees = [["Régime", "Réel normal : CA3 chaque mois"],
               ["Ventes du mois (HT, TVA 20 %)", eur(ventes)],
               ["TVA sur l'achat " + immo, eur(tva_immo)],
               ["TVA sur les autres achats et frais", eur(tva_abs)],
               ["TVA sur une voiture de tourisme pour le commercial", eur(tva_voiture)],
               ["Crédit de TVA du mois précédent", eur(credit)]]
    contexte = (f"Tu es assistant(e) comptable chez {nom}, {secteur}, au régime réel normal. "
                f"Tu prépares la CA3 de {mois}.")
    q_coll = Q("TVA collectée",
               "Quel est le montant de la TVA collectée du mois (ligne 16) ?",
               eur(collectee),
               distincts(eur(collectee), [eur(ventes), eur(arrondi(ventes / D("1.2"))), eur(collectee - tva_abs), eur(ventes * D("0.055"))]),
               f"TVA collectée = ventes HT × 20 % = {eur(ventes)} × 20 % = {eur(collectee)}.", N_CALC)
    q_l19 = Q("Ligne 19 ou 20",
              f"Sur quelle ligne de la CA3 inscris-tu la TVA sur l'achat {immo} ({eur(tva_immo)}) ?",
              "Ligne 19 : TVA déductible sur immobilisations",
              ["Ligne 20 : TVA déductible sur autres biens et services", "Ligne 16 : TVA collectée", "Nulle part : elle n'est pas déductible"],
              "Machines, ordinateurs : ce sont des immobilisations, ligne 19. Piège : les mettre en ligne 20.", N_PIEGES)
    q_voit = Q("TVA non déductible",
               f"Que fais-tu de la TVA de la voiture de tourisme du commercial ({eur(tva_voiture)}) ?",
               "Rien : elle n'est pas déductible, elle n'entre pas dans la CA3",
               ["Je l'inscris en ligne 19", "Je l'inscris en ligne 20", "Je l'ajoute à la TVA collectée"],
               "La TVA d'un véhicule de tourisme n'est pas déductible.", N_REGLES)
    q_total = Q("Total de la TVA déductible",
                "Quel est le total de la TVA déductible (ligne 23 = lignes 19 + 20 + 22) ?",
                eur(total_ded),
                distincts(eur(total_ded), [eur(tva_immo + tva_abs), eur(total_ded + tva_voiture), eur(tva_abs + credit),
                                           eur(total_ded - credit + tva_voiture), eur(total_ded + 100)]),
                f"{eur(tva_immo)} + {eur(tva_abs)} + {eur(credit)} = {eur(total_ded)}. On n'ajoute pas la TVA de la voiture de tourisme"
                + (" ; on n'oublie pas le crédit du mois précédent." if credit else "."),
                N_METH)
    if net > 0:
        bonne = f"TVA nette due : {eur(net)}"
        faux = [f"Crédit de TVA : {eur(net)}", f"TVA nette due : {eur(collectee + total_ded)}", f"TVA nette due : {eur(net + credit + 1)}"]
        expl = f"Ligne 16 − ligne 23 = {eur(collectee)} − {eur(total_ded)} = {eur(net)} : positif, c'est la TVA nette due, payée avec la CA3."
    else:
        bonne = f"Crédit de TVA : {eur(-net)}, rien à payer, il se reporte"
        faux = [f"TVA nette due : {eur(-net)}", f"TVA nette due : {eur(collectee)}", "Rien du tout : on recommence le mois suivant"]
        expl = f"{eur(collectee)} − {eur(total_ded)} = −{eur(-net)} : négatif, c'est un crédit de TVA, reporté en ligne 22 le mois suivant."
    q_net = Q("TVA nette due ou crédit", "Quel est le résultat de la CA3 (ligne 16 − ligne 23) ?", bonne, faux, expl, N_EX)
    q_ecr = Q("Écriture de liquidation",
              "Dans l'écriture de liquidation de la TVA, sur quel compte va la TVA nette due ?",
              "44551 TVA à décaisser, au crédit",
              ["44571 TVA collectée, au crédit", "44566 TVA déductible, au débit", "512 Banque, au débit"],
              "Liquidation : 44571 au débit ; 44566, 44562 (et 44567 pour le crédit reporté) au crédit ; 44551 TVA à décaisser au crédit.",
              N_EX)
    q_date = Q("Date de la CA3",
               f"Quand {nom} doit-il déposer la CA3 de {mois} ?",
               "En ligne, entre le 15 et le 24 du mois suivant, avec le paiement",
               ["Une fois par an, en mai", "Le 1er jour du mois suivant", "Quand il veut, avant la fin de l'année"],
               "Réel normal : CA3 chaque mois, en ligne, entre le 15 et le 24 du mois suivant, avec le paiement.", N_REGLES)
    q_regime = Q("Réel normal",
                 f"Pourquoi {nom} dépose-t-il une CA3 chaque mois ?",
                 "Il est au réel normal : chiffre d'affaires de ventes au-dessus de 840 000 € HT, ou plus de 15 000 € de TVA par an",
                 ["Il est au réel simplifié", "C'est un choix de la comptable", "Toutes les entreprises déposent une CA3 par an"],
                 "Réel normal : CA de ventes au-dessus de 840 000 € HT ou plus de 15 000 € de TVA par an ; CA3 chaque mois.", N_REGLES)
    q_report = Q("Report du crédit",
                 "Le mois dernier, la CA3 donnait un crédit de TVA. Où l'inscris-tu ce mois-ci ?",
                 "En ligne 22, avec la TVA déductible",
                 ["En ligne 16, avec la TVA collectée", "Nulle part : il est perdu", "En ligne 19, avec les immobilisations"],
                 "Piège : oublier le crédit du mois précédent. On le reporte en ligne 22.", N_PIEGES)
    q_exig = Q("Exigibilité",
               f"{nom} livre des marchandises le 28 {mois} et sera payé le mois suivant. Quand la TVA de cette vente est-elle due ?",
               f"En {mois} : pour les ventes de biens, la TVA est due à la livraison",
               ["Le mois suivant, au paiement", "À la fin de l'année", "Jamais : le client paie la TVA lui-même"],
               "Exigibilité : moment où la TVA est due. Ventes de biens : à la livraison.", N_VOCA)
    pool = [q_ecr, q_date, q_regime, q_report, q_exig]
    base = [commun(i, nom, ttc), q_coll, q_l19, q_voit, q_total, q_net]
    return {"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
            "questions": base + choisir_extras(pool, i, 4)}


def cas_simplifie(i, e):
    nom, secteur, ca, net_prec, coll, abs_, immo, ttc = e
    ca, net_prec, coll, abs_, immo = M(ca), M(net_prec), M(coll), M(abs_), M(immo)
    juillet = net_prec * D("0.55")
    decembre = net_prec * D("0.40")
    acomptes = juillet + decembre
    net = coll - abs_ - immo
    solde = net - acomptes
    donnees = [["Régime", "Réel simplifié : acomptes en juillet et décembre, puis CA12"],
               ["Chiffre d'affaires HT 2026", eur(ca)],
               ["TVA nette due en 2025", eur(net_prec)],
               ["TVA collectée en 2026", eur(coll)],
               ["TVA déductible 2026 sur autres biens et services", eur(abs_)],
               ["TVA déductible 2026 sur immobilisations", eur(immo)]]
    contexte = (f"Tu es assistant(e) comptable chez {nom}, {secteur}, au régime réel simplifié. "
                f"Tu suis les acomptes de TVA de 2026 et tu prépares la CA12 de 2026.")
    q_juil = Q("Acompte de juillet",
               "Quel est l'acompte de TVA de juillet 2026 ?",
               eur(juillet),
               distincts(eur(juillet), [eur(net_prec * D("0.40")), eur(net * D("0.55")), eur(net_prec * D("0.5")), eur(net_prec)]),
               f"Juillet : 55 % de la TVA nette due l'année précédente = {eur(net_prec)} × 55 % = {eur(juillet)}.", S_VOCA)
    q_dec = Q("Acompte de décembre",
              "Quel est l'acompte de TVA de décembre 2026 ?",
              eur(decembre),
              distincts(eur(decembre), [eur(juillet), eur(net * D("0.40")), eur(net_prec * D("0.45")), eur(net_prec - juillet)]),
              f"Décembre : 40 % de la TVA nette due l'année précédente = {eur(net_prec)} × 40 % = {eur(decembre)}.", S_VOCA)
    q_net = Q("TVA nette due de l'année",
              "Quelle est la TVA nette due de 2026 ?",
              eur(net),
              distincts(eur(net), [eur(coll - abs_), eur(coll - abs_ + immo), eur(net - acomptes), eur(coll + abs_ + immo), eur(net_prec)]),
              f"TVA collectée − TVA déductible (ABS + immobilisations) = {eur(coll)} − {eur(abs_)} − {eur(immo)} = {eur(net)}.", S_METH)
    if solde > 0:
        bonne = f"Solde à payer : {eur(solde)}"
        faux = [f"Excédent de versement : {eur(solde)}", f"Solde à payer : {eur(net)}", f"Solde à payer : {eur(net + acomptes)}"]
        expl = f"Solde = TVA nette due − acomptes = {eur(net)} − {eur(acomptes)} = {eur(solde)}, payé avec la CA12."
    else:
        bonne = f"Excédent de versement : {eur(-solde)}, rien à payer"
        faux = [f"Solde à payer : {eur(-solde)}", f"Solde à payer : {eur(net)}", "Rien : les acomptes sont perdus"]
        expl = f"{eur(net)} − {eur(acomptes)} = −{eur(-solde)} : les acomptes dépassent la TVA due, c'est un excédent (remboursé ou imputé)."
    q_solde = Q("CA12 : solde ou excédent",
                f"Les acomptes versés en 2026 font {eur(acomptes)}. Que montre la CA12 ?", bonne, faux, expl, S_EX)
    q_ecr = Q("Enregistrer un acompte",
              "Quelle écriture passes-tu dans le PGI quand tu paies un acompte de TVA ?",
              "44581 Acomptes de TVA au débit, 512 Banque au crédit",
              ["44551 TVA à décaisser au débit, 512 Banque au crédit", "512 Banque au débit, 44581 au crédit",
               "44571 TVA collectée au débit, 512 Banque au crédit"],
              "Acompte : 44581 au débit, 512 au crédit. Piège : enregistrer l'acompte au compte 44551.", S_PIEGES)
    q_base = Q("Base des acomptes",
               "Sur quel montant calcule-t-on les acomptes de 2026 ?",
               f"Sur la TVA nette due de l'année précédente (2025) : {eur(net_prec)}",
               [f"Sur la TVA nette due de 2026 : {eur(net)}", f"Sur la TVA collectée de 2026 : {eur(coll)}", f"Sur le chiffre d'affaires : {eur(ca)}"],
               "Piège : calculer les acomptes sur la TVA de l'année en cours. On les calcule sur la TVA due de l'année précédente.", S_PIEGES)
    q_disp = Q("Dispense d'acomptes",
               f"Si {nom} avait eu seulement 800 € de TVA nette due en 2025, qu'aurait-il payé en juillet et en décembre 2026 ?",
               "Rien : il est dispensé d'acomptes et paie tout avec la CA12",
               ["440 € et 320 €", "800 € en juillet", "400 € à chaque fois"],
               "Dispense : pas d'acompte si la TVA due l'année précédente est inférieure à 1 000 €.", S_REGLES)
    q_date = Q("Date de la CA12",
               "Quand faut-il déposer la CA12 de 2026 ?",
               "En ligne, au plus tard le 2e jour ouvré après le 1er mai 2027 (le 4 mai 2027)",
               ["Chaque mois, entre le 15 et le 24", "Le 31 décembre 2026", "En juillet 2027, avec l'acompte"],
               "CA12 en ligne, au plus tard le 2e jour ouvré après le 1er mai de l'année suivante : le 4 mai 2027 pour 2026.", S_REGLES)
    q_regime = Q("Régime simplifié",
                 f"Pourquoi {nom} est-il au régime simplifié en 2026 ?",
                 f"Son chiffre d'affaires HT de ventes ({eur(ca)}) est entre 85 000 € et 840 000 €, avec moins de 15 000 € de TVA par an",
                 ["Parce qu'il a moins de 10 salariés", "Parce qu'il ne vend que des services", "Parce qu'il est au-dessus de 840 000 €"],
                 "Régime simplifié : CA HT de ventes entre 85 000 € et 840 000 €, et moins de 15 000 € de TVA par an.", S_REGLES)
    q_total = Q("Total des acomptes",
                "Quel est le total des acomptes versés en 2026 ?",
                eur(acomptes),
                distincts(eur(acomptes), [eur(net_prec), eur(juillet), eur(net * D("0.95")), eur(net_prec * D("0.85"))]),
                f"{eur(juillet)} + {eur(decembre)} = {eur(acomptes)} (soit 95 % de la TVA de 2025).", S_EX)
    pool = [q_base, q_disp, q_date, q_regime]
    base = [commun(i, nom, ttc), q_juil, q_dec, q_total, q_net, q_solde, q_ecr]
    return {"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
            "questions": base + choisir_extras(pool, i, 3)}


def cas():
    sortie = []
    for k in range(5):
        sortie.append(cas_normal(2 * k, NORMAL[k]))
        sortie.append(cas_simplifie(2 * k + 1, SIMPLIFIE[k]))
    return sortie
