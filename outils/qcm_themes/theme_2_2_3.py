"""Thème 2.2.3 · Assurer le suivi des enregistrements des mouvements de trésorerie (D9)."""
from commun import Q, distincts, choisir_extras, eur2, D

COMPETENCE = "2.2.3"

S_VOCA = "D9 · Fiche élève, partie 1 « Le vocabulaire »"
S_REGLE = "D9 · Fiche élève, partie 2 « La règle du débit et du crédit »"
S_METH = "D9 · Fiche élève, partie 3 « La méthode en 5 étapes »"
S_TROIS = "D9 · Fiche élève, partie 4 « Trois règles à connaître »"
S_EX = "D9 · Fiche élève, partie 5 « L'exemple résolu »"
S_PIEGES = "D9 · Fiche élève, partie 6 « Les pièges à éviter »"


def M(s):
    return D(s.replace(" ", ""))


# entreprise, secteur, responsable, virement client (client, montant), subvention (organisme, montant),
# virement fournisseur (fournisseur, montant), fonds de caisse, ventes en caisse (3), achats en caisse [(libellé, compte, montant)] (2),
# ticket oublié (libellé, montant)
ENTREPRISES = [
    ("Fleurs & Saisons", "fleuriste", "Mme Da Silva", ("Mariages Prestige", "2 160.00"), ("la Région", "1 500.00"), ("Horticulture Vallet", "980.40"),
     "200.00", ["245.50", "318.00", "192.40"], [("Enveloppes", "606", "18.00"), ("Rubans", "606", "27.60")], ("Sacs en papier", "9.80")),
    ("Garage Montel", "garage automobile", "M. Montel", ("Taxis du Lac", "3 480.00"), ("la commune", "2 000.00"), ("Autopièces Rhône", "1 764.00"),
     "300.00", ["412.00", "268.50", "355.00"], [("Ramettes de papier", "606", "24.00"), ("Produits d'entretien", "606", "31.90")], ("Ampoules", "14.50")),
    ("Biscuiterie Lacombe", "biscuiterie", "M. Aubert", ("Épicerie Au Bon Panier", "1 896.00"), ("la Région", "3 000.00"), ("Farines Beauce", "2 412.00"),
     "150.00", ["186.20", "224.00", "157.80"], [("Ramettes de papier", "606", "22.00"), ("Stylos", "606", "12.60")], ("Ruban adhésif", "6.40")),
    ("Cycles Barnier", "magasin de cycles", "Mme Okafor", ("Office de tourisme d'Annecy", "4 200.00"), ("le département", "2 500.00"), ("Pédalux", "2 875.20"),
     "250.00", ["390.00", "145.50", "512.00"], [("Cahier de caisse", "606", "30.00"), ("Chiffons", "606", "15.40")], ("Piles", "11.90")),
    ("Savonnerie Azur", "savonnerie artisanale", "Mme Ferrand", ("Boutique Les Senteurs", "1 356.00"), ("la Région", "1 200.00"), ("Huiles du Midi", "1 140.00"),
     "180.00", ["134.00", "276.40", "208.60"], [("Étiquettes", "606", "19.90"), ("Gobelets", "606", "21.60")], ("Ficelle", "7.50")),
    ("Papeterie Lumen", "magasin de fournitures", "M. Benali", ("Lycée Jean-Moulin", "2 748.00"), ("la commune", "800.00"), ("Papiers du Centre", "1 932.00"),
     "220.00", ["356.70", "289.00", "401.30"], [("Classeurs", "606", "16.80"), ("Produits ménagers", "606", "23.40")], ("Café pour les clients", "12.00")),
    ("Chocolaterie Maëlle", "chocolaterie", "Mme Haddad", ("Comité d'entreprise Solveo", "5 040.00"), ("la Région", "4 000.00"), ("Cacao Import", "3 216.00"),
     "300.00", ["482.50", "615.00", "338.90"], [("Rubans", "606", "34.00"), ("Rouleaux pour la caisse", "606", "27.00")], ("Papier cadeau", "13.20")),
    ("Atelier Cuir Marin", "maroquinerie", "Mme Roche", ("Hôtel Les Mouettes", "1 728.00"), ("la commune", "1 000.00"), ("Tannerie du Lot", "1 254.00"),
     "160.00", ["212.00", "175.40", "264.60"], [("Fil à coudre", "606", "18.50"), ("Gants", "606", "12.00")], ("Aiguilles", "8.90")),
    ("Restaurant Le Pressoir", "restaurant", "M. Lambert", ("Séminaires Odyssée", "2 940.00"), ("la Région", "2 200.00"), ("Primeurs du Val", "1 486.80"),
     "250.00", ["534.00", "467.50", "612.30"], [("Serviettes en papier", "606", "26.40"), ("Agrafes", "606", "14.40")], ("Bougies", "10.60")),
    ("Imprimerie Graphéa", "imprimerie", "Mme Nguyen", ("Festival Rock'n Loire", "6 120.00"), ("le département", "3 500.00"), ("Papeteries Delval", "4 008.00"),
     "200.00", ["148.00", "236.50", "184.20"], [("Feutres", "606", "28.80"), ("Cartouches", "606", "39.90")], ("Trombones", "4.70")),
]


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, resp, (client, vir), (organisme, subv), (fourn, paie), fonds, ventes, achats, (oubli, m_oubli) = e
        vir, subv, paie, fonds, m_oubli = M(vir), M(subv), M(paie), M(fonds), M(m_oubli)
        ventes = [M(v) for v in ventes]
        achats = [(l, c, M(m)) for l, c, m in achats]
        theorique = fonds + sum(ventes) - sum(m for _, _, m in achats)
        compte = theorique - m_oubli
        ecart = compte - theorique
        brouillard = [f"Fonds de caisse au matin : {eur2(fonds)}",
                      f"Ticket Z : ventes {eur2(ventes[0])} (entrée)",
                      f"{achats[0][0]} : {eur2(achats[0][2])} (sortie)",
                      f"Ticket Z : ventes {eur2(ventes[1])} (entrée)",
                      f"{achats[1][0]} : {eur2(achats[1][2])} (sortie)",
                      f"Ticket Z : ventes {eur2(ventes[2])} (entrée)"]
        donnees = [["Banque (relevé et avis)", f"virement reçu de {client} {eur2(vir)} ; subvention de {organisme} {eur2(subv)} ; "
                                               f"virement à {fourn} {eur2(paie)}"],
                   ["Brouillard de caisse de la semaine", brouillard],
                   ["Billetage en fin de semaine", eur2(compte)]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. Tu saisis dans le PGI les mouvements de trésorerie de la semaine "
                    f"et tu contrôles la caisse avec {resp}.")

        q_vir = Q("Encaissement en banque",
                  f"Quelle écriture saisis-tu pour le virement reçu de {client} ({eur2(vir)}) ?",
                  "512 Banque au débit, 411 Clients au crédit, dans le journal de banque (BQ)",
                  ["411 Clients au débit, 512 Banque au crédit, dans le journal de banque (BQ)",
                   "512 Banque au débit, 701 Ventes au crédit, dans le journal de caisse (CA)",
                   "530 Caisse au débit, 411 Clients au crédit, dans le journal de caisse (CA)"],
                  "Encaissement : la trésorerie augmente, elle est au débit. Le client qui paie est au crédit (411).", S_REGLE)
        q_subv = Q("Subvention",
                   f"Comment enregistres-tu la subvention de {organisme} ({eur2(subv)}) ?",
                   "512 Banque au débit, 741 Subventions d'exploitation au crédit",
                   ["512 Banque au débit, 701 Ventes au crédit", "741 Subventions d'exploitation au débit, 512 Banque au crédit",
                    "512 Banque au débit, 411 Clients au crédit"],
                   "Une subvention est une aide d'un organisme public, pas une vente : compte 741. Piège : l'enregistrer comme une vente.",
                   S_PIEGES)
        q_paie = Q("Décaissement en banque",
                   f"Quelle écriture saisis-tu pour le virement envoyé à {fourn} ({eur2(paie)}) ?",
                   "401 Fournisseurs au débit, 512 Banque au crédit",
                   ["512 Banque au débit, 401 Fournisseurs au crédit", "607 Achats au débit, 530 Caisse au crédit",
                    "401 Fournisseurs au crédit, 411 Clients au débit"],
                   "Décaissement : la trésorerie est au crédit. Piège : inverser débit et crédit pour un décaissement.", S_REGLE)
        l0, c0, m0 = achats[0]
        lib_c = "606 Achats non stockés"
        q_caisse = Q("Décaissement en caisse",
                     f"« {l0} » payés en espèces ({eur2(m0)}) : quelle écriture saisis-tu ?",
                     f"{lib_c} au débit, 530 Caisse au crédit, dans le journal de caisse (CA)",
                     [f"530 Caisse au débit, {lib_c} au crédit, dans le journal de caisse (CA)",
                      f"{lib_c} au débit, 512 Banque au crédit, dans le journal de banque (BQ)",
                      f"{lib_c} au débit, 530 Caisse au crédit, dans le journal de banque (BQ)"],
                     "Espèces : compte 530 Caisse et journal de caisse (CA). Décaissement : la trésorerie est au crédit.", S_EX)
        q_theo = Q("Solde théorique",
                   "D'après le brouillard, quel est le solde théorique de la caisse en fin de semaine ?",
                   eur2(theorique),
                   distincts(eur2(theorique), [eur2(theorique - fonds), eur2(theorique + 2 * sum(m for _, _, m in achats)),
                                               eur2(sum(ventes)), eur2(compte), eur2(theorique + 10)]),
                   f"{eur2(fonds)} + ventes {eur2(sum(ventes))} − sorties {eur2(sum(m for _, _, m in achats))} = {eur2(theorique)}.",
                   S_EX)
        q_ecart = Q("Écart de caisse",
                    f"Le billetage donne {eur2(compte)}. Quel est l'écart de caisse ?",
                    eur2(ecart),
                    distincts(eur2(ecart), [eur2(-ecart), eur2(ecart * 2), "0,00 €", eur2(ecart - 10)]),
                    f"Écart = compté − théorique = {eur2(compte)} − {eur2(theorique)} = {eur2(ecart)} : il manque {eur2(m_oubli)}.",
                    S_VOCA)
        q_faire = Q("Écart de caisse",
                    f"Il manque {eur2(m_oubli)} dans la caisse. Que fais-tu ?",
                    f"Je cherche la pièce oubliée et je préviens {resp}",
                    ["Je complète avec mon propre argent, pour que la caisse soit juste", "Je modifie le billetage pour qu'il soit juste",
                     "Je n'en parle pas : c'est un petit montant"],
                    f"Piège : combler un écart avec son argent. Dans l'exemple du cours, on retrouve le ticket oublié ; ici, ce pourrait être « {oubli} ».",
                    S_PIEGES)
        q_1000 = Q("Paiement en espèces",
                   f"Un client professionnel veut payer {nom} 1 200 € en espèces. Que fais-tu ?",
                   "Je refuse : entre professionnels, 1 000 € au maximum en espèces",
                   ["J'accepte : les espèces sont toujours autorisées entre professionnels", "J'accepte si c'est un bon client", "J'accepte et je ne l'enregistre pas"],
                   "Règle : 1 000 € au maximum en espèces quand un professionnel paie ou est payé.", S_TROIS)
        q_10ans = Q("Pièces justificatives",
                    "Combien de temps garde-t-on les pièces justificatives (tickets, avis de virement) ?",
                    "10 ans", ["1 an", "3 ans", "Jusqu'au prochain billetage"],
                    "Règle : on garde les pièces justificatives 10 ans.", S_TROIS)
        q_rouge = Q("Caisse jamais créditrice",
                    f"Le brouillard de caisse de {nom} pourrait-il afficher un solde négatif ?",
                    "Non : la caisse n'est jamais créditrice, même en fin de mois",
                    ["Oui, si on remet les espèces le lendemain", "Oui, comme un compte en banque", "Oui, en fin de mois seulement"],
                    "Règle : la caisse n'est jamais créditrice ; on ne peut pas sortir plus d'espèces qu'il n'y en a.", S_TROIS)
        q_piece = Q("Pas d'écriture sans pièce",
                    f"Un collègue te dit : « J'ai acheté de l'encre en espèces, mais j'ai perdu le ticket. Saisis 18 €. » Que fais-tu ?",
                    "Je demande la pièce : pas d'écriture sans pièce justificative",
                    ["Je saisis 18 € : c'est un petit montant et je lui fais confiance", "Je saisis 20 € pour arrondir", "Je saisis la dépense dans le journal de banque"],
                    "Méthode, étape 1 : je pars d'une pièce justificative. Piège : saisir une opération sans pièce.", S_PIEGES)
        q_billetage = Q("Billetage",
                        "Qu'est-ce que le billetage ?",
                        "Le comptage des billets et des pièces de la caisse",
                        ["La liste des factures à payer, classées par échéance", "Le relevé envoyé par la banque", "Le ticket Z de fin de journée"],
                        "Billetage : comptage des billets et des pièces. On le compare au solde théorique du brouillard.", S_VOCA)
        pool = [q_1000, q_10ans, q_rouge, q_piece, q_billetage]
        extras = choisir_extras(pool, i, 3)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_vir, q_subv, q_paie, q_caisse, q_theo, q_ecart, q_faire] + extras})
    return sortie
