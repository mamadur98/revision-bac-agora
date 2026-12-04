"""Thème 2.1.2 · Assurer le suivi des enregistrements des factures d'achats (D3)."""
from commun import Q, distincts, choisir_extras, eur2, D, arrondi, nombre

COMPETENCE = "2.1.2"

S_CALC = "D3 · Fiche élève, partie 3 « Les calculs et l'enregistrement »"
S_METH = "D3 · Fiche élève, partie 4 « Contrôler avant d'enregistrer »"
S_PIEGES = "D3 · Fiche élève, partie 5 « Les pièges à éviter »"
S_VOCA = "D3 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_AVOIR = "D3 · Fiche professeur, corrigé des questions 4 à 6 et du jeu oral"
TVA = D("0.20")

# acheteur, secteur, fournisseur, réf., article (pluriel), responsable,
# qté commandée, qté acceptée, prix unitaire, remise %, port, type d'erreur, valeur fausse
ENTREPRISES = [
    ("Atelier Cuir Marin", "maroquinerie", "Tannerie du Lot", "PC-10", "peaux de cuir", "Mme Roche",
     120, 115, "18.50", 2, "45.00", "quantite", None),
    ("Brasserie des Trois Ponts", "brasserie artisanale", "Verrerie Castel", "BT-33", "bouteilles 33 cl", "M. Kessler",
     2000, 2000, "0.40", 5, "60.00", "remise", 2),
    ("Menuiserie Vasseur", "menuiserie", "Quincaillerie Ardent", "CH-12", "charnières", "Mme Vasseur",
     400, 400, "2.50", 4, "30.00", "port", "48.00"),
    ("Savonnerie Azur", "savonnerie artisanale", "Huiles du Midi", "HO-05", "bidons d'huile d'olive 5 L", "M. Ferrand",
     60, 60, "32.00", 5, "40.00", "prix", "34.00"),
    ("Cycles Barnier", "magasin de cycles", "Pédalux", "PD-02", "paires de pédales", "Mme Okafor",
     150, 150, "14.00", 3, "25.00", "conforme", None),
    ("Restaurant Le Pressoir", "restaurant", "Vaisselle Pro", "AS-27", "assiettes plates", "M. Lambert",
     240, 228, "6.25", 4, "35.00", "quantite", None),
    ("Fleurs & Saisons", "fleuriste", "Céramiques Volane", "VA-18", "vases en céramique", "Mme Da Silva",
     80, 80, "12.50", 6, "20.00", "remise", 3),
    ("Garage Montel", "garage automobile", "Autopièces Rhône", "FH-09", "filtres à huile", "M. Montel",
     200, 200, "4.80", 5, "28.00", "port", "42.00"),
    ("Pâtisserie Clémence", "pâtisserie", "Emballages Dorval", "BG-20", "boîtes à gâteaux", "Mme Clément",
     500, 480, "1.00", 2, "18.00", "quantite", None),
    ("Opticiens Lafarge", "magasin d'optique", "Étuis Optima", "ET-01", "étuis à lunettes", "M. Lafarge",
     300, 300, "3.20", 5, "22.00", "prix", "3.50"),
]

ERREURS = {
    "quantite": ("La quantité facturée", "le bon de réception", "607 Achats de marchandises"),
    "remise": ("Le taux de remise", "le bon de commande", "609 Rabais, remises et ristournes obtenus"),
    "port": ("Les frais de port", "le bon de commande", "6241 Transports sur achats"),
    "prix": ("Le prix unitaire", "le bon de commande", "607 Achats de marchandises"),
}


def facture(qte, prix, remise, port):
    brut = arrondi(D(qte) * D(prix))
    rem = arrondi(brut * D(remise) / 100)
    assert rem == brut * D(remise) / 100, ("remise pas ronde", qte, prix, remise)
    net = brut - rem
    ht = net + D(port)
    tva = arrondi(ht * TVA)
    assert tva == ht * TVA, ("TVA pas ronde", ht)
    return {"brut": brut, "remise": rem, "net": net, "port": D(port), "ht": ht, "tva": tva, "ttc": ht + tva}


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        (nom, secteur, fourn, ref, arts, resp, qc, qa, prix, remise, port, erreur, faux_val) = e
        juste = facture(qa, prix, remise, port)
        recue_param = {"qte": qa, "prix": prix, "remise": remise, "port": port}
        if erreur == "quantite":
            recue_param["qte"] = qc
        elif erreur == "remise":
            recue_param["remise"] = faux_val
        elif erreur == "port":
            recue_param["port"] = faux_val
        elif erreur == "prix":
            recue_param["prix"] = faux_val
        recue = facture(**recue_param)
        ecart_ttc = recue["ttc"] - juste["ttc"]
        ecart_ht = recue["ht"] - juste["ht"]
        conforme = erreur == "conforme"
        assert conforme == (ecart_ttc == 0)

        refuses = qc - qa
        donnees = [
            ["Bon de commande", f"{qc} {arts} ({ref}) à {eur2(prix)} · remise {remise} % · port {eur2(port)} HT"],
            ["Bon de réception", f"Quantité acceptée : {qa}" + (f" · quantité refusée : {refuses} (articles abîmés)" if refuses else " · aucun refus")],
            ["Facture reçue", f"{recue_param['qte']} {arts} à {eur2(recue_param['prix'])} · remise {recue_param['remise']} % · "
                              f"port {eur2(recue_param['port'])} · net à payer {eur2(recue['ttc'])}"],
            ["TVA", "20 %"],
        ]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. {fourn} envoie sa facture. Avant de l'enregistrer dans le PGI, "
                    f"{resp} te demande de la contrôler avec le bon de commande et le bon de réception.")

        def montant(notion, question, cle, candidats, expl, source=S_CALC):
            bonne = eur2(juste[cle])
            return Q(notion, question, bonne, distincts(bonne, [eur2(x) for x in candidats]), expl, source)

        q_brut = montant("Montant brut", "Quel est le montant brut de la facture correcte (ce que l'entreprise doit vraiment) ?", "brut",
                         [D(qc) * D(prix), juste["net"], D(qa) * D(recue_param["prix"]), juste["brut"] + juste["port"], juste["brut"] * 2],
                         f"Brut = quantité acceptée × prix unitaire du bon de commande = {qa} × {eur2(prix)} = {eur2(juste['brut'])}.")
        q_net = montant("Net commercial", "Quel est le net commercial de la facture correcte ?", "net",
                        [juste["brut"], juste["ht"], juste["brut"] - D(remise), juste["remise"], juste["net"] + 10],
                        f"Remise = {eur2(juste['brut'])} × {remise} % = {eur2(juste['remise'])} ; net commercial = brut − remise = {eur2(juste['net'])}.")
        q_ht = montant("Total HT", "Quel est le total HT de la facture correcte ?", "ht",
                       [juste["net"], juste["brut"] + juste["port"], juste["ttc"], juste["ht"] - 2 * juste["port"], juste["ht"] + 1],
                       f"Total HT = net commercial + frais de port = {eur2(juste['net'])} + {eur2(port)} = {eur2(juste['ht'])}.")
        q_tva = montant("TVA déductible", "Quel est le montant de la TVA (20 %) de la facture correcte ?", "tva",
                        [arrondi(juste["net"] * TVA), arrondi(juste["ttc"] * TVA), arrondi(juste["ht"] * D("0.055")), juste["tva"] + 10],
                        f"TVA = total HT × 20 % = {eur2(juste['ht'])} × 20 % = {eur2(juste['tva'])}. Piège : ne pas oublier les frais de port.",
                        S_PIEGES)
        q_ttc = montant("Net à payer TTC", "Quel est le net à payer TTC de la facture correcte ?", "ttc",
                        [juste["ht"], recue["ttc"] if not conforme else juste["ttc"] + 100, juste["net"] + juste["tva"], juste["ttc"] + juste["port"]],
                        f"Net à payer = total HT + TVA = {eur2(juste['ht'])} + {eur2(juste['tva'])} = {eur2(juste['ttc'])}.")

        if conforme:
            q_controle = Q("Rapprochement",
                           f"Compare la facture de {fourn} avec le bon de commande et le bon de réception. Que constates-tu ?",
                           "Elle est conforme : je peux l'enregistrer dans le PGI",
                           ["La quantité facturée est fausse : je demande un avoir",
                            "La remise est fausse : je demande un avoir",
                            "Les frais de port sont faux : je ne paie pas"],
                           "Quantité facturée = quantité acceptée au bon de réception ; prix, remise et port = bon de commande. Tout est conforme : on enregistre.",
                           S_METH)
            q_ecart = Q("Rapprochement",
                        "La facture reçue est conforme. Quel montant faut-il enregistrer au crédit du compte fournisseur 401 ?",
                        eur2(juste["ttc"]),
                        distincts(eur2(juste["ttc"]), [eur2(juste["ht"]), eur2(juste["net"]), eur2(juste["tva"])]),
                        f"Le fournisseur va au crédit pour le net à payer TTC : {eur2(juste['ttc'])}.",
                        S_CALC)
            q_suite = Q("Procédure", "La facture est conforme. Que fais-tu ?",
                        "Je l'enregistre dans le PGI pour qu'elle soit payée à l'échéance",
                        ["Je demande un avoir au fournisseur", "Je la jette, le bon de réception suffit",
                         "Je la mets de côté sans l'enregistrer"],
                        "Tout est conforme : j'enregistre dans le PGI. Une erreur : je préviens mon responsable et je réclame un avoir.", S_METH)
        else:
            elem, doc, compte_avoir = ERREURS[erreur]
            autres = [x for k, x in ERREURS.items() if k != erreur and x[0] != elem]
            q_controle = Q("Rapprochement",
                           f"Compare la facture de {fourn} avec le bon de commande et le bon de réception. Quelle erreur trouves-tu, et quel document la prouve ?",
                           f"{elem} : {doc} le prouve",
                           distincts(f"{elem} : {doc} le prouve",
                                     [f"{elem} : le bon de livraison le prouve"] + [f"{a[0]} : {a[1]} le prouve" for a in autres]
                                     + ["Aucune erreur : la facture est conforme"]),
                           "On compare les quantités avec le bon de réception (ce qui a été accepté), et le prix, la remise et le port avec le bon de commande.",
                           S_METH)
            q_ecart = Q("Avoir",
                        f"De combien la facture reçue dépasse-t-elle la facture correcte ? (montant de l'avoir à demander, TTC)",
                        eur2(ecart_ttc),
                        distincts(eur2(ecart_ttc), [eur2(ecart_ht), eur2(ecart_ttc * 2), eur2(arrondi(ecart_ht * D("0.2"))), eur2(ecart_ttc + 10)]),
                        f"Facture reçue {eur2(recue['ttc'])} − facture correcte {eur2(juste['ttc'])} = {eur2(ecart_ttc)} TTC "
                        f"(soit {eur2(ecart_ht)} HT + {eur2(ecart_ttc - ecart_ht)} de TVA).",
                        S_AVOIR)
            q_suite = Q("Procédure",
                        "La facture contient une erreur. Que fais-tu ?",
                        f"Je ne la paie pas telle quelle : je préviens {resp} et je réclame un avoir au fournisseur",
                        ["Je la paie et je réclamerai plus tard", "Je corrige moi-même la facture au stylo et je la paie",
                         "Je l'enregistre et je n'en parle à personne"],
                        "Une erreur : je ne paie pas, je demande un avoir. Piège : payer une facture fausse en se disant qu'on réclamera plus tard.",
                        S_METH)

        q_401 = Q("Enregistrement",
                  f"Dans le PGI, où enregistre-t-on le fournisseur {fourn} pour cette facture d'achat ?",
                  "Au crédit du compte 401, pour le net à payer TTC",
                  ["Au débit du compte 401, pour le net à payer TTC", "Au crédit du compte 607, pour le total HT",
                   "Au débit du compte 44566, pour le net commercial"],
                  "Une facture d'achat : 607, 6241 et 44566 au débit, 401 au crédit (on doit de l'argent au fournisseur).", S_CALC)
        q_607 = Q("Enregistrement",
                  "Quel montant enregistre-t-on au débit du compte 607 « Achats de marchandises » pour la facture correcte ?",
                  eur2(juste["net"]),
                  distincts(eur2(juste["net"]), [eur2(juste["ht"]), eur2(juste["ttc"]), eur2(juste["brut"])]),
                  f"Le compte 607 reçoit le net commercial ({eur2(juste['net'])}) ; le port va au 6241 ({eur2(port)}) et la TVA au 44566 ({eur2(juste['tva'])}).",
                  S_CALC)
        q_6241 = Q("Enregistrement",
                   f"Sur quel compte enregistre-t-on les frais de port de {eur2(port)} ?",
                   "6241 Transports sur achats, au débit",
                   ["607 Achats de marchandises, au crédit", "401 Fournisseur, au débit", "44566 TVA déductible, au débit"],
                   "Écriture d'une facture d'achat : 607 (net commercial), 6241 (frais de port), 44566 (TVA) au débit ; 401 au crédit.", S_CALC)
        q_avoir_ecr = Q("Avoir",
                        f"{fourn} envoie un avoir. Comment l'enregistre-t-on ?",
                        "À l'envers d'une facture : le compte fournisseur 401 au débit",
                        ["Comme une facture : le compte 401 au crédit", "Uniquement sur le compte 44566",
                         "On ne l'enregistre pas, on le garde dans un classeur"],
                        "Un avoir annule tout ou partie d'une facture : il s'enregistre à l'envers, le fournisseur 401 au débit.", S_CALC)
        q_ordre = Q("Chaîne des documents",
                    f"Chez {nom}, quel document vient juste après le bon de livraison ?",
                    "Le bon de réception",
                    ["Le bon de commande", "La facture", "La demande d'achat"],
                    "Ordre : demande d'achat, bon de commande, bon de livraison, bon de réception, facture, règlement.",
                    "D3 · Fiche professeur, corrigé de la question 1")
        q_bl = Q("Bon de réception",
                 f"Pour vérifier la quantité facturée par {fourn}, avec quel document compares-tu ?",
                 "Le bon de réception : il montre ce qui a été accepté",
                 ["Le bon de livraison : il montre ce que le transporteur a apporté", "Le bon de commande seulement",
                  "Le relevé bancaire"],
                 "Piège : comparer avec le bon de livraison. Les articles refusés n'y apparaissent pas ; c'est le bon de réception qui compte.",
                 S_PIEGES)
        q_44566 = Q("TVA déductible",
                    f"Que représente le compte 44566 « TVA déductible » sur la facture de {fourn} ?",
                    "La TVA payée au fournisseur, que l'entreprise récupère",
                    ["La TVA collectée sur les ventes de l'entreprise", "La remise accordée par le fournisseur",
                     "Les frais de port facturés"],
                    "TVA déductible : TVA payée au fournisseur, que l'entreprise récupère.", S_VOCA)

        pool = [q_401, q_607, q_6241, q_avoir_ecr, q_ordre, q_bl, q_44566]
        extras = choisir_extras(pool, i, 2)
        sortie.append({
            "entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
            "questions": [q_brut, q_net, q_ht, q_tva, q_ttc, q_controle, q_ecart, q_suite] + extras,
        })
    return sortie
