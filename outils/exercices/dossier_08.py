"""Dossier 8 · Régler les fournisseurs selon la procédure : 10 exercices à compléter.
Méthode : cours D8. Lettrage : forme inspirée des ateliers du CERPEG ; entreprises, factures et montants inventés."""
from commun import *

COMPETENCE = "2.2.2"
S_VOCA = "D8 · Fiche élève, partie 1 « Le vocabulaire »"
S_PROC = "D8 · Fiche élève, partie 2 « La procédure de règlement »"
S_ECH = "D8 · Fiche élève, partie 3 « Calculer une échéance »"
S_LOI = "D8 · Fiche élève, partie 4 « Ce que dit la loi »"
S_EX = "D8 · Fiche élève, partie 5 « L'exemple résolu : le compte 401 »"
S_PIEGES = "D8 · Fiche élève, partie 6 « Les pièges à éviter »"
C401, C512, C411, C607 = "401 Fournisseurs", "512 Banque", "411 Clients", "607 Achats de marchandises"
CPT = [C401, C411, C512, C607]
A_ECH = "Échéance = date de facture + nombre de jours. Compte les jours qui restent dans le mois, puis continue dans le mois suivant."
A_PAYE = "Avant de payer : bon à payer signé, échéance arrivée, RIB de la fiche fournisseur."
A_LET = "La même lettre relie une facture, ses avoirs et son règlement. Une ligne sans lettre explique le solde."
A_ECR = "Règlement : 401 Fournisseurs au débit (la dette diminue), 512 Banque au crédit (l'argent sort)."
D_ = date


def fin_mois(d):
    return (D_(d.year + d.month // 12, d.month % 12 + 1, 1) - timedelta(1)).day


def ech(d, n):
    e = d + timedelta(n)
    assert e.weekday() < 5, (d, n, e)
    return e


def exp_ech(nom, d, n):
    reste = fin_mois(d) - d.day
    e = ech(d, n)
    assert 0 < n - reste <= fin_mois(e)
    return f"{nom} : il reste {fin_mois(d)} − {d.day} = {reste} jours en {MOIS[d.month]}. {n} − {reste} = {n - reste} : échéance le {lettres(e)}."


def compte401(titre, lignes, lettres_=None):
    """lignes = [(date, libellé, sens, montant, lettre)]"""
    return tab(titre, ["Date", "Libellé", "Débit", "Crédit"], [[d, t, M(m) if s == "D" else "", M(m) if s == "C" else ""] for d, t, s, m, *_ in lignes])


def lettrage(lignes, consigne, expl, notion="Lettrage"):
    def cel(l):
        c = X(l) if l else {"t": "x", "r": None}
        c["court"] = 2
        return c
    return P(notion, "Le lettrage", consigne, ["Date", "Libellé", "Débit", "Crédit", "Lettre"], [[d, t, M(m) if s == "D" else "", M(m) if s == "C" else "", cel(l)] for d, t, s, m, l in lignes], A_LET, expl, S_EX)


def ex1():
    f = [("Papiers du Nord", D_(2027, 4, 12), 30), ("Encres & Cie", D_(2027, 5, 18), 30), ("Bureau Plus", D_(2027, 6, 8), 45), ("Stylos de France", D_(2027, 9, 20), 30)]
    return EX(1, "Calculer des échéances", "lumen", "Quatre factures arrivent avec leur bon à payer. Tu calcules la date limite de paiement de chacune.", [tab("Les factures", ["Fournisseur", "Date de facture", "Conditions"], [[n, jj(d), f"{k} jours date de facture"] for n, d, k in f], True)],
        [P("Calculer une échéance", "Les échéances", "Complète le calcul, puis écris la date (jj/mm/aaaa).", ["Fournisseur", "Jours restants dans le mois", "Jours dans le mois suivant", "Échéance"], [[n, L(fin_mois(d) - d.day, f"r{i}"), L(k - fin_mois(d) + d.day, None, k, **{f"r{i}": -1}), DT(ech(d, k))] for i, (n, d, k) in enumerate(f)],
           A_ECH + " Avril, juin, septembre et novembre ont 30 jours.", [exp_ech(n, d, k) for n, d, k in f], S_ECH, True),
         vf("Payer à l'échéance", [("On paie avant l'échéance pour être tranquille.", 0), ("On note l'échéance dans l'échéancier.", 1), ("Entre professionnels, le délai convenu peut être de 90 jours.", 0)], "Maximum légal : 60 jours après la date de la facture.", ["Payer à l'échéance garde l'argent dans l'entreprise jusque-là.", "90 jours dépassent le maximum de 60 jours."], S_LOI)])


def ex2():
    T = ["Bon à payer", "Échéancier", "Échéance", "RIB", "Lettrage", "Pénalités de retard"]
    e = ["La facture est contrôlée et reçoit le bon à payer", "L'échéance est calculée et notée dans l'échéancier", "On prépare le virement avec le RIB de la fiche fournisseur", "Le responsable valide le virement, le jour de l'échéance", "On enregistre le règlement, puis on lettre le compte"]
    ordre = [2, 4, 0, 3, 1]
    return EX(1, "Les mots et les étapes du règlement", "sport", "Tu prends en charge le règlement des fournisseurs. Tu révises d'abord la procédure.", [],
        [choix("Vocabulaire", "Le vocabulaire", "Choisis le terme qui correspond. Chaque terme sert une seule fois.", ["Définition", "Terme"], [("Accord écrit du responsable, après contrôle de la facture", T[0]), ("Liste des factures à payer, classées par date limite", T[1]), ("Date limite de paiement d'une facture", T[2]), ("Coordonnées bancaires du fournisseur", T[3]), ("Relier une facture, ses avoirs et son règlement par une même lettre", T[4]), ("Somme due au fournisseur pour chaque jour de retard", T[5])], T,
               "BAP : bon à payer. L'échéancier est la liste, l'échéance est la date.", ["Sans bon à payer, on ne paie pas."], S_VOCA),
         P("Procédure de règlement", "Dans l'ordre", "Numérote les étapes de 1 à 5.", ["Étape", "Numéro"], [[e[i], C(str(i + 1), ["1", "2", "3", "4", "5"], True)] for i in ordre], "On contrôle, on prévoit la date, on prépare, on valide, on enregistre.", [f"{i + 1}. {t}." for i, t in enumerate(e)], S_PROC, True)])


def ex3():
    R = ["Payer aujourd'hui", "Attendre l'échéance", "Bloquer et prévenir la responsable", "Vérifier par téléphone"]
    l = [("Bois des Vosges", "Signé", "14/06/2027", "Identique à la fiche", R[0]), ("Colles Martin", "Signé", "28/06/2027", "Identique à la fiche", R[1]), ("Quincaillerie du Lac", "Absent", "14/06/2027", "Identique à la fiche", R[2]), ("Vernis Pro", "Signé", "14/06/2027", "Nouveau RIB reçu par courriel", R[3]), ("Outils Réunis", "Signé", "14/06/2027", "Identique à la fiche", R[0])]
    return EX(1, "Payer ou ne pas payer ?", "morvan", "Nous sommes le lundi 14 juin 2027. Tu contrôles cinq factures avant de préparer les virements.", [tab("Les factures du jour", ["Fournisseur", "Bon à payer", "Échéance", "RIB"], [x[:4] for x in l], True)],
        [choix("Vérifier avant de payer", "La décision", "Que fais-tu pour chaque facture ?", ["Fournisseur", "Décision"], [(x[0], x[4]) for x in l], R, A_PAYE, ["Colles Martin : l'échéance est le 28 juin, il est trop tôt.", "Quincaillerie du Lac : pas de bon à payer, donc pas de paiement.", "Vernis Pro : on appelle le numéro de la fiche fournisseur avant de changer un RIB."], S_PIEGES, True),
         vf("Loi", [("Un paiement en retard peut coûter 40 € d'indemnité par facture.", 1), ("Sans accord, le délai est de 30 jours après la livraison.", 1), ("Les pénalités de retard se comptent une seule fois par an.", 0)], "Relis la partie « Ce que dit la loi ».", ["Les pénalités courent pour chaque jour de retard."], S_LOI)])


def ex4():
    l = [("04/03", "Facture F-210", "C", 1860, "A"), ("11/03", "Facture F-224", "C", 942, "B"), ("15/03", "Avoir sur la facture F-210", "D", 120, "A"), ("29/03", "Facture F-251", "C", 1315.5, None), ("05/04", "Virement, règlement de F-210", "D", 1740, "A"), ("12/04", "Virement, règlement de F-224", "D", 942, "B")]
    return EX(2, "Lettrer un compte fournisseur", "azur", "Tu contrôles le compte 401 Huiles de Provence au 12 avril.", [],
        [lettrage(l, "Écris la lettre A pour la facture F-210, puis B pour la suivante. Laisse vide ce qui n'est pas encore réglé.", ["Lettre A : 1 860,00 = 120,00 + 1 740,00.", "Lettre B : 942,00 = 942,00.", "F-251 n'a pas de règlement : elle reste sans lettre."]),
         P("Justifier un solde", "Le solde du compte", "Calcule et justifie le solde.", ["Question", "Réponse"], [["Total du crédit (€)", L(4117.5, "c")], ["Total du débit (€)", L(2802, "tdeb")], ["Solde créditeur (€)", L(1315.5, c=1, tdeb=-1)], ["Facture qui explique ce solde", C("F-251", ["F-210", "F-224", "F-251"], True)]], "Crédit = factures. Débit = avoirs et règlements. Solde = crédit − débit.",
           ["1 860,00 + 942,00 + 1 315,50 = 4 117,50 €.", "120,00 + 1 740,00 + 942,00 = 2 802,00 €.", "4 117,50 − 2 802,00 = 1 315,50 € : c'est la facture F-251, encore à payer."], S_EX, True)])


def ex5():
    f = [("Tissus Lyonnais", 2460, 180), ("Boutons Rétro", 734.4, 0), ("Fils de Lin", 1518, 96.6)]
    t = sum(a - b for _, a, b in f)
    return EX(2, "Payer une facture avec un avoir", "arlequin", "Trois factures arrivent à échéance aujourd'hui. Deux fournisseurs ont envoyé un avoir : attention au montant à payer.", [tab("Factures et avoirs", ["Fournisseur", "Facture TTC", "Avoir TTC"], [[n, E(a), E(b) if b else "Aucun"] for n, a, b in f])],
        [P("Déduire un avoir", "Les montants à payer", "Calcule chaque virement et le total.", ["Fournisseur", "Montant à payer (€)"], [[n, L(a - b, f"m{i}")] for i, (n, a, b) in enumerate(f)] + [["Total des virements", L(t, m0=1, m1=1, m2=1)]], "Montant à payer = facture − avoir.",
           [f"Tissus Lyonnais : {somme(2460, [-180])}", f"Fils de Lin : {somme(1518, [-96.6])}", f"Total : {somme(2280, [734.4, 1421.4])}"], S_PIEGES),
         ECR("Enregistrer un règlement", "L'écriture du virement", "Enregistre le virement à Tissus Lyonnais.", [("Dette réglée", C401, L(2280, m0=1), None), ("Virement émis", C512, None, L(2280, m0=1))], CPT, A_ECR, ["401 au débit, 512 au crédit, pour 2 280,00 €."], S_EX),
         P("Lettrage", "Le lettrage de Tissus Lyonnais", "Quelles lignes portent la même lettre ?", ["Ligne du compte 401", "Lettre A ?"], [["Facture de 2 460,00 €", C("Oui", OUI_NON, True)], ["Avoir de 180,00 €", C("Oui", OUI_NON, True)], ["Virement de 2 280,00 €", C("Oui", OUI_NON, True)], ["Nouvelle facture de 310,00 €, reçue ce matin", C("Non", OUI_NON, True)]], A_LET, ["2 460,00 = 180,00 + 2 280,00.", "La nouvelle facture n'est pas réglée : pas de lettre."], S_EX, True)])


def ex6():
    d1, d2 = D_(2027, 1, 13), D_(2027, 1, 26)
    return EX(2, "De l'échéance au solde du compte", "maelle", "Cacao des Îles t'envoie deux factures en janvier. Tu suis son compte jusqu'à fin février 2027.",
        [tab("Les factures de Cacao des Îles", ["Facture", "Date", "Montant TTC", "Conditions"], [["F-88", jj(d1), E(3216), "30 jours date de facture"], ["F-93", jj(d2), E(1458), "30 jours date de facture"]]), txt("À savoir", "Les deux factures ont leur bon à payer. Le compte 401 Cacao des Îles était à zéro le 1er janvier.")],
        [P("Calculer une échéance", "Les échéances", "Écris les dates (jj/mm/aaaa).", ["Facture", "Échéance"], [["F-88", DT(ech(d1, 30))], ["F-93", DT(ech(d2, 30))]], A_ECH, [exp_ech("F-88", d1, 30), exp_ech("F-93", d2, 30)], S_ECH),
         ECR("Enregistrer un règlement", "Le règlement de la F-88", "Enregistre le virement passé à l'échéance.", [("Règlement de F-88", C401, 3216, None), ("Virement émis", C512, None, 3216)], CPT, A_ECR, ["La dette diminue : 401 au débit. L'argent sort : 512 au crédit."], S_EX),
         P("Justifier un solde", "Le solde du compte 401", "Chaque facture est payée le jour de son échéance. Donne le solde créditeur à chaque date (0 si tout est payé).", ["Date, en fin de journée", "Solde créditeur (€)"], [["20 janvier 2027", N(3216)], ["31 janvier 2027", N(4674)], ["15 février 2027", N(1458)], ["28 février 2027", N(0)]],
           "Ajoute les factures reçues, retranche celles déjà payées.", ["20 janvier : F-88 seulement, 3 216,00 €.", "31 janvier : 3 216,00 + 1 458,00 = 4 674,00 €.", "15 février : F-88 est payée depuis le 12 février, il reste F-93, 1 458,00 €.", "28 février : F-93 est payée depuis le 25 février."], S_EX)])


def ex7():
    l = [("Farines de Beauce", D_(2027, 8, 9), 30, 1284, 0), ("Œufs Plein Air", D_(2027, 8, 10), 30, 462.5, 0), ("Métal Déco", D_(2027, 8, 25), 30, 2140, 0), ("Beurre des Prés", D_(2027, 7, 26), 45, 875.6, 45.6)]
    lun, ven = D_(2027, 9, 6), D_(2027, 9, 10)
    e = [ech(d, k) for _, d, k, _, _ in l]
    sem = [lun <= x <= ven for x in e]
    assert sem == [True, True, False, True], e
    net = [a - b for *_, a, b in l]
    tot = sum(x for x, s in zip(net, sem) if s)
    return EX(2, "Les virements de la semaine", "lacombe", "Tu prépares les virements de la semaine du lundi 6 au vendredi 10 septembre 2027. Toutes les factures ont leur bon à payer.", [tab("Les factures à payer", ["Fournisseur", "Date", "Conditions", "Facture TTC", "Avoir TTC"], [[n, jj(d), f"{k} jours", E(a), E(b) if b else "Aucun"] for n, d, k, a, b in l], True)],
        [P("Échéancier", "L'échéancier", "Calcule l'échéance (jj/mm/aaaa), puis décide.", ["Fournisseur", "Échéance", "À payer cette semaine ?"], [[x[0], DT(y), C("Oui" if s else "Non", OUI_NON, True)] for x, y, s in zip(l, e, sem)], A_ECH + " Juillet et août ont 31 jours.", [f"{n} : {jj(d)} + {k} jours = {jj(x)}." for (n, d, k, *_), x in zip(l, e)], S_ECH, True),
         P("Préparer les virements", "Les montants", "Calcule les virements de la semaine. Écris 0 si la facture ne se paie pas cette semaine.", ["Fournisseur", "Virement (€)"], [[x[0], L(m if s else 0, f"v{i}")] for i, (x, m, s) in enumerate(zip(l, net, sem))] + [["Total de la semaine", L(tot, v0=1, v1=1, v2=1, v3=1)]], "Facture − avoir, seulement pour les échéances de la semaine.",
           ["Beurre des Prés : 875,60 − 45,60 = 830,00 €.", f"Total : {somme(1284, [462.5, 830])}", "Métal Déco sera payé à son échéance, le 24 septembre."], S_PROC),
         P("Trésorerie", "Le solde de la banque", "Le compte en banque a 3 900,00 € lundi matin.", ["Question", "Réponse"], [["Solde après les virements (€)", L(3900 - tot, "s")], ["Peut-on tout payer ?", C("Oui", OUI_NON, True)]], "Solde de départ − total des virements.", [somme(3900, [-tot])], S_PROC, True)])


def ex8():
    l = [("02/06", "Facture F-301", "C", 2184, "A"), ("16/06", "Facture F-318", "C", 966, "B"), ("02/07", "Virement, règlement de F-301", "D", 2184, "A"), ("13/07", "Facture F-340", "C", 1452, "C"), ("16/07", "Virement, règlement de F-318", "D", 966, "B"), ("23/07", "Avoir sur la facture F-340", "D", 252, "C")]
    return EX(3, "Répondre à une relance", "graphea", "Le 27 juillet 2027, Encres Mercier te relance : « Vos factures F-301 et F-340 sont impayées. Merci de nous verser 3 636,00 € aujourd'hui. » Tu vérifies avant de répondre.",
        [txt("Conditions d'Encres Mercier", "Paiement à 30 jours date de facture. La facture F-340 est datée du 13 juillet 2027.")],
        [lettrage(l, "Écris A pour F-301, B pour F-318 et C pour F-340. Un avoir prend la lettre de sa facture.", ["A : 2 184,00 = 2 184,00.", "B : 966,00 = 966,00.", "C : l'avoir est relié à F-340, mais le règlement n'a pas encore eu lieu."]),
         P("Vérifier une relance", "La vérification", "Analyse la demande du fournisseur.", ["Question", "Réponse"], [["La facture F-301 est-elle déjà payée ?", C("Oui", OUI_NON, True)], ["À quelle date ? (jj/mm)", {**X("02/07", "2/7", "02/07/2027", "2 juillet"), "court": 1}], ["Reste à payer sur F-340, après l'avoir (€)", L(1200)], ["Échéance de F-340 (jj/mm/aaaa)", DT(ech(D_(2027, 7, 13), 30))], ["F-340 est-elle en retard le 27 juillet ?", C("Non", OUI_NON, True)]],
           "Cherche les règlements dans le compte, puis calcule l'échéance.", ["F-301 est lettrée : elle a été réglée le 2 juillet.", "F-340 : 1 452,00 − 252,00 = 1 200,00 €.", "Il reste 31 − 13 = 18 jours en juillet. 30 − 18 = 12 : échéance le 12 août."], S_PIEGES, True),
         P("Répondre au fournisseur", "Le courriel", "Complète ta réponse.", ["Phrase", "À compléter"], [["Votre facture F-301 a été réglée par…", C("virement", ["virement", "chèque", "espèces"])], ["Pour F-340, nous avons reçu votre… de 252,00 €.", C("avoir", ["avoir", "devis", "bon de livraison"])], ["Nous réglerons 1 200,00 €…", C("à l'échéance", ["à l'échéance", "aujourd'hui", "dans 90 jours"])], ["Montant versé aujourd'hui (€)", N(0)]],
           "Reste poli et précis : date, moyen de paiement, montant.", ["Payer les 3 636,00 € demandés, c'était payer deux fois la F-301 et oublier l'avoir."], S_PIEGES, True)])


def ex9():
    d = D_(2027, 3, 15)
    e, p = ech(d, 30), D_(2027, 4, 26)
    r = (p - e).days
    return EX(3, "Un retard et un faux RIB", "montel", "Deux problèmes arrivent en même temps au service comptable. Nous sommes le lundi 26 avril 2027.",
        [txt("Problème 1 · Pneus Express", f"Facture du {jj(d)}, 2 640,00 € TTC, à 30 jours date de facture. Elle a été oubliée. Tu la paies aujourd'hui. Le fournisseur réclame 1,30 € de pénalités par jour de retard et l'indemnité forfaitaire."),
         txt("Problème 2 · Huiles Moteur", "Un courriel d'une adresse inconnue annonce un nouveau RIB pour la facture de 578,40 € qui arrive à échéance aujourd'hui. Sur la fiche fournisseur : 01 99 00 66 12. Dans le courriel : 07 99 00 00 01.")],
        [P("Retard de paiement", "Le coût du retard", "Calcule ce que coûte l'oubli.", ["Calcul", "Réponse"], [["Échéance de la facture (jj/mm/aaaa)", DT(e)], ["Nombre de jours de retard", L(r, "j")], ["Pénalités de retard (€)", L(r * 1.3, "p", j=1.3)], ["Indemnité forfaitaire (€)", L(40, "i")], ["Total à verser à Pneus Express (€)", L(2640 + r * 1.3 + 40, p=1, i=1, cste=2640)]], A_ECH + " Indemnité forfaitaire : 40 € par facture.",
           [exp_ech("Facture", d, 30), f"Du {lettres(e)} au {lettres(p)} : 26 − {e.day} = {r} jours de retard.", f"{r} × 1,30 = {M(r*1.3)} €.", somme(2640, [r * 1.3, 40])], S_LOI, True),
         choix("RIB", "Le faux RIB", "Que fais-tu pour Huiles Moteur ?", ["Action", "Je le fais ?"], [("Changer le RIB dans la fiche", "Non"), ("Appeler le 01 99 00 66 12", "Oui"), ("Appeler le 07 99 00 00 01", "Non"), ("Prévenir le responsable", "Oui"), ("Payer sur le nouveau compte pour éviter un retard", "Non")], OUI_NON, "On appelle toujours le numéro de la fiche fournisseur.", ["Le numéro du courriel peut être celui du fraudeur."], S_PIEGES, True),
         choix("Éviter les retards", "Pour ne plus oublier", "Quelle habitude évite un nouveau retard ?", ["Habitude", "Utile ?"], [("Noter chaque échéance dans l'échéancier", "Oui"), ("Regarder l'échéancier chaque semaine", "Oui"), ("Payer toutes les factures dès leur arrivée", "Non")], OUI_NON, "On paie à l'échéance : ni avant, ni après.", ["Payer trop tôt fait sortir l'argent plus vite que prévu."], S_PROC, True)])


def ex10():
    f = [("Gourdes Alpines", D_(2027, 10, 4), 30, 1120, 0, "03/11/2027", 1120), ("Ballons & Cie", D_(2027, 10, 11), 30, 648, 60, "10/11/2027", 648), ("Tapis Forme", D_(2027, 10, 18), 30, 925, 0, "18/11/2027", 925), ("Vestiaire Pro", D_(2027, 10, 5), 45, 1536, 0, "19/11/2027", 1356)]
    J = ["Juste", "Échéance fausse", "Avoir oublié", "Montant mal recopié"]
    a = [J[0], J[2], J[1], J[3]]
    ok = [x[3] - x[4] for x in f]
    f_ok = sum(ok)
    return EX(3, "Contrôler l'échéancier d'un collègue", ("Cap Forme", "salle de sport", "à la salle Cap Forme"), "Avant de valider les virements de novembre, tu contrôles l'échéancier préparé par Inès. Une seule ligne est juste.",
        [tab("Les factures (exactes)", ["Fournisseur", "Date", "Conditions", "Facture TTC", "Avoir TTC"], [[n, jj(d), f"{k} jours", E(m), E(v) if v else "Aucun"] for n, d, k, m, v, *_ in f], True), tab("L'échéancier d'Inès", ["Fournisseur", "Échéance", "À payer"], [[x[0], x[5], E(x[6])] for x in f], True)],
        [choix("Contrôler un échéancier", "Le contrôle", "Trouve l'erreur de chaque ligne.", ["Ligne", "Ton avis"], [(x[0], y) for x, y in zip(f, a)], J, A_ECH + " À payer = facture − avoir.", ["Ballons & Cie : l'avoir de 60,00 € n'est pas déduit.", "Tapis Forme : octobre a 31 jours, l'échéance est le 17 novembre.", "Vestiaire Pro : 1 356,00 € au lieu de 1 536,00 €, les chiffres sont inversés."], S_PIEGES, True),
         P("Corriger", "L'échéancier corrigé", "Écris les bonnes valeurs.", ["Fournisseur", "Échéance", "À payer (€)"], [[x[0], DT(ech(x[1], x[2])), L(m, f"m{i}")] for i, (x, m) in enumerate(zip(f, ok))] + [["Total de novembre", "", L(f_ok, m0=1, m1=1, m2=1, m3=1)]], A_ECH, [exp_ech(x[0], x[1], x[2]) for x in f] + [f"Total : {somme(ok[0], ok[1:])}"], S_ECH, True),
         DC("Enregistrer un règlement", "Le premier virement", "Enregistre le règlement de Ballons & Cie à l'échéance.", [("Virement à Ballons & Cie", C401, C512, L(588, m1=1))], CPT, A_ECR, ["648,00 − 60,00 = 588,00 €."], S_EX)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
