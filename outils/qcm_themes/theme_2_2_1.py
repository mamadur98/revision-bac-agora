"""Thème 2.2.1 · Établir un état de rapprochement (D7)."""
from commun import Q, distincts, choisir_extras, eur2, D

COMPETENCE = "2.2.1"

S_VOCA = "D7 · Fiche élève, partie 1 « Le vocabulaire »"
S_RECI = "D7 · Fiche élève, partie 2 « La réciprocité »"
S_METH = "D7 · Fiche élève, partie 3 « La méthode en 5 étapes »"
S_EX = "D7 · Fiche élève, partie 4 « L'exemple résolu »"
S_PIEGES = "D7 · Fiche élève, partie 5 « Les pièges à éviter »"

# entreprise, secteur, banque, mois, solde 512 (débiteur),
# chèque émis non encaissé (n°, bénéficiaire, montant), remise de chèques non portée (n°, montant),
# virement reçu non enregistré (client, montant), frais bancaires, prélèvement non enregistré (libellé, montant) ou None
ENTREPRISES = [
    ("Fleurs & Saisons", "fleuriste", "Banque Alizé", "mars", "8 245.60",
     ("1874", "Horticulture Vallet", "512.00"), ("R-12", "936.40"), ("Mariages Prestige", "1 450.00"), "24.90", None),
    ("Garage Montel", "garage automobile", "Crédit des Vallons", "avril", "15 302.15",
     ("3307", "Autopièces Rhône", "1 284.50"), ("R-08", "2 115.00"), ("Taxis du Lac", "860.00"), "31.20", ("Abonnement logiciel", "59.00")),
    ("Biscuiterie Lacombe", "biscuiterie", "Banque Horizon", "mai", "6 980.40",
     ("5521", "Farines Beauce", "745.80"), ("R-21", "1 208.60"), ("Épicerie Au Bon Panier", "2 340.00"), "18.60", None),
    ("Textiles Arlequin", "atelier de couture", "Banque Alizé", "juin", "11 457.25",
     ("2049", "Tissus Lyonnais", "2 316.00"), ("R-05", "684.75"), ("Club de judo de Valence", "1 920.00"), "42.30", ("Assurance atelier", "128.40")),
    ("Savonnerie Azur", "savonnerie artisanale", "Crédit des Vallons", "septembre", "4 812.90",
     ("1210", "Huiles du Midi", "954.00"), ("R-17", "1 532.20"), ("Boutique Les Senteurs", "780.00"), "15.80", None),
    ("Imprimerie Graphéa", "imprimerie", "Banque Horizon", "octobre", "19 640.00",
     ("7712", "Papeteries Delval", "3 480.00"), ("R-30", "2 064.50"), ("Festival Rock'n Loire", "4 200.00"), "36.00", ("Location du copieur", "214.80")),
    ("Cycles Barnier", "magasin de cycles", "Banque Alizé", "novembre", "9 126.35",
     ("4408", "Pédalux", "1 642.20"), ("R-11", "915.00"), ("Office de tourisme d'Annecy", "2 850.00"), "27.45", None),
    ("Chocolaterie Maëlle", "chocolaterie", "Crédit des Vallons", "décembre", "13 504.70",
     ("6631", "Cacao Import", "2 908.00"), ("R-26", "3 175.40"), ("Comité d'entreprise Solveo", "1 640.00"), "22.10", ("Abonnement site internet", "35.90")),
    ("Atelier Cuir Marin", "maroquinerie", "Banque Horizon", "janvier", "7 389.15",
     ("0915", "Tannerie du Lot", "1 116.00"), ("R-02", "742.30"), ("Hôtel Les Mouettes", "1 080.00"), "19.50", None),
    ("Restaurant Le Pressoir", "restaurant", "Banque Alizé", "février", "5 674.80",
     ("2287", "Primeurs du Val", "638.40"), ("R-14", "1 486.90"), ("Séminaires Odyssée", "2 125.00"), "33.70", ("Abonnement terminal de paiement", "24.00")),
]


FIN_MOIS = {"janvier": 31, "février": 28, "mars": 31, "avril": 30, "mai": 31, "juin": 30, "septembre": 30,
            "octobre": 31, "novembre": 30, "décembre": 31}


def M(s):
    return D(s.replace(" ", ""))


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, banque, mois, s512, (num_chq, benef, chq), (num_rem, rem), (client, vir), frais, prelev = e
        s512, chq, rem, vir, frais = M(s512), M(chq), M(rem), M(vir), M(frais)
        date = f"{FIN_MOIS[mois]} {mois}"
        p = M(prelev[1]) if prelev else D(0)
        rect = s512 + vir - frais - p
        sbanque = rect - rem + chq
        assert rect == sbanque + rem - chq
        donnees = [
            ["Compte 512 au " + date, f"solde débiteur {eur2(s512)} · non pointés : chèque n° {num_chq} à {benef} {eur2(chq)} (crédit) ; "
                                         f"remise de chèques n° {num_rem} {eur2(rem)} (débit)"],
            ["Relevé " + banque + " au " + date, f"solde créditeur {eur2(sbanque)} · non pointés : virement reçu de {client} {eur2(vir)} (crédit) ; "
                                                   f"frais de tenue de compte {eur2(frais)} (débit)"
             + (f" ; prélèvement « {prelev[0]} » {eur2(p)} (débit)" if prelev else "")],
        ]
        contexte = (f"Tu es assistant(e) comptable chez {nom}, {secteur}. Le pointage du compte 512 et du relevé de {banque} "
                    f"au {date} est fait. Il faut établir l'état de rapprochement.")

        q_chq = Q("Opération non pointée",
                  f"Le chèque n° {num_chq} ({eur2(chq)}) est dans le compte 512 mais pas sur le relevé. Où le places-tu dans l'état de rapprochement ?",
                  "Côté banque, en moins (décaissement)",
                  ["Côté banque, en plus (encaissement)", "Côté entreprise, en moins (décaissement)", "Nulle part : on l'efface du compte 512"],
                  "Chaque opération non pointée se place du côté où elle manque. Le chèque manque sur le relevé : côté banque, et on le retranche (décaissement).",
                  S_METH)
        q_vir = Q("Opération non pointée",
                  f"Le virement reçu de {client} ({eur2(vir)}) est sur le relevé mais pas dans le compte 512. Où le places-tu ?",
                  "Côté entreprise, en plus (encaissement)",
                  ["Côté banque, en plus (encaissement)", "Côté entreprise, en moins (décaissement)", "Côté banque, en moins (décaissement)"],
                  "Il manque chez l'entreprise : on le place côté entreprise et on l'ajoute (encaissement).",
                  S_METH)
        q_frais = Q("Frais bancaires",
                    f"Les frais de tenue de compte ({eur2(frais)}) figurent seulement sur le relevé. Où les places-tu ?",
                    "Côté entreprise, en moins",
                    ["Côté banque, en moins", "Côté entreprise, en plus", "On les ignore : le montant est trop petit"],
                    "Les frais manquent dans le compte 512 : côté entreprise, en moins. Piège : oublier les frais bancaires.",
                    S_PIEGES)
        bon_rect = eur2(rect)
        q_rect_e = Q("Solde rectifié",
                     "Quel est le solde rectifié côté entreprise (compte 512) ?",
                     bon_rect,
                     distincts(bon_rect, [eur2(s512 + vir + frais + p), eur2(s512 - vir - frais - p), eur2(s512 + vir),
                                          eur2(s512 + rem - chq), eur2(rect + 2 * frais)]),
                     f"{eur2(s512)} + {eur2(vir)} − {eur2(frais)}" + (f" − {eur2(p)}" if prelev else "") + f" = {bon_rect}.",
                     S_EX)
        q_rect_b = Q("Solde rectifié",
                     "Quel est le solde rectifié côté banque ?",
                     bon_rect,
                     distincts(bon_rect, [eur2(sbanque - rem + chq), eur2(sbanque + rem + chq), eur2(sbanque),
                                          eur2(sbanque + vir - frais), eur2(rect + 100)]),
                     f"{eur2(sbanque)} + {eur2(rem)} − {eur2(chq)} = {bon_rect}. Les deux soldes rectifiés sont égaux : l'état est juste.",
                     S_EX)
        q_ecr_frais = Q("Écriture de régularisation",
                        f"Quelle écriture passes-tu chez {nom} pour les frais de tenue de compte ?",
                        f"627 Services bancaires au débit, 512 Banque au crédit : {eur2(frais)}",
                        [f"512 Banque au débit, 627 Services bancaires au crédit : {eur2(frais)}",
                         f"627 Services bancaires au débit, 411 Clients au crédit : {eur2(frais)}",
                         "Aucune : la banque s'en occupe"],
                        "Frais bancaires : 627 au débit, 512 au crédit.", S_EX)
        q_ecr_vir = Q("Écriture de régularisation",
                      f"Quelle écriture passes-tu pour le virement reçu de {client} ?",
                      f"512 Banque au débit, 411 Clients au crédit : {eur2(vir)}",
                      [f"411 Clients au débit, 512 Banque au crédit : {eur2(vir)}",
                       f"512 Banque au débit, 401 Fournisseurs au crédit : {eur2(vir)}",
                       "Aucune : il est déjà sur le relevé"],
                      "Un encaissement client vu sur le relevé : 512 au débit, 411 Clients au crédit.", S_EX)

        q_reci = Q("Réciprocité",
                   f"La remise de chèques n° {num_rem} est au débit du compte 512 de {nom}. Quand elle arrivera sur le relevé de {banque}, dans quelle colonne sera-t-elle ?",
                   "Au crédit : les deux documents sont tenus en sens inverse",
                   ["Au débit : les deux documents sont tenus dans le même sens", "Elle n'apparaîtra jamais sur le relevé", "Dans la colonne « Solde »"],
                   "Réciprocité : un encaissement est au débit chez l'entreprise et au crédit sur le relevé.", S_RECI)
        q_chq_attente = Q("Chèque non encaissé",
                          f"Faut-il passer une écriture chez {nom} pour le chèque n° {num_chq} pas encore encaissé ?",
                          "Non : il est déjà enregistré ; on le surveille sur le relevé suivant",
                          ["Oui : on l'enregistre une deuxième fois, 401 au débit et 512 au crédit", "Oui : on l'annule, 512 au débit et 401 au crédit", "Non : on le supprime du compte 512"],
                          "Piège : enregistrer un chèque pas encore encaissé. Il est déjà chez l'entreprise : ne rien faire, le surveiller.",
                          S_PIEGES)
        ecart = sbanque - s512
        q_ecart = Q("État de rapprochement",
                    "Avant le rapprochement, quel est l'écart entre le solde du relevé et le solde du compte 512 ?",
                    eur2(abs(ecart)),
                    distincts(eur2(abs(ecart)), [eur2(sbanque + s512), eur2(abs(ecart) + 100), eur2(abs(vir - frais)), eur2(abs(rem - chq))]),
                    f"|{eur2(sbanque)} − {eur2(s512)}| = {eur2(abs(ecart))}. L'état de rapprochement explique cet écart.",
                    S_VOCA)
        q_inverse = Q("Soldes rectifiés différents",
                      "Un collègue trouve deux soldes rectifiés différents. Que doit-il faire ?",
                      "Chercher l'erreur : pointage, montants (chiffres inversés), calculs",
                      ["Modifier un chiffre pour que les soldes soient égaux", "Prendre la moyenne des deux soldes",
                       "Garder le solde de la banque, qui a toujours raison"],
                      "Piège : « arranger les chiffres ». Il faut chercher l'erreur.", S_PIEGES)
        q_pointage = Q("Pointage",
                       f"Sur le relevé de {banque}, deux chèques ont le même montant. Que vérifies-tu en pointant ?",
                       "La nature et le numéro de l'opération, pas seulement le montant",
                       ["Seulement le montant : il suffit pour reconnaître un chèque", "Seulement la date de l'opération", "Rien : on pointe le premier chèque trouvé"],
                       "Piège : pointer seulement sur le montant. On vérifie aussi la nature et le numéro (chèque, remise, virement).",
                       S_PIEGES)
        q_debiteur = Q("Solde débiteur",
                       f"Le compte 512 de {nom} a un solde débiteur. Qu'est-ce que cela veut dire ?",
                       "Le total du débit est plus grand que le total du crédit",
                       ["Le total du crédit est plus grand que le total du débit", "L'entreprise doit de l'argent à la banque",
                        "Le compte est fermé"],
                       "Solde débiteur : débit plus grand que le crédit. Solde créditeur : crédit plus grand que le débit.", S_VOCA)
        q_depart = Q("Méthode",
                     "Quelle est la première étape du rapprochement bancaire ?",
                     "Vérifier que les soldes de départ sont égaux",
                     ["Passer les écritures de régularisation dans le PGI", "Calculer les soldes rectifiés", "Demander un nouveau relevé à la banque"],
                     "Méthode : 1. soldes de départ égaux ; 2. pointer ; 3. placer les non pointés ; 4. soldes rectifiés égaux ; 5. enregistrer ce qui manquait.",
                     S_METH)

        extras_pool = [q_reci, q_chq_attente, q_ecart, q_inverse, q_pointage, q_debiteur, q_depart]
        base = [q_chq, q_vir, q_frais, q_rect_e, q_rect_b, q_ecr_frais, q_ecr_vir]
        if prelev:
            q_prel = Q("Opération non pointée",
                       f"Le prélèvement « {prelev[0]} » ({eur2(p)}) figure seulement sur le relevé. Que fais-tu ?",
                       "Je le place côté entreprise, en moins, puis je l'enregistre au crédit du 512",
                       ["Je le place côté banque, en moins, puis j'attends le relevé du mois suivant", "Je le place côté entreprise, en plus, puis je l'enregistre au débit du 512", "Je l'ignore : la banque l'a déjà enregistré"],
                       "Il manque chez l'entreprise : côté entreprise, en moins (décaissement). Étape 5 : on enregistre ce qui manquait chez l'entreprise.",
                       S_METH)
            base = base[:6] + [q_prel]
        extras = choisir_extras(extras_pool, i, 3)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees, "questions": base + extras})
    return sortie
