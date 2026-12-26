"""Dossier 7 · Établir un état de rapprochement : 10 exercices à compléter.
Méthode : cours D7. Forme inspirée des ateliers de rapprochement du CERPEG ; entreprises, opérations et montants inventés."""
from commun import *

COMPETENCE = "2.2.1"
S_VOCA = "D7 · Fiche élève, partie 1 « Le vocabulaire »"
S_RECI = "D7 · Fiche élève, partie 2 « La réciprocité »"
S_METH = "D7 · Fiche élève, partie 3 « La méthode en 5 étapes »"
S_EX = "D7 · Fiche élève, partie 4 « L'exemple résolu »"
S_PIEGES = "D7 · Fiche élève, partie 5 « Les pièges à éviter »"
DCR = ["Débit", "Crédit"]
C512, C411, C627, C616, C401 = "512 Banque", "411 Clients", "627 Services bancaires", "616 Primes d'assurance", "401 Fournisseurs"
CPT = [C401, C411, C512, C616, C627]
NOUS, BQ = "Côté compte 512", "Côté relevé"
A_RECI = "Compte 512 : encaissement au débit, décaissement au crédit. Sur le relevé, c'est l'inverse."
A_PLACE = "Une opération non pointée se place du côté où elle manque. On ajoute les encaissements, on retranche les décaissements."
A_ENR = "On enregistre seulement ce qui manque dans le compte 512, donc ce que l'on découvre sur le relevé."


def rect(solde, lignes):
    return round(solde + sum(m for _, m in lignes), 2)


def etat(titre, cote, solde, lignes, p):
    """Un côté de l'état. lignes = [(libellé, montant signé)] ; cote : 512 (solde débiteur) ou banque (solde créditeur)."""
    nous = cote == NOUS
    def place(debit, cell):
        return [cell, N(None)] if debit else [N(None), cell]
    lg = [[("Solde débiteur" if nous else "Solde créditeur"), *([M(solde), ""] if nous else ["", M(solde)])]]
    for i, (n, m) in enumerate(lignes):
        lg.append([n, *place((m > 0) == nous, L(abs(m), f"{p}{i}"))])
    r = L(rect(solde, lignes), f"{p}r", solde, **{f"{p}{i}": 1 if m > 0 else -1 for i, (_, m) in enumerate(lignes)})
    lg.append(["Solde rectifié", *place(not nous, r)])
    return P("État de rapprochement", titre, "Place chaque montant au débit ou au crédit. Laisse l'autre case vide.", ["Libellé", "Débit", "Crédit"], lg,
             (A_RECI + " " if nous else "Sur le relevé : encaissement au crédit, décaissement au débit. ") + "Le solde rectifié s'écrit dans l'autre colonne que le solde de départ.",
             [somme(solde, [m for _, m in lignes])], S_EX)


def releve(titre, lignes, solde, crediteur):
    return tab(titre, ["Date", "Libellé", "Débit", "Crédit"], [[d, n, M(m) if c == "D" else "", M(m) if c == "C" else ""] for d, n, c, m in lignes] + [["", "Solde", "" if crediteur else M(solde), M(solde) if crediteur else ""]])


def solde(lignes, sens):
    return round(sum(m if c == sens else -m for _, _, c, m in lignes), 2)


def ex1():
    o = [("Un client nous verse 850,00 € par virement", 1), ("Nous payons un fournisseur par chèque", 0), ("La banque prélève ses frais", 0), ("Nous déposons des chèques de clients", 1), ("L'assurance est prélevée", 0)]
    return EX(1, "Débit ou crédit ?", "opale", "Le relevé de banque vient d'arriver. Avant de le comparer au compte 512, tu dois savoir lire les deux documents.", [],
        [choix("Réciprocité", "La réciprocité", "Où se trouve chaque opération dans chaque document ?", ["Opération", "Compte 512", "Relevé"], [(t, "Débit" if e else "Crédit", "Crédit" if e else "Débit") for t, e in o], [DCR, DCR], A_RECI,
               ["Encaissements (virement reçu, dépôt de chèques) : débit du compte 512, crédit du relevé.", "Décaissements (chèque émis, frais, assurance) : crédit du compte 512, débit du relevé."], S_RECI, True),
         vf("Vocabulaire", [("Le relevé montre les opérations vues par la banque.", 1), ("Pointer, c'est cocher les opérations présentes dans les deux documents.", 1), ("Les deux soldes rectifiés peuvent être différents.", 0), ("Un solde est débiteur quand le débit est plus grand que le crédit.", 1)],
            "Relis le vocabulaire : relevé, pointage, solde rectifié.", ["Si les soldes rectifiés sont différents, il y a une erreur à chercher."], S_VOCA)])


def ex2():
    o = [("Chèque n° 810 que nous avons envoyé", "Compte 512 seulement", BQ, "Je retranche"), ("Virement reçu d'un club de sport", "Relevé seulement", NOUS, "J'ajoute"), ("Frais de tenue de compte", "Relevé seulement", NOUS, "Je retranche"),
         ("Remise de chèques R-12", "Compte 512 seulement", BQ, "J'ajoute"), ("Prélèvement de l'assurance", "Relevé seulement", NOUS, "Je retranche")]
    return EX(1, "Placer les opérations", "sport", "Le pointage est fait : cinq opérations ne sont que dans un seul document. Tu décides où les placer.", [],
        [P("Opération non pointée", "Le bon côté", "De quel côté de l'état places-tu chaque opération, et avec quel effet ?", ["Opération", "Où figure-t-elle ?", "Côté de l'état", "Effet sur le solde"],
           [[a, b, C(c, [NOUS, BQ], True), C(d, ["J'ajoute", "Je retranche"], True)] for a, b, c, d in o], A_PLACE,
           ["Le chèque et la remise sont déjà dans le compte 512 : ils manquent sur le relevé.", "Le virement, les frais et l'assurance manquent dans le compte 512.", "Argent qui entre : j'ajoute. Argent qui sort : je retranche."], S_METH, True),
         vf("Pièges", [("On place une opération du côté où elle figure déjà.", 0), ("Un même montant suffit pour pointer deux opérations.", 0), ("On vérifie aussi la nature et le numéro de l'opération.", 1)], "Relis les pièges du cours.",
            ["Deux opérations différentes peuvent avoir le même montant : on compare aussi le numéro du chèque ou de la remise."], S_PIEGES)])


def ex3():
    n, b = [("Virement reçu, Boutique Les Senteurs", 620), ("Frais de tenue de compte", -24.5)], [("Remise de chèques R-04", 780), ("Chèque n° 332", -464.5)]
    s, r = 4850, 5130
    assert rect(s, n) == rect(r, b)
    def pt(titre, dep, l, p):
        return P("Solde rectifié", titre, "Écris le signe, puis calcule le solde rectifié.", ["Ligne", "Signe", "Montant"], [["Solde au 30 avril", "", M(dep)]] + [[t, C("+" if m > 0 else "−", ["+", "−"], True), M(abs(m))] for t, m in l] + [["Solde rectifié", "=", L(rect(dep, l), p)]],
                 "Encaissement : +. Décaissement : −.", [somme(dep, [m for _, m in l])], S_EX)
    return EX(1, "Calculer les soldes rectifiés", "azur", "Au 30 avril, le compte 512 et le relevé n'ont pas le même solde. Les opérations non pointées sont déjà placées du bon côté.", [],
        [pt("Côté compte 512", s, n, "a"), pt("Côté relevé", r, b, "b"),
         P("Contrôle", "Le contrôle", "Le rapprochement est-il juste ?", ["Question", "Réponse"], [["Écart entre les deux soldes de départ (€)", L(r - s)], ["Écart entre les deux soldes rectifiés (€)", N(0)], ["Le rapprochement est-il juste ?", C("Oui", OUI_NON, True)]],
           "Les deux soldes rectifiés doivent être égaux.", [f"Départ : {M(r)} − {M(s)} = {E(r-s)}.", f"Soldes rectifiés : {E(rect(s, n))} des deux côtés."], S_METH, True)])


def ex4():
    a = [("01/06", "Solde de départ", "D", 5000), ("03/06", "Virement Club Cyclo Pro", "D", 1240), ("07/06", "Chèque n° 1180, Pneus Vallée", "C", 386), ("15/06", "Virement à Selles Artisan", "C", 912), ("22/06", "Chèque n° 1181, Casque & Co", "C", 455), ("29/06", "Remise de chèques R-06", "D", 678)]
    b = [("01/06", "Solde de départ", "C", 5000), ("04/06", "Virement reçu Club Cyclo Pro", "C", 1240), ("10/06", "Chèque n° 1180", "D", 386), ("15/06", "Virement émis Selles Artisan", "D", 912), ("25/06", "Virement reçu Vélo Évasion", "C", 540), ("30/06", "Frais de tenue de compte", "D", 18.6)]
    sa, sb = solde(a, "D"), solde(b, "C")
    assert round(sa + 540 - 18.6, 2) == round(sb + 678 - 455, 2)
    E3 = ["Pointée", "Manque sur le relevé", "Manque dans le compte 512"]
    return EX(2, "Pointer les opérations", "barnier", "Tu compares le compte 512 et le relevé du mois de juin, ligne par ligne.", [releve("Compte 512 Banque (chez nous)", a, sa, False), releve("Relevé de la banque", b, sb, True)],
        [choix("Pointage", "Le pointage", "Chaque opération est-elle dans les deux documents ?", ["Opération", "Résultat du pointage"], [("Virement Club Cyclo Pro, 1 240,00", E3[0]), ("Chèque n° 1180, 386,00", E3[0]), ("Virement à Selles Artisan, 912,00", E3[0]), ("Chèque n° 1181, 455,00", E3[1]), ("Remise R-06, 678,00", E3[1]), ("Virement reçu Vélo Évasion, 540,00", E3[2]), ("Frais de tenue de compte, 18,60", E3[2])], E3,
               "Cherche la même opération dans l'autre document : même nature, même numéro, même montant, colonne inverse.", ["Trois opérations sont dans les deux documents.", "Le chèque n° 1181 et la remise R-06 ne sont pas encore arrivés à la banque.", "Le virement de Vélo Évasion et les frais ne sont pas enregistrés chez nous."], S_METH, True),
         P("Solde rectifié", "La vérification", "Calcule les deux soldes rectifiés.", ["Côté", "Solde rectifié (€)"], [["Compte 512", L(sa + 521.4)], ["Relevé", L(sb + 223)]], A_PLACE, [somme(sa, [540, -18.6]), somme(sb, [678, -455])], S_EX)])


def ex5():
    n = [("Virement reçu, Mobilier Conseil", 1560), ("Prélèvement assurance", -148), ("Frais de tenue de compte", -22.2)]
    b = [("Remise de chèques R-15", 2090), ("Chèque n° 3307", -340)]
    s = 8214.3
    r = round(rect(s, n) - 1750, 2)
    return EX(2, "Présenter l'état de rapprochement", "morvan", "Le pointage de mars est terminé. Tu présentes l'état au 31 mars, comme dans le cours : un tableau pour chaque côté.",
        [chp("Les soldes au 31 mars", ["Compte 512, solde débiteur", E(s)], ["Relevé, solde créditeur", E(r)]), lst("Les opérations non pointées", "Sur le relevé seulement : virement reçu de Mobilier Conseil, 1 560,00 €.", "Sur le relevé seulement : prélèvement de l'assurance, 148,00 €.", "Sur le relevé seulement : frais de tenue de compte, 22,20 €.", "Dans le compte 512 seulement : remise de chèques R-15, 2 090,00 €.", "Dans le compte 512 seulement : chèque n° 3307, 340,00 €.")],
        [etat("Le compte 512 rectifié", NOUS, s, n, "a"), etat("Le relevé rectifié", BQ, r, b, "b")])


def ex6():
    o = [("Virement reçu du client Solveo, vu sur le relevé", 1), ("Chèque n° 702, pas encore encaissé", 0), ("Frais de tenue de compte, vus sur le relevé", 1), ("Remise de chèques R-09, pas encore créditée", 0), ("Assurance prélevée, vue sur le relevé", 1)]
    return EX(2, "Enregistrer les régularisations", "maelle", "Le rapprochement de novembre est juste. Il reste à mettre le compte 512 à jour.", [],
        [choix("Régularisation", "Que faut-il enregistrer ?", "Faut-il passer une écriture chez nous ?", ["Opération non pointée", "À enregistrer ?"], [(t, "Oui" if x else "Non") for t, x in o], OUI_NON, A_ENR,
               ["Le chèque n° 702 et la remise R-09 sont déjà dans le compte 512 : on les surveille sur le relevé suivant."], S_PIEGES, True),
         DC("Régularisation", "Les écritures", "Complète les trois écritures. Virement : 1 872,00 €. Frais : 31,80 €. Assurance : 214,50 €.", [("Virement du client Solveo", C512, C411, 1872), ("Frais de tenue de compte", C627, C512, 31.8), ("Assurance", C616, C512, 214.5)], CPT,
            "L'argent entre : 512 au débit. L'argent sort : 512 au crédit.", ["Virement reçu : 512 au débit, 411 au crédit.", "Frais : 627 au débit, 512 au crédit.", "Assurance : 616 au débit, 512 au crédit."], S_EX),
         P("Régularisation", "L'effet sur le compte 512", "Avant ces écritures, le compte 512 avait un solde débiteur de 6 430,00 €.", ["Question", "Montant (€)"], [["Nouveau solde du compte 512", L(6430 + 1872 - 31.8 - 214.5)]], "Ajoute l'encaissement, retranche les décaissements.", [somme(6430, [1872, -31.8, -214.5])], S_METH)])


def ex7():
    o = [("Chèque n° 2210, pas encore débité par la banque", 412), ("Virement d'un client, pas encore enregistré chez nous", 950), ("Remise de chèques, pas encore créditée par la banque", -740), ("Frais bancaires, pas encore enregistrés chez nous", -36.6)]
    s = 6320
    r = round(s + sum(m for _, m in o), 2)
    H = ["Plus élevé", "Moins élevé"]
    return EX(2, "Expliquer l'écart", "lacombe", "« La banque annonce plus d'argent que notre compte 512 : est-ce une erreur ? » demande la gérante. À toi de lui expliquer.",
        [chp("Les soldes au 31 août", ["Compte 512, solde débiteur", E(s)], ["Relevé, solde créditeur", E(r)]), lst("Les opérations non pointées", *[f"{t} : {E(abs(m))}." for t, m in o])],
        [choix("Expliquer un écart", "L'effet de chaque opération", "À cause de cette opération, le relevé est-il plus élevé ou moins élevé que le compte 512 ?", ["Opération", "Le relevé est…"], [(t, H[0] if m > 0 else H[1]) for t, m in o], H,
               "Demande-toi quel document n'a pas encore l'opération, puis si l'argent entre ou sort.", ["Le chèque n'est pas encore retiré à la banque : le relevé est plus élevé.", "Le virement est déjà à la banque, pas chez nous : le relevé est plus élevé.", "La remise manque à la banque, les frais sont déjà retirés : le relevé est moins élevé."], S_VOCA, True),
         P("Expliquer un écart", "Le calcul de l'écart", "Retrouve l'écart à partir des opérations.", ["Calcul", "Montant (€)"], [["Total qui rend le relevé plus élevé", L(1362, "p")], ["Total qui rend le relevé moins élevé", L(776.6, "m")], ["Écart expliqué", L(585.4, p=1, m=-1)], ["Écart entre les deux soldes de départ", L(r - s)]], "Écart = relevé − compte 512.",
           ["412,00 + 950,00 = 1 362,00 €.", "740,00 + 36,60 = 776,60 €.", "1 362,00 − 776,60 = 585,40 €.", f"{M(r)} − {M(s)} = {E(r-s)}."], S_METH),
         P("Rendre compte", "La réponse à la gérante", "Complète ta réponse.", ["Phrase", "À compléter"], [["Ce n'est pas une erreur : l'écart est…", C("expliqué", ["expliqué", "annulé", "remboursé"])], ["Il vient des opérations non…", C("pointées", ["pointées", "payées", "signées"])], ["Après rapprochement, les deux soldes rectifiés sont…", C("égaux", ["égaux", "différents", "nuls"])]],
           "Reprends les mots du cours.", [f"Soldes rectifiés : {E(s + 950 - 36.6)} des deux côtés."], S_VOCA, True)])


def ex8():
    a = [("01/09", "Solde de départ", "D", 12400), ("02/09", "Virement Festival des Quais", "D", 6120), ("06/09", "Chèque n° 5510, Papeteries Delval", "C", 2008.8), ("14/09", "Virement à Encres Mercier", "C", 1356), ("20/09", "Remise de chèques R-21", "D", 894), ("27/09", "Chèque n° 5511, Reliure Express", "C", 618), ("30/09", "Remise de chèques R-22", "D", 1275)]
    b = [("01/09", "Solde de départ", "C", 12400), ("03/09", "Virement reçu Festival des Quais", "C", 6120), ("09/09", "Chèque n° 5510", "D", 2008.8), ("14/09", "Virement émis Encres Mercier", "D", 1356), ("21/09", "Remise de chèques R-21", "C", 894), ("24/09", "Virement reçu Musée des Arts", "C", 1740), ("28/09", "Prélèvement assurance", "D", 236.4), ("30/09", "Frais de tenue de compte", "D", 27.9)]
    sa, sb = solde(a, "D"), solde(b, "C")
    n, q = [("Virement reçu Musée des Arts", 1740), ("Prélèvement assurance", -236.4), ("Frais de tenue de compte", -27.9)], [("Remise de chèques R-22", 1275), ("Chèque n° 5511", -618)]
    assert rect(sa, n) == rect(sb, q)
    return EX(3, "Un rapprochement complet", "graphea", "Le responsable te confie tout le rapprochement de septembre : pointage, état, écritures.", [releve("Compte 512 Banque (chez nous)", a, sa, False), releve("Relevé de la banque", b, sb, True)],
        [choix("Pointage", "Les opérations non pointées", "Pour chaque opération, choisis son côté dans l'état, ou « Pointée ».", ["Opération", "Place"], [("Chèque n° 5510", "Pointée"), ("Remise R-21", "Pointée"), ("Musée des Arts", NOUS), ("Chèque n° 5511", BQ), ("Assurance", NOUS), ("Remise R-22", BQ), ("Frais bancaires", NOUS)], ["Pointée", NOUS, BQ], A_PLACE,
               ["Le relevé montre trois opérations inconnues du compte 512 : virement, assurance, frais.", "Le chèque n° 5511 et la remise R-22 ne sont pas encore sur le relevé."], S_METH, True),
         etat("Le compte 512 rectifié", NOUS, sa, n, "a"), etat("Le relevé rectifié", BQ, sb, q, "b"),
         DC("Régularisation", "Les écritures", "Enregistre ce qui manque dans le compte 512.", [("Virement Musée des Arts", C512, C411, 1740), ("Assurance", C616, C512, 236.4), ("Frais de tenue de compte", C627, C512, 27.9)], CPT, A_ENR,
            ["Le chèque n° 5511 et la remise R-22 sont déjà enregistrés : aucune écriture."], S_EX)])


def ex9():
    s, b, v, f, rm = 7240, 7016.5, 720, 19.5, 1104
    fx, ok = s + v - f, b + rm
    assert round(ok - fx, 2) == 180
    return EX(3, "Les soldes ne sont pas égaux", "montel", "Tu termines le rapprochement de mai, mais les deux soldes rectifiés sont différents. On n'arrange pas les chiffres : on cherche l'erreur.",
        [chp("Au 31 mai", ["Compte 512, solde débiteur", E(s)], ["Relevé, solde créditeur", E(b)]), lst("Les opérations non pointées", "Sur le relevé seulement : virement reçu de Taxis du Lac, 720,00 €.", "Sur le relevé seulement : frais bancaires, 19,50 €.", "Dans le compte 512 seulement : remise de chèques R-31, 1 104,00 €."),
         tab("Les opérations que tu as pointées", ["Opération", "Compte 512", "Relevé"], [["Virement à Freins Services", "864,00", "864,00"], ["Chèque n° 941, Pneus Express", "1 530,00", "1 350,00"], ["Remise de chèques R-30", "2 415,00", "2 415,00"], ["Virement à Huiles Moteur", "578,40", "578,40"]]), txt("La facture de Pneus Express", "Net à payer : 1 350,00 €, réglée par le chèque n° 941.")],
        [P("Solde rectifié", "Les soldes rectifiés", "Calcule-les avec les chiffres de départ.", ["Calcul", "Montant (€)"], [["Côté compte 512", L(fx, "x")], ["Côté relevé", L(ok, "y")], ["Écart entre les deux", L(180, y=1, x=-1)]], A_PLACE, [somme(s, [v, -f]), somme(b, [rm]), f"{M(ok)} − {M(fx)} = 180,00 €."], S_METH),
         P("Chercher l'erreur", "L'erreur", "Trouve l'origine de l'écart.", ["Question", "Réponse"], [["Opération mal enregistrée", C("Chèque n° 941", ["Virement à Freins Services", "Chèque n° 941", "Remise R-30", "Virement à Huiles Moteur"], True)], ["Type d'erreur", C("Chiffres inversés", ["Chiffres inversés", "Opération oubliée", "Opération en double"])], ["Montant exact du chèque (€)", N(1350)], ["Document à corriger", C("Le compte 512", ["Le compte 512", "Le relevé", "La facture"])]],
           "Compare les montants pointés, puis regarde la facture.", ["Le chèque est de 1 350,00 € sur la facture et sur le relevé, mais de 1 530,00 € chez nous.", "1 530,00 − 1 350,00 = 180,00 € : c'est exactement l'écart."], S_PIEGES, True),
         P("Corriger", "Le rapprochement corrigé", "Corrige le compte 512, puis recommence le calcul.", ["Calcul", "Montant (€)"], [["Solde du compte 512 corrigé", L(s + 180, "z")], ["Solde rectifié, côté compte 512", L(ok, cste=v - f, z=1)], ["Solde rectifié, côté relevé", L(ok)]], "On avait retiré trop d'argent : il faut remettre la différence.", [somme(s, [180]), somme(s + 180, [v, -f]), "Les deux soldes rectifiés sont égaux."], S_METH)])


def ex10():
    s, b = 3980, 4525.6
    n, q = [("Virement reçu, Théâtre du Port", 860), ("Frais de tenue de compte", -16.4)], [("Remise de chèques R-18", 610), ("Chèque n° 128", -312)]
    assert rect(s, n) == rect(b, q)
    J = ["Juste", "Mauvais côté", "Mauvais signe"]
    return EX(3, "Contrôler l'état d'un collègue", "arlequin", "Kévin a préparé l'état de rapprochement d'octobre. Ses deux soldes rectifiés sont différents. Tu contrôles son travail.",
        [chp("Les soldes au 31 octobre (exacts)", ["Compte 512, solde débiteur", E(s)], ["Relevé, solde créditeur", E(b)]), lst("Les opérations non pointées (exactes)", "Sur le relevé seulement : virement reçu du Théâtre du Port, 860,00 €.", "Sur le relevé seulement : frais de tenue de compte, 16,40 €.", "Dans le compte 512 seulement : remise de chèques R-18, 610,00 €.", "Dans le compte 512 seulement : chèque n° 128, 312,00 €."),
         tab("L'état de Kévin", ["Côté compte 512", "Côté relevé"], [["Solde : 3 980,00", "Solde : 4 525,60"], ["Frais : − 16,40", "Virement reçu : + 860,00"], ["", "Remise R-18 : + 610,00"], ["", "Chèque n° 128 : + 312,00"], ["Solde rectifié : 3 963,60", "Solde rectifié : 6 307,60"]])],
        [choix("Contrôler un état", "Le contrôle", "Que penses-tu de chaque ligne de Kévin ?", ["Ligne", "Ton avis"], [("Frais bancaires", J[0]), ("Virement du Théâtre du Port", J[1]), ("Remise R-18", J[0]), ("Chèque n° 128", J[2])], J, A_PLACE,
               ["Le virement figure déjà sur le relevé : il manque dans le compte 512.", "Un chèque émis est un décaissement : on le retranche."], S_PIEGES, True),
         etat("Le compte 512 rectifié", NOUS, s, n, "a"), etat("Le relevé rectifié", BQ, b, q, "b"),
         choix("Conseiller", "Les idées de Kévin", "Kévin propose quatre actions. Que réponds-tu ?", ["Proposition", "Ta réponse"], [("Enregistrer le virement du Théâtre du Port", "D'accord"), ("Enregistrer une nouvelle fois le chèque n° 128", "Pas d'accord"), ("Enregistrer les frais : 627 au débit, 512 au crédit", "D'accord"), ("Ajouter une ligne « divers » pour que les soldes soient égaux", "Pas d'accord")], ["D'accord", "Pas d'accord"], A_ENR,
               ["Le chèque n° 128 est déjà enregistré chez nous.", "On n'arrange jamais les chiffres : on cherche l'erreur."], S_PIEGES, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
