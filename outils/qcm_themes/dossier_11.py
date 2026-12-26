"""Dossier 11 · Préparer la déclaration de TVA (régime du réel simplifié) : 10 QCM, une CA12 par entreprise fictive.

Règles du réel simplifié pour l'année 2026 (acomptes et CA12), comme dans le cours et à la demande du professeur.
"""
from commun import Q, distincts, choisir_extras, eur, D

COMPETENCE = "2.2.4"

VOCA = "D11 · Fiche élève, partie 1 « Le vocabulaire »"
METH = "D11 · Fiche élève, partie 2 « La méthode en 5 étapes »"
EX = "D11 · Fiche élève, partie 3 « L'exemple résolu : la CA12 »"
REGLES = "D11 · Fiche élève, partie 4 « Les règles à connaître »"
PIEGES = "D11 · Fiche élève, partie 5 « Les pièges à éviter »"

# entreprise, secteur, CA HT 2026 (TVA 20 %), TVA nette due 2025, TVA déductible 2026 : autres biens et services, immobilisations
ENTREPRISES = [
    ("Électro Dumas", "magasin d'électroménager", "212 000", "9 000", "28 880", "920"),
    ("Atelier Cuir Marin", "maroquinerie", "168 000", "7 400", "24 080", "460"),
    ("Savonnerie Azur", "savonnerie artisanale", "143 000", "11 200", "18 170", "1 280"),
    ("Papeterie Lumen", "magasin de fournitures", "305 000", "13 600", "47 180", "740"),
    ("Bricol'Ouest", "magasin de bricolage", "256 000", "8 400", "44 570", "2 150"),
    ("Reliure Vasseur", "atelier de reliure", "124 000", "8 600", "15 240", "360"),
    ("Poterie des Embruns", "atelier de poterie", "98 000", "6 200", "13 450", "1 150"),
    ("Encadrement Sorel", "magasin de cadres", "187 000", "10 400", "25 900", "640"),
    ("Jeux Passerelle", "magasin de jeux de société", "234 000", "12 800", "35 300", "1 500"),
    ("Instruments Delmas", "magasin d'instruments de musique", "276 000", "11 600", "40 870", "930"),
]


def M(s):
    return D(s.replace(" ", ""))


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, ca, net_prec, abs_, immo = e
        ca, net_prec, abs_, immo = map(M, (ca, net_prec, abs_, immo))
        coll = ca * D("0.20")
        juillet, decembre = net_prec * D("0.55"), net_prec * D("0.40")
        acomptes = juillet + decembre
        net = coll - abs_ - immo
        solde = net - acomptes
        # régime simplifié : CA entre 85 000 et 840 000 €, moins de 15 000 € de TVA par an
        assert 85000 < ca < 840000 and 1000 <= net_prec < 15000 and 0 < net < 15000 and solde != 0, nom
        donnees = [["Régime", "Réel simplifié : acomptes en juillet et décembre, puis CA12"],
                   ["Chiffre d'affaires HT 2026 (TVA 20 %)", eur(ca)],
                   ["TVA nette due en 2025", eur(net_prec)],
                   ["TVA collectée en 2026", eur(coll)],
                   ["TVA déductible 2026 sur autres biens et services", eur(abs_)],
                   ["TVA déductible 2026 sur immobilisations", eur(immo)]]
        contexte = (f"Tu es assistant(e) comptable chez {nom}, {secteur}, au régime réel simplifié. "
                    "Tu suis les acomptes de TVA de 2026 et tu prépares la CA12 de 2026.")
        q_juil = Q("Acompte de juillet", "Quel est l'acompte de TVA de juillet 2026 ?", eur(juillet),
                   distincts(eur(juillet), [eur(decembre), eur(net * D("0.55")), eur(net_prec * D("0.5")), eur(net_prec)]),
                   f"Juillet : 55 % de la TVA nette due l'année précédente = {eur(net_prec)} × 55 % = {eur(juillet)}.", VOCA)
        q_dec = Q("Acompte de décembre", "Quel est l'acompte de TVA de décembre 2026 ?", eur(decembre),
                  distincts(eur(decembre), [eur(juillet), eur(net * D("0.40")), eur(net_prec - juillet)]),
                  f"Décembre : 40 % de la TVA nette due l'année précédente = {eur(net_prec)} × 40 % = {eur(decembre)}.", VOCA)
        q_total = Q("Total des acomptes", "Quel est le total des acomptes versés en 2026 ?", eur(acomptes),
                    distincts(eur(acomptes), [eur(net_prec), eur(juillet), eur(net * D("0.95")), eur(net_prec * D("0.85"))]),
                    f"{eur(juillet)} + {eur(decembre)} = {eur(acomptes)}.", EX)
        q_net = Q("TVA nette due de l'année", "Quelle est la TVA nette due de 2026 ?", eur(net),
                  distincts(eur(net), [eur(coll - abs_), eur(coll - abs_ + immo), eur(coll + abs_ + immo), eur(net_prec)]),
                  f"TVA collectée − TVA déductible (autres biens et services + immobilisations) = {eur(coll)} − {eur(abs_)} − {eur(immo)} = {eur(net)}.", METH)
        if solde > 0:
            bonne = f"Solde à payer : {eur(solde)}"
            faux = [f"Excédent de versement : {eur(solde)}", f"Solde à payer : {eur(net)}", f"Solde à payer : {eur(net + acomptes)}"]
            expl = f"Solde = TVA nette due − acomptes = {eur(net)} − {eur(acomptes)} = {eur(solde)}, payé avec la CA12."
        else:
            bonne = f"Excédent de versement : {eur(-solde)}"
            faux = [f"Solde à payer : {eur(-solde)}", f"Solde à payer : {eur(net)}", f"Excédent de versement : {eur(acomptes)}"]
            expl = (f"{eur(net)} − {eur(acomptes)} = {eur(solde)} : les acomptes dépassent la TVA due. "
                    "Rien à payer : l'excédent est remboursé ou imputé sur les acomptes suivants.")
        q_solde = Q("CA12 : solde ou excédent", f"Les acomptes versés en 2026 font {eur(acomptes)}. Que montre la CA12 ?", bonne, faux, expl, EX)
        q_ecr = Q("Enregistrer un acompte", "Quelle écriture passes-tu dans le PGI quand tu paies un acompte de TVA ?",
                  "44581 Acomptes de TVA au débit, 512 Banque au crédit",
                  ["44551 TVA à décaisser au débit, 512 Banque au crédit", "512 Banque au débit, 44581 Acomptes de TVA au crédit",
                   "44571 TVA collectée au débit, 512 Banque au crédit"],
                  "Acompte : 44581 au débit, 512 au crédit. Piège : enregistrer l'acompte au compte 44551.", PIEGES)

        q_base = Q("Base des acomptes", "Sur quel montant calcule-t-on les acomptes de 2026 ?",
                   f"Sur la TVA nette due de 2025 : {eur(net_prec)}",
                   [f"Sur la TVA nette due de 2026 : {eur(net)}", f"Sur la TVA collectée de 2026 : {eur(coll)}",
                    f"Sur le chiffre d'affaires de 2026 : {eur(ca)}"],
                   "Piège : calculer les acomptes sur la TVA de l'année en cours. On les calcule sur la TVA due de l'année précédente.", PIEGES)
        q_disp = Q("Dispense d'acomptes",
                   "Si l'entreprise avait eu seulement 800 € de TVA nette due en 2025, qu'aurait-elle payé en juillet et en décembre 2026 ?",
                   "Rien : elle paie tout avec la CA12",
                   ["440 € en juillet et 320 € en décembre", "400 € en juillet et 400 € en décembre", "800 € en juillet"],
                   "Dispense : pas d'acompte si la TVA due l'année précédente est inférieure à 1 000 €. L'entreprise paie tout avec la CA12.", REGLES)
        q_date = Q("Date de la CA12", "Quand faut-il déposer la CA12 de 2026 ?",
                   "En ligne, au plus tard le 4 mai 2027",
                   ["En ligne, entre le 15 et le 24 janvier 2027", "Par courrier, le 31 décembre 2026", "En ligne, en juillet 2027"],
                   "CA12 en ligne, au plus tard le 2e jour ouvré après le 1er mai de l'année suivante : le 4 mai 2027 pour 2026.", REGLES)
        q_regime = Q("Régime simplifié", "Pourquoi l'entreprise est-elle au régime simplifié en 2026 ?",
                     f"Son CA ({eur(ca)}) est entre 85 000 € et 840 000 €",
                     [f"Son CA ({eur(ca)}) est au-dessus de 840 000 €", "Elle a moins de 10 salariés", "Elle ne vend que sur Internet"],
                     "Régime simplifié : CA HT de ventes entre 85 000 € et 840 000 €, et moins de 15 000 € de TVA par an.", REGLES)
        q_nb = Q("CA12", "Combien de déclarations de TVA l'entreprise dépose-t-elle pour 2026 ?",
                 "Une seule : la CA12",
                 ["Deux : une par acompte", "Douze : une CA3 par mois", "Aucune : les acomptes suffisent"],
                 "Au régime simplifié, on paie deux acomptes dans l'année, puis on régularise avec une seule déclaration, la CA12.", METH)
        q_exc = Q("Excédent de versement", "Quand les acomptes sont plus élevés que la TVA due, que devient la différence ?",
                  "Elle est remboursée ou imputée sur les acomptes suivants",
                  ["Elle est perdue : un acompte versé n'est jamais rendu", "Elle est payée une deuxième fois avec la CA12",
                   "Elle s'ajoute au chiffre d'affaires de l'année suivante"],
                  "C'est un excédent de versement : rien à payer. Il est remboursé ou imputé sur les acomptes suivants.", VOCA)
        q_44581 = Q("Écriture de liquidation", "Dans l'écriture de liquidation du 31 décembre 2026, où inscris-tu les acomptes versés ?",
                    "Au crédit du compte 44581",
                    ["Au débit du compte 44581", "Au crédit du compte 512 Banque", "Au débit du compte 44571 TVA collectée"],
                    "Liquidation : 44571 au débit ; 44566, 44562 et 44581 (acomptes) au crédit ; le solde va au crédit du 44551.", EX)
        q_paie = Q("Paiement du solde", "Quelle écriture passes-tu quand tu paies le solde de TVA avec la CA12 ?",
                   "44551 au débit, 512 au crédit",
                   ["44581 au débit, 512 au crédit", "512 au débit, 44551 au crédit", "44571 au débit, 44551 au crédit"],
                   "Au paiement du solde avec la CA12 : 44551 TVA à décaisser au débit, 512 Banque au crédit.", EX)
        pool = [q_base, q_disp, q_date, q_regime, q_nb, q_exc, q_44581, q_paie]
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_juil, q_dec, q_total, q_net, q_solde, q_ecr] + choisir_extras(pool, i, 4)})
    return sortie
