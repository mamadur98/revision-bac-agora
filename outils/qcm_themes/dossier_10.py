"""Dossier 10 · Préparer la déclaration de TVA (régime du réel normal) : 10 QCM, une CA3 par entreprise fictive."""
from commun import Q, distincts, choisir_extras, eur, D, arrondi

COMPETENCE = "2.2.4"

VOCA = "D10 · Fiche élève, partie 1 « Le vocabulaire »"
CALC = "D10 · Fiche élève, partie 2 « Les calculs »"
METH = "D10 · Fiche élève, partie 3 « La méthode en 5 étapes »"
EX = "D10 · Fiche élève, partie 4 « L'exemple résolu : la CA3 »"
REGLES = "D10 · Fiche élève, partie 5 « Les règles à connaître »"
PIEGES = "D10 · Fiche élève, partie 6 « Les pièges à éviter »"
T20 = D("0.20")

# entreprise, secteur, mois, ventes HT du mois, TVA sur immobilisations (bien), TVA sur autres biens et services,
# crédit du mois précédent, TVA d'une voiture de tourisme, une vente TTC
ENTREPRISES = [
    ("Imprimerie Graphéa", "imprimerie", "mars", "96 400", ("d'un massicot", "1 840"), "8 960", "620", "3 800", "2 940"),
    ("Garage Montel", "garage automobile", "avril", "78 250", ("d'un pont élévateur", "2 300"), "9 120", "0", "4 100", "1 476"),
    ("Sport Altitude", "magasin de sport", "novembre", "142 500", ("d'une machine d'affûtage", "3 120"), "12 870", "1 450", "4 600", "3 312"),
    ("Ébénisterie Morvan", "fabricant de meubles", "mai", "74 300", ("d'une scie à format", "4 260"), "11 240", "380", "3 900", "5 640"),
    ("Cycles Barnier", "magasin de cycles", "juin", "88 750", ("d'ordinateurs", "760"), "10 980", "0", "4 400", "1 980"),
    ("Textiles Arlequin", "atelier de couture", "février", "81 600", ("d'une brodeuse", "2 800"), "7 540", "910", "4 200", "1 128"),
    ("Menuiserie Kerbrat", "menuiserie", "octobre", "112 300", ("d'une raboteuse", "5 180"), "13 650", "0", "4 700", "4 272"),
    ("Luminaires Solène", "fabricant de luminaires", "janvier", "72 900", ("d'un poste à souder", "3 460"), "12 080", "540", "3 600", "876"),
    ("Jardins Talmont", "magasin d'outils de jardin", "avril", "128 700", ("d'un chariot élévateur", "4 900"), "14 220", "1 160", "4 300", "2 316"),
    ("Mobilier Estève", "fabricant de mobilier de bureau", "septembre", "99 850", ("d'une perceuse à colonne", "1 260"), "11 430", "270", "4 900", "3 588"),
]


def M(s):
    return D(s.replace(" ", ""))


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, mois, ventes, (immo, tva_immo), tva_abs, credit, tva_voiture, ttc = e
        ventes, tva_immo, tva_abs, credit, tva_voiture, ttc = map(M, (ventes, tva_immo, tva_abs, credit, tva_voiture, ttc))
        collectee = ventes * T20
        total_ded = tva_immo + tva_abs + credit
        net = collectee - total_ded
        ht = arrondi(ttc / D("1.20"))
        assert ht * D("1.20") == ttc, nom
        tva = ttc - ht
        # au réel normal : plus de 840 000 € HT de ventes par an
        assert ventes * 12 > 840000, nom
        donnees = [["Régime", "Réel normal : CA3 chaque mois"],
                   ["Ventes du mois (HT, TVA 20 %)", eur(ventes)],
                   ["TVA sur l'achat " + immo, eur(tva_immo)],
                   ["TVA sur les autres achats et frais", eur(tva_abs)],
                   ["TVA sur une voiture de tourisme pour le commercial", eur(tva_voiture)],
                   ["Crédit de TVA du mois précédent", eur(credit) if credit else "Aucun"]]
        contexte = (f"Tu es assistant(e) comptable chez {nom}, {secteur}, au régime réel normal. "
                    f"Tu prépares la CA3 du mois de {mois}.")
        if i % 2 == 0:
            q_ttc = Q("Du TTC au HT",
                      f"{nom} fait une vente de {eur(ttc)} TTC, avec une TVA à 20 %. Quel est le montant HT ?",
                      eur(ht),
                      distincts(eur(ht), [eur(arrondi(ttc * D("0.8"))), eur(arrondi(ttc / D("1.1"))), eur(ttc + tva)]),
                      f"HT = TTC ÷ 1,20 = {eur(ttc)} ÷ 1,20 = {eur(ht)} ; TVA = TTC − HT = {eur(tva)}. "
                      "Piège : multiplier le TTC par 20 %.", CALC)
        else:
            q_ttc = Q("Du TTC à la TVA",
                      f"{nom} fait une vente de {eur(ttc)} TTC, avec une TVA à 20 %. Quel est le montant de la TVA ?",
                      eur(tva),
                      distincts(eur(tva), [eur(arrondi(ttc * T20)), eur(ht), eur(tva * 2)]),
                      f"On divise d'abord par 1,20 : HT = {eur(ht)}. TVA = TTC − HT = {eur(ttc)} − {eur(ht)} = {eur(tva)}. "
                      "Piège : multiplier le TTC par 20 %.", PIEGES)
        q_coll = Q("TVA collectée",
                   "Quel est le montant de la TVA collectée du mois (ligne 16) ?",
                   eur(collectee),
                   distincts(eur(collectee), [eur(ventes), eur(arrondi(ventes / D("1.2"))), eur(collectee - tva_abs)]),
                   f"TVA collectée = ventes HT × 20 % = {eur(ventes)} × 20 % = {eur(collectee)}.", CALC)
        q_l19 = Q("Ligne 19 ou 20",
                  f"Sur quelle ligne de la CA3 inscris-tu la TVA sur l'achat {immo} ({eur(tva_immo)}) ?",
                  "Ligne 19 : TVA déductible sur immobilisations",
                  ["Ligne 20 : TVA déductible sur autres biens et services", "Ligne 16 : TVA collectée sur les ventes",
                   "Nulle part : cette TVA n'est pas déductible"],
                  "Machines, ordinateurs : ce sont des immobilisations, ligne 19. Piège : les mettre en ligne 20.", PIEGES)
        q_voit = Q("TVA non déductible",
                   f"Que fais-tu de la TVA de la voiture de tourisme du commercial ({eur(tva_voiture)}) ?",
                   "Rien : cette TVA n'est pas déductible",
                   ["Je l'inscris en ligne 19, avec les immobilisations", "Je l'inscris en ligne 20, avec les autres biens",
                    "Je l'ajoute à la TVA collectée"],
                   "La TVA d'une voiture de tourisme n'est pas déductible : elle n'entre nulle part dans la CA3.", REGLES)
        q_total = Q("Total de la TVA déductible",
                    "Quel est le total de la TVA déductible (ligne 23 = lignes 19 + 20 + 22) ?",
                    eur(total_ded),
                    distincts(eur(total_ded), [eur(total_ded + tva_voiture), eur(tva_immo + tva_abs), eur(tva_abs + credit),
                                               eur(tva_abs + tva_voiture)]),
                    f"{eur(tva_immo)} + {eur(tva_abs)} + {eur(credit)} = {eur(total_ded)}. On n'ajoute pas la TVA de la voiture de tourisme"
                    + (" ; on n'oublie pas le crédit du mois précédent." if credit else "."), METH)
        if net > 0:
            bonne = f"TVA nette due : {eur(net)}"
            oubli = f"TVA nette due : {eur(net + credit)}" if credit else f"TVA nette due : {eur(net + tva_immo)}"
            faux = [f"Crédit de TVA : {eur(net)}", f"TVA nette due : {eur(collectee + total_ded)}", oubli]
            expl = f"Ligne 16 − ligne 23 = {eur(collectee)} − {eur(total_ded)} = {eur(net)} : positif, c'est la TVA nette due, payée avec la CA3."
        else:
            bonne = f"Crédit de TVA : {eur(-net)}"
            faux = [f"TVA nette due : {eur(-net)}", f"TVA nette due : {eur(collectee)}", f"Crédit de TVA : {eur(total_ded)}"]
            expl = (f"{eur(collectee)} − {eur(total_ded)} = {eur(net)} : négatif, c'est un crédit de TVA. "
                    "Rien à payer : il se reporte en ligne 22 le mois suivant.")
        q_net = Q("TVA nette due ou crédit", "Quel est le résultat de la CA3 (ligne 16 − ligne 23) ?", bonne, faux, expl, EX)

        q_ecr = Q("Écriture de liquidation",
                  "Dans l'écriture de liquidation, sur quel compte inscrit-on une TVA nette due ?",
                  "44551 TVA à décaisser, au crédit",
                  ["44571 TVA collectée, au crédit", "44566 TVA déductible sur autres biens et services, au débit", "512 Banque, au débit"],
                  "Liquidation : 44571 au débit ; 44566, 44562 (et 44567 pour le crédit reporté) au crédit ; 44551 TVA à décaisser au crédit.", EX)
        q_date = Q("Date de la CA3",
                   f"Quand faut-il déposer la CA3 du mois de {mois} ?",
                   "En ligne, entre le 15 et le 24 du mois suivant, avec le paiement",
                   ["En ligne, au début du mois de mai de l'année suivante", "Par courrier, le 1er jour du mois suivant",
                    "En ligne, avant le 31 décembre"],
                   "Réel normal : CA3 chaque mois, en ligne, entre le 15 et le 24 du mois suivant, avec le paiement.", REGLES)
        q_regime = Q("Réel normal",
                     "Pourquoi l'entreprise dépose-t-elle une CA3 chaque mois ?",
                     "Elle est au réel normal : elle dépasse les seuils de chiffre d'affaires ou de TVA",
                     ["Elle est au réel simplifié : elle est sous les seuils", "Elle l'a choisi, une seule déclaration par an suffirait",
                      "Toutes les entreprises le font"],
                     "Réel normal : chiffre d'affaires de ventes au-dessus de 840 000 € HT, ou plus de 15 000 € de TVA par an. CA3 chaque mois.", REGLES)
        q_report = Q("Report du crédit",
                     "Quand la CA3 du mois précédent donne un crédit de TVA, où l'inscris-tu ?",
                     "En ligne 22, avec la TVA déductible",
                     ["En ligne 16, avec la TVA collectée", "En ligne 19, avec les immobilisations", "Nulle part : un crédit non utilisé est perdu"],
                     "Piège : oublier le crédit du mois précédent. On le reporte en ligne 22.", PIEGES)
        q_exig = Q("Exigibilité",
                   f"{nom} livre des marchandises le 27 {mois} et sera payé le mois suivant. Quand la TVA de cette vente est-elle due ?",
                   f"En {mois}, à la livraison",
                   ["Le mois suivant, quand le client paie", "En fin d'année, avec le bilan", "Jamais : le client la paie à l'État"],
                   "Exigibilité : moment où la TVA est due. Ventes de biens : à la livraison.", VOCA)
        q_frais = Q("Frais bancaires",
                    "La banque prélève 25 € de frais de tenue de compte. Quelle TVA déduis-tu ?",
                    "0 € : les frais de tenue de compte n'ont pas de TVA",
                    ["5 € : 20 % de 25 €, en ligne 20", "4,17 € : 25 € − (25 € ÷ 1,20)", "25 € : toute la somme est déductible"],
                    "Les frais bancaires n'ont pas de TVA : ils n'entrent pas dans la CA3.", EX)
        q_l20 = Q("Ligne 19 ou 20",
                  "Sur quelle ligne de la CA3 va la TVA d'une facture d'emballages ?",
                  "Ligne 20 : autres biens et services",
                  ["Ligne 19 : immobilisations", "Ligne 16 : TVA brute due (TVA collectée)", "Ligne 22 : report du crédit précédent"],
                  "Les emballages ne sont pas des immobilisations : leur TVA va en ligne 20, TVA déductible sur autres biens et services.", METH)
        q_neg = Q("Crédit de TVA",
                  "Un autre mois, le stagiaire trouve −1 300 € et écrit « TVA à payer : −1 300 € ». Que lui dis-tu ?",
                  "C'est un crédit de TVA : il se reporte",
                  ["C'est une TVA nette due : il faut enlever le signe moins", "C'est une erreur : le résultat ne peut pas être négatif",
                   "C'est juste : on paie 1 300 €"],
                  "Piège : écrire « à payer » un résultat négatif. C'est un crédit de TVA : rien à payer, il se reporte.", PIEGES)
        pool = [q_ecr, q_date, q_regime, q_report, q_exig, q_frais, q_l20, q_neg]
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_ttc, q_coll, q_l19, q_voit, q_total, q_net] + choisir_extras(pool, i, 4)})
    return sortie
