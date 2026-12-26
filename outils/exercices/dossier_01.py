"""Dossier 1 · Suivre les approvisionnements et les stocks : 10 exercices à compléter.
Méthodes : cours D1. Formes d'exercices inspirées des ateliers du CERPEG (fiche de stock à partir des bons,
contrôle de plusieurs articles, inventaire). Entreprises et chiffres inventés."""
from commun import N, C, P, OUI_NON, fiche_de_stock

COMPETENCE = "2.1.1"
S_CALC = "D1 · Fiche élève, partie 3 « Les calculs à savoir faire »"
S_FICHE = "D1 · Fiche élève, partie 4 « Tenir une fiche de stock »"
S_VOCA = "D1 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_PIEGES = "D1 · Fiche élève, parties 4 et 5 (la méthode et les pièges à éviter)"
S_COURRIEL = "D1 · Dossier élève, partie 2 (courriel de commande)"
S_IMPREVU = "D1 · Dossier élève, cartes imprévu · Fiche professeur, phase 6"

A_ALERTE = "Stock minimum = consommation par jour × délai de livraison. Stock d'alerte = stock minimum + stock de sécurité."
A_QTE = "Quantité à commander = stock maximum − stock au moment de la commande."
A_FICHE = ("Pars du stock initial. Ajoute les entrées, retire les sorties. Après chaque mouvement, compare le stock au stock d'alerte : "
           "on commande dès qu'il l'atteint ou passe dessous.")
A_LIV = "Date de livraison = date de la commande + délai de livraison."
ETATS = ["Non", "Oui : stock d'alerte atteint", "Commande en cours", "Livraison reçue"]
NON, OUI, COURS, RECU = ETATS


def alerte(c, d, s):
    return c * d + s


def ex1():
    arts = [("SE-40", "selle confort", 20, 5, 40, 500, 140), ("PN-28", "pneu 28 pouces", 15, 6, 30, 400, 112),
            ("CH-11", "chaîne 11 vitesses", 8, 10, 25, 300, 105)]
    l1, l2, e1, e2 = [], [], [], []
    for ref, nom, c, d, s, M, st in arts:
        a = alerte(c, d, s)
        assert st <= a
        l1.append([ref, N(c * d), N(a)])
        l2.append([ref, str(st), N(M - st)])
        e1.append(f"{ref} : stock minimum = {c} × {d} = {c*d} ; stock d'alerte = {c*d} + {s} = {a}.")
        e2.append(f"{ref} : {M} − {st} = {M-st}.")
    e2.append("PN-28 : son stock (112) est déjà passé sous le stock d'alerte (120). On part toujours du stock réel au moment de la commande.")
    return dict(niveau=1, titre="Calculer les niveaux de stock", entreprise="Vélos Rivière", secteur="fabricant de vélos",
        contexte="Tu es assistant(e) au service approvisionnement de Vélos Rivière, fabricant de vélos. Mme Garnier, responsable logistique, te confie trois articles : tu calcules leurs niveaux de stock, puis les quantités à commander.",
        documents=[dict(titre="Extrait du fichier des articles", colonnes=["Réf.", "Article", "Conso. par jour", "Délai (jours)", "Stock de sécurité", "Stock maximum"],
                        lignes=[[r, n, str(c), str(d), str(s), str(M)] for r, n, c, d, s, M, _ in arts])],
        parties=[P("Stock d'alerte", "Le stock minimum et le stock d'alerte", "Calcule les deux niveaux pour chaque article.",
                   ["Réf.", "Stock minimum", "Stock d'alerte"], l1, A_ALERTE, e1, S_CALC),
                 P("Quantité à commander", "La quantité à commander", "On commande aujourd'hui les trois articles. Calcule la quantité pour chacun.",
                   ["Réf.", "Stock aujourd'hui", "Quantité à commander"], l2, A_QTE, e2, S_CALC)])


def ex2():
    c, d, s, M = 12, 5, 24, 300
    a = alerte(c, d, s)
    mv = [("4 mars", None, 40, NON), ("8 mars", None, 36, OUI), ("10 mars", None, 30, COURS), ("13 mars", 216, None, RECU), ("15 mars", None, 50, NON)]
    cases, st = fiche_de_stock(160, [(e, x) for _, e, x, _ in mv])
    assert (a, st) == (84, [120, 84, 54, 270, 220]) and M - 84 == 216
    lignes = [["1er mars", "", "", "160", "Non"]] + [[dt, str(e or ""), str(x or ""), cs, C(q, ETATS, True)] for (dt, e, x, q), cs in zip(mv, cases)]
    return dict(niveau=1, titre="Tenir une fiche de stock", entreprise="Jardins d'Opale", secteur="jardinerie",
        contexte="Tu es assistant(e) chez Jardins d'Opale, une jardinerie. Mme Lefèvre te demande de tenir la fiche de stock des sacs de terreau et de dire quand commander.",
        documents=[dict(titre="Fiche article TR-40 « sac de terreau 40 L »", champs=[["Fournisseur", "Substrats de l'Ouest"], ["Consommation moyenne", "12 par jour"],
                        ["Délai de livraison", "5 jours"], ["Stock de sécurité", "24"], ["Stock maximum", "300"]])],
        parties=[P("Stock d'alerte", "Le stock d'alerte", "Calcule d'abord le niveau qui déclenche la commande.", ["Calcul", "Résultat"],
                   [["Stock minimum", N(c * d)], ["Stock d'alerte", N(a)]], A_ALERTE,
                   ["Stock minimum = 12 × 5 = 60.", "Stock d'alerte = 60 + 24 = 84. Ne pas oublier le stock de sécurité."], S_CALC),
                 P("Fiche de stock", "La fiche de stock", "Calcule le stock après chaque mouvement et indique où en est la commande.",
                   ["Date", "Entrée", "Sortie", "Stock", "Commander ?"], lignes, A_FICHE,
                   ["4 mars : 160 − 40 = 120, au-dessus de 84.", "8 mars : 120 − 36 = 84. Le stock atteint le stock d'alerte : on commande tout de suite, sans attendre d'être dessous.",
                    "10 mars : 84 − 30 = 54. La commande est déjà passée.", "13 mars : 54 + 216 = 270. La livraison est arrivée.", "15 mars : 270 − 50 = 220, au-dessus de 84."], S_FICHE),
                 P("Quantité à commander", "La commande", "Complète la commande passée le 8 mars.", ["Question", "Réponse"],
                   [["Quantité commandée", N(M - 84)], ["Livraison prévue le … mars", N(13)]], A_QTE + " " + A_LIV,
                   ["Quantité = 300 − 84 = 216 sacs.", "Livraison : 8 mars + 5 jours = 13 mars."], S_CALC)])


def ex3():
    T = ["Stock minimum", "Stock de sécurité", "Stock d'alerte", "Stock maximum", "Rupture de stock", "Surstockage", "Inventaire", "Écart d'inventaire"]
    sit = [("Il reste 0 cahier, et trois clients en demandent.", "Rupture de stock"),
           ("On garde toujours 70 cahiers en réserve, au cas où le fournisseur livrerait en retard.", "Stock de sécurité"),
           ("Dès qu'il reste 210 cahiers, on passe la commande.", "Stock d'alerte"),
           ("Deux personnes comptent un par un tous les articles de la réserve.", "Inventaire"),
           ("Pendant les 4 jours de livraison, on vend 140 cahiers.", "Stock minimum"),
           ("La fiche indique 318 cahiers, mais on en trouve 310.", "Écart d'inventaire"),
           ("On a commandé 2 400 classeurs d'un coup : la réserve déborde.", "Surstockage"),
           ("On ne dépasse jamais 600 cahiers : il n'y a pas la place pour plus.", "Stock maximum")]
    RS = ["Rupture", "Surstockage"]
    F = ["Consommation par jour × délai de livraison", "Stock minimum + stock de sécurité", "Stock maximum − stock au moment de la commande", "Stock maximum − stock de sécurité"]
    return dict(niveau=1, titre="Le bon mot pour chaque situation", entreprise="Papeterie Lumen", secteur="magasin de fournitures scolaires",
        contexte="Tu arrives comme assistant(e) à la Papeterie Lumen. M. Benali veut vérifier que tu parles le même langage que l'équipe avant de te confier les stocks.",
        documents=[],
        parties=[P("Vocabulaire du stock", "Le vocabulaire", "Choisis le terme qui correspond à chaque situation. Chaque terme sert une seule fois.", ["Situation", "Terme"],
                   [[t, C(r, T)] for t, r in sit], "Stock minimum : consommé pendant le délai de livraison. Stock de sécurité : réserve en plus. Stock d'alerte : niveau qui déclenche la commande. Stock maximum : niveau à ne pas dépasser.",
                   ["Ne confonds pas le stock minimum (35 par jour × 4 jours = 140) et le stock de sécurité (70, la réserve en plus).",
                    "Le stock d'alerte additionne les deux : 140 + 70 = 210.", "L'inventaire est le comptage ; l'écart d'inventaire est la différence trouvée : 318 − 310 = 8."], S_VOCA, True),
                 P("Rupture et surstockage", "Les risques", "Chaque conséquence vient-elle d'une rupture ou d'un surstockage ?", ["Conséquence", "Cause"],
                   [["Des ventes sont perdues.", C("Rupture", RS, True)], ["De l'argent est bloqué.", C("Surstockage", RS, True)],
                    ["Les articles risquent de s'abîmer.", C("Surstockage", RS, True)], ["La production est arrêtée.", C("Rupture", RS, True)],
                    ["Les coûts de stockage augmentent.", C("Surstockage", RS, True)]],
                   "Rupture : il n'y a plus assez de stock. Surstockage : il y en a trop.",
                   ["Rupture : ventes perdues, production arrêtée.", "Surstockage : coûts de stockage, argent bloqué, risque d'abîmer les articles."], S_VOCA),
                 P("Formules du stock", "Les formules", "Choisis la bonne formule. Une formule de la liste ne sert pas.", ["On cherche…", "Formule"],
                   [["Le stock minimum", C(F[0], F)], ["Le stock d'alerte", C(F[1], F)], ["La quantité à commander", C(F[2], F)]],
                   A_ALERTE + " " + A_QTE, ["Ces trois formules sont à connaître par cœur : elles servent dans tous les exercices du dossier."], S_CALC, True)])


def ex4():
    c, d, s, M = 15, 6, 45, 375
    a = alerte(c, d, s)
    bons = [("BE-21", "BC-24", "14 avril", 240, None), ("BS-48", "BC-24", "8 avril", None, 60), ("BS-47", "RU-10", "7 avril", None, 35), ("BS-45", "BC-24", "3 avril", None, 80),
            ("BS-50", "BC-24", "16 avril", None, 90), ("BE-20", "RU-10", "10 avril", 120, None), ("BS-46", "BC-24", "6 avril", None, 25), ("BS-49", "BC-24", "10 avril", None, 45)]
    nums = sorted(b[0] for b in bons)
    bc = sorted((b for b in bons if b[1] == "BC-24"), key=lambda b: int(b[2].split()[0]))
    cases, st = fiche_de_stock(300, [(b[3], b[4]) for b in bc])
    assert a == 135 and st == [220, 195, 135, 90, 330, 240] and M - 135 == 240
    return dict(niveau=2, titre="Des bons à la fiche de stock", entreprise="Chocolaterie Maëlle", secteur="chocolaterie",
        contexte="Tu es assistant(e) à la Chocolaterie Maëlle. Les bons d'entrée et de sortie d'avril ont été posés en vrac sur ton bureau. Mme Haddad veut la fiche de stock de l'article BC-24 « boîte cadeau ».",
        documents=[dict(titre="Les bons d'avril (BE = bon d'entrée, BS = bon de sortie)", colonnes=["N°", "Article", "Date", "Entrée", "Sortie"],
                        lignes=[[n, r, dt, str(e or ""), str(x or "")] for n, r, dt, e, x in bons]),
                   dict(titre="Fiche article BC-24 « boîte cadeau »", champs=[["Fournisseur", "Cartonnages Rémy"], ["Consommation moyenne", "15 par jour"], ["Délai de livraison", "6 jours"],
                        ["Stock de sécurité", "45"], ["Stock maximum", "375"], ["Stock au 1er avril", "300"]])],
        parties=[P("Fiche de stock", "La fiche de stock BC-24", "Classe les bons de l'article BC-24 dans l'ordre des dates, puis complète la fiche. Laisse vide la case qui ne sert pas (entrée ou sortie). Le stock de départ est de 300.",
                   ["N° du bon", "Entrée", "Sortie", "Stock"], [[C(b[0], nums, True), N(b[3]), N(b[4]), cs] for b, cs in zip(bc, cases)],
                   "Garde seulement les bons de l'article BC-24, du plus ancien au plus récent. Entrée : on ajoute. Sortie : on retire.",
                   ["Les bons BS-47 et BE-20 concernent l'article RU-10 : ils ne vont pas sur cette fiche.",
                    "300 − 80 = 220 ; 220 − 25 = 195 ; 195 − 60 = 135 ; 135 − 45 = 90 ; 90 + 240 = 330 ; 330 − 90 = 240."], S_FICHE),
                 P("Jour de commande", "La commande", "Retrouve la commande passée en avril.", ["Question", "Réponse"],
                   [["Stock d'alerte", N(a)], ["Date de la commande : le … avril", N(8)], ["Quantité commandée", N(M - 135)], ["Livraison prévue le … avril", N(14)]],
                   A_ALERTE + " " + A_QTE + " " + A_LIV,
                   ["Stock d'alerte = 15 × 6 + 45 = 135.", "Le stock atteint 135 le 8 avril : on commande ce jour-là.", "Quantité = 375 − 135 = 240, c'est bien la quantité du bon BE-21.",
                    "Livraison : 8 avril + 6 jours = 14 avril."], S_FICHE)])


def ex5():
    arts = [("VI-60", "boîte de vis", 14, 9, 28, 420, 240), ("CH-08", "sachet de chevilles", 20, 5, 40, 500, 140), ("PE-25", "pot de peinture", 6, 10, 15, 200, 48),
            ("RU-05", "ruban adhésif", 25, 4, 50, 450, 155), ("AM-12", "ampoule", 18, 7, 36, 400, 90), ("CO-30", "tube de colle", 8, 6, 20, 250, 90)]
    l1, l2, e1, e2 = [], [], [], []
    for r, n, c, d, s, M, st in arts:
        a = alerte(c, d, s)
        oui = st <= a
        l1.append([r, str(st), N(a), C("Oui" if oui else "Non", OUI_NON, True), N(M - st if oui else 0)])
        e1.append(f"{r} : alerte = {c} × {d} + {s} = {a}. Stock {st} : " + (f"on commande {M} − {st} = {M-st}." if oui else "au-dessus, on ne commande pas."))
        if oui:
            assert st % c == 0
            j = st // c
            l2.append([r, f"{d} jours", N(j), C("Oui" if j < d else "Non", OUI_NON, True)])
            e2.append(f"{r} : {st} ÷ {c} = {j} jours de stock pour {d} jours de délai : " + ("la rupture arrive avant la livraison." if j < d else "le stock tient jusqu'à la livraison."))
    assert [x[3]["r"] for x in l1] == ["Non", "Oui", "Oui", "Non", "Oui", "Non"]
    return dict(niveau=2, titre="Quels articles faut-il commander ?", entreprise="Bricol'Ouest", secteur="magasin de bricolage",
        contexte="Tu es assistant(e) chez Bricol'Ouest, un magasin de bricolage. Chaque lundi, M. Fontaine te demande de contrôler six articles et de préparer les commandes.",
        documents=[dict(titre="Extrait du fichier des articles", colonnes=["Réf.", "Article", "Conso. par jour", "Délai (jours)", "Stock de sécurité", "Stock maximum"],
                        lignes=[[r, n, str(c), str(d), str(s), str(M)] for r, n, c, d, s, M, _ in arts])],
        parties=[P("Stock d'alerte", "Le contrôle des stocks", "Calcule chaque stock d'alerte, décide s'il faut commander, puis calcule la quantité. Écris 0 si on ne commande pas.",
                   ["Réf.", "Stock", "Stock d'alerte", "Commander ?", "Quantité"], l1, A_ALERTE + " On commande si le stock atteint l'alerte ou passe dessous. " + A_QTE, e1, S_CALC),
                 P("Risque de rupture", "Le risque de rupture", "Pour les articles à commander, calcule combien de jours le stock peut encore tenir. Y a-t-il un risque de rupture avant la livraison ?",
                   ["Réf.", "Délai", "Jours de stock", "Risque ?"], l2, "Jours de stock = stock ÷ consommation par jour. Si ce nombre est plus petit que le délai, on tombe en rupture avant la livraison.",
                   e2 + ["Voilà pourquoi on commande dès que le stock d'alerte est atteint."], S_PIEGES)])


def ex6():
    c, d, s, M = 50, 3, 100, 800
    a = alerte(c, d, s)
    cases, st = fiche_de_stock(420, [(None, 95), (None, 60), (None, 45)])
    assert a == 250 and st == [325, 265, 220]
    return dict(niveau=2, titre="De la fiche au courriel de commande", entreprise="Fournil d'Arsène", secteur="boulangerie artisanale",
        contexte="Tu es assistant(e) au Fournil d'Arsène, une boulangerie artisanale. M. Diallo te demande de suivre le stock de farine et de préparer le courriel de commande au fournisseur, Moulin de la Sèvre.",
        documents=[dict(titre="Fiche article FA-25 « sac de farine 25 kg »", champs=[["Fournisseur", "Moulin de la Sèvre"], ["Consommation moyenne", "50 par jour"], ["Délai de livraison", "3 jours"],
                        ["Stock de sécurité", "100"], ["Stock maximum", "800"]])],
        parties=[P("Fiche de stock", "La fiche de stock", "Complète le stock et dis s'il faut commander.", ["Jour", "Sortie", "Stock", "Commander ?"],
                   [["Jour 1", "", "420", "Non"]] + [[f"Jour {i+2}", str(x), cs, C("Oui" if v <= a else "Non", OUI_NON, True)] for i, (x, cs, v) in enumerate(zip((95, 60, 45), cases, st))],
                   A_ALERTE + " Compare ensuite chaque stock au stock d'alerte.",
                   ["Stock d'alerte = 50 × 3 + 100 = 250.", "Jour 2 : 325. Jour 3 : 265, encore au-dessus de 250.", "Jour 4 : 220. Le stock est passé sous 250 sans tomber pile dessus : on commande."], S_FICHE),
                 P("Quantité à commander", "La commande", "Prépare les chiffres de la commande.", ["Question", "Réponse"],
                   [["Stock d'alerte", N(a)], ["Jour de la commande : jour …", N(4)], ["Quantité à commander", N(M - 220)], ["Livraison prévue : jour …", N(7)]],
                   A_QTE + " " + A_LIV, ["Quantité = 800 − 220 = 580 sacs : on part du stock réel (220), pas du stock d'alerte.", "Livraison : jour 4 + 3 = jour 7."], S_CALC),
                 P("Courriel de commande", "Le courriel", "Choisis ou écris chaque élément du courriel.", ["Élément", "Ta réponse"],
                   [["À", C("Moulin de la Sèvre", ["Moulin de la Sèvre", "M. Diallo", "Les clients du fournil"])],
                    ["Objet", C("Commande – FA-25 sac de farine 25 kg – 580 unités", ["Commande – FA-25 sac de farine 25 kg – 580 unités", "Farine", "Demande urgente", "Bonjour, nous voulons de la farine"])],
                    ["Début du message", C("Madame, Monsieur,", ["Madame, Monsieur,", "Salut,", "Cher Moulin,"])],
                    ["Quantité de sacs", N(580)], ["Référence de l'article", C("FA-25", ["FA-25", "FA-52", "SF-25"])], ["À livrer au plus tard : jour …", N(7)],
                    ["Demande au fournisseur", C("Pouvez-vous nous confirmer la bonne réception de cette commande ?", ["Pouvez-vous nous confirmer la bonne réception de cette commande ?", "Pouvez-vous nous dire combien commander ?", "Pouvez-vous nous envoyer votre stock de sécurité ?"])],
                    ["Fin du message", C("Cordialement, Prénom Nom, assistant(e) approvisionnement, Fournil d'Arsène", ["Cordialement, Prénom Nom, assistant(e) approvisionnement, Fournil d'Arsène", "À plus tard", "Prénom"])]],
                   "Un courriel de commande contient : un objet clair (commande + référence), la référence et la désignation, la quantité, la date de livraison souhaitée, une formule de politesse et une signature.",
                   ["L'objet clair permet au fournisseur de comprendre sans ouvrir le message : commande, référence, désignation, quantité.", "La signature donne ton nom, ta fonction et l'entreprise."], S_COURRIEL, True)])


def ex7():
    arts = [("RA-80", "ramette A4", 377, 370, 144), ("EN-C4", "enveloppe C4", 212, 212, 180), ("TO-BK", "toner noir", 26, 23, 24), ("CL-50", "classeur", 95, 89, 90), ("ET-A6", "étiquette A6", 340, 331, 150)]
    lignes = [[r, str(f), str(k), N(f - k), N(k), C("Oui" if k <= a else "Non", OUI_NON, True)] for r, n, f, k, a in arts]
    assert [x[5]["r"] for x in lignes] == ["Non", "Non", "Oui", "Oui", "Non"]
    n5 = ["1", "2", "3", "4", "5"]
    CA = ["Casse", "Vol", "Erreur de saisie"]
    return dict(niveau=2, titre="Après l'inventaire", entreprise="Imprimerie Graphéa", secteur="imprimerie",
        contexte="Tu es assistant(e) à l'Imprimerie Graphéa. L'inventaire vient de se terminer. Mme Nguyen te demande de comparer les fiches de stock et le comptage, puis de corriger.",
        documents=[dict(titre="Résultats de l'inventaire", colonnes=["Réf.", "Article", "Stock de la fiche", "Stock compté", "Stock d'alerte"], lignes=[[r, n, str(f), str(k), str(a)] for r, n, f, k, a in arts])],
        parties=[P("Écart d'inventaire", "Les écarts", "Calcule l'écart, écris le stock à mettre sur la fiche corrigée, puis dis s'il faut commander.", ["Réf.", "Fiche", "Compté", "Écart (manquants)", "Stock corrigé", "Commander ?"], lignes,
                   "Écart = stock de la fiche − stock compté. Le stock corrigé est le stock compté : c'est lui qu'on compare au stock d'alerte.",
                   [f"{r} : {f} − {k} = {f-k}" + (f" ; stock corrigé {k}, " + (f"sous l'alerte ({a}) : on commande." if k <= a else f"au-dessus de l'alerte ({a}).")) for r, n, f, k, a in arts]
                   + ["TO-BK et CL-50 : avec les fiches fausses, on n'aurait rien commandé. Voilà à quoi sert l'inventaire."], S_FICHE),
                 P("Méthode de l'inventaire", "La méthode", "Remets les étapes dans l'ordre, de 1 à 5.", ["Étape", "Ordre"],
                   [["J'informe mon responsable.", C("4", n5, True)], ["Je compte les articles présents.", C("1", n5, True)], ["Je corrige la fiche de stock.", C("5", n5, True)],
                    ["Je cherche la cause de l'écart.", C("3", n5, True)], ["Je compare le stock compté au stock de la fiche.", C("2", n5, True)]],
                   "Compter, comparer, chercher la cause, informer, corriger.", ["On ne corrige jamais la fiche en silence : on cherche d'abord la cause et on informe son responsable."], S_FICHE),
                 P("Causes d'un écart", "Les causes", "Quelle est la cause de chaque écart ?", ["Ce qu'on découvre", "Cause"],
                   [["Une sortie de 7 ramettes n'a pas été notée sur la fiche.", C("Erreur de saisie", CA)], ["La porte de la réserve a été forcée et 3 toners ont disparu.", C("Vol", CA)],
                    ["9 étiquettes déchirées ont été jetées.", C("Casse", CA)]],
                   "Le cours donne trois causes possibles : casse, vol, erreur de saisie.", ["Connaître la cause permet d'éviter que l'écart se reproduise."], S_FICHE, True)])


def ex8():
    c, d, s, M = 16, 7, 32, 400
    a = alerte(c, d, s)
    q = M - a
    assert (a, q, q // 2, q // 2 / c) == (144, 256, 128, 8)
    R = ["Demander une date ferme, surveiller les sorties et prévenir Mme Petit", "Accepter, demander par écrit la date du solde et informer Mme Petit",
         "Ne pas accepter seul(e), demander le nouveau tarif par écrit et laisser décider Mme Petit", "Redonner la référence, la quantité et l'adresse, puis faire reformuler"]
    return dict(niveau=3, titre="Allô fournisseur : gérer un imprévu", entreprise="Électro Dumas", secteur="magasin d'électroménager",
        contexte="Tu es assistant(e) chez Électro Dumas. Le jour 4, le stock de bouilloires BK-17 atteint exactement le stock d'alerte et tu passes la commande chez Électrodis. Tu appelles pour confirmer. Mme Petit, ta responsable, attend tes calculs. Chaque imprévu est étudié séparément.",
        documents=[dict(titre="Fiche article BK-17 « bouilloire »", champs=[["Fournisseur", "Électrodis"], ["Consommation moyenne", "16 par jour"], ["Délai de livraison", "7 jours"], ["Stock de sécurité", "32"], ["Stock maximum", "400"]]),
                   dict(titre="Ce que le fournisseur peut annoncer", liste=["Imprévu 1 : « La livraison aura 2 jours de retard. »", "Imprévu 2 : « Nous livrons la moitié à la date prévue, et le reste 6 jours plus tard. »",
                        "Imprévu 3 : « Nos prix ont augmenté de 3 %. »", "Imprévu 4 : « Pouvez-vous me redonner la référence et l'adresse de livraison ? »"])],
        parties=[P("Quantité à commander", "La commande de départ", "Retrouve les chiffres de la commande passée le jour 4.", ["Question", "Réponse"],
                   [["Stock le jour 4 (stock d'alerte)", N(a)], ["Quantité commandée", N(q)], ["Livraison prévue : jour …", N(11)]], A_ALERTE + " " + A_QTE + " " + A_LIV,
                   ["Stock d'alerte = 16 × 7 + 32 = 144.", "Quantité = 400 − 144 = 256.", "Livraison : jour 4 + 7 = jour 11."], S_CALC),
                 P("Imprévu : retard de livraison", "Imprévu 1 : le retard", "Les ventes restent normales. Le stock tient-il jusqu'à la livraison ?", ["Question", "Réponse"],
                   [["Nouvelle livraison : jour …", N(13)], ["Quantité consommée pendant les 2 jours de retard", N(2 * c)], ["Stock restant à l'arrivée de la livraison", N(0)],
                    ["Conclusion", C("Le stock de sécurité couvre le retard, mais il ne reste plus de marge", ["Le stock de sécurité couvre le retard, mais il ne reste plus de marge", "Le stock de sécurité couvre le retard et il reste 32 bouilloires", "Le stock de sécurité ne suffit pas : on est en rupture le jour 11"])]],
                   "Calcule ce qu'on consomme pendant le retard (jours de retard × consommation), puis compare avec le stock de sécurité.",
                   ["Retard : 2 × 16 = 32, exactement le stock de sécurité.", "Le jour 13, il reste 144 − 9 × 16 = 0 : pas de rupture si les ventes restent normales, mais plus aucune marge."], S_IMPREVU, True),
                 P("Imprévu : livraison partielle", "Imprévu 2 : la livraison partielle", "La première moitié tient-elle jusqu'à l'arrivée du reste ?", ["Question", "Réponse"],
                   [["Quantité livrée en premier", N(q // 2)], ["Jours de vente couverts par cette moitié", N(8)], ["Tient-elle jusqu'à l'arrivée du reste ?", C("Oui", OUI_NON, True)]],
                   "Jours couverts = quantité livrée ÷ consommation par jour. Compare avec le nombre de jours avant l'arrivée du reste.",
                   ["Moitié : 256 ÷ 2 = 128.", "128 ÷ 16 = 8 jours. Le reste arrive 6 jours plus tard : la moitié suffit."], S_IMPREVU),
                 P("Réagir à un imprévu", "Que réponds-tu au téléphone ?", "Choisis la bonne réaction pour chaque imprévu.", ["Imprévu", "Ta réaction"],
                   [["1. Retard de 2 jours", C(R[0], R)], ["2. Livraison partielle", C(R[1], R)], ["3. Hausse de prix de 3 %", C(R[2], R)], ["4. Demande de précision", C(R[3], R)]],
                   "Relie l'imprévu à tes calculs, demande une confirmation écrite et informe ta responsable. Une hausse de prix ne s'accepte jamais seul(e).",
                   ["Le retard est tout juste couvert : on surveille le stock et on demande une date ferme.", "La hausse de prix est une décision qui revient à la responsable."], S_IMPREVU, True)])


def ex9():
    c, d, s, M = 25, 6, 60, 700
    a = alerte(c, d, s)
    q1 = 495
    mv = [("4 mai", "Vente", None, 90, NON), ("7 mai", "Vente", None, 85, NON), ("10 mai", "Vente", None, 80, OUI), ("13 mai", "Vente", None, 70, COURS), ("15 mai", "Vente", None, 55, COURS),
          ("16 mai", "Livraison", q1, None, RECU), ("20 mai", "Vente", None, 110, NON), ("24 mai", "Vente", None, 95, NON), ("28 mai", "Vente", None, 120, NON), ("31 mai", "Vente", None, 50, OUI)]
    cases, st = fiche_de_stock(460, [(e, x) for _, _, e, x, _ in mv])
    assert a == 210 and st == [370, 285, 205, 135, 80, 575, 465, 370, 250, 200] and M - 205 == q1
    sorties = sum(x or 0 for _, _, _, x, _ in mv)
    assert 460 + q1 - sorties == 200
    # le jour de la livraison, l'élève doit écrire la quantité lui-même
    lignes = [["1er mai", "Stock initial", "", "", "460", "Non"]] + [[dt, lib, N(e) if e else "", str(x or ""), cs, C(et, ETATS, True)] for (dt, lib, e, x, et), cs in zip(mv, cases)]
    return dict(niveau=3, titre="Un mois de stock complet", entreprise="Sport Altitude", secteur="magasin de sport",
        contexte="Tu es assistant(e) chez Sport Altitude. M. Moreau te confie la gourde inox GO-75 pour tout le mois de mai : tu tiens la fiche, tu passes les commandes et tu fais le bilan. Personne ne te dit quand commander.",
        documents=[dict(titre="Fiche article GO-75 « gourde inox »", champs=[["Fournisseur", "Inoxia"], ["Consommation moyenne", "25 par jour"], ["Délai de livraison", "6 jours"], ["Stock de sécurité", "60"], ["Stock maximum", "700"]])],
        parties=[P("Stock d'alerte", "Le stock d'alerte", "Calcule le niveau qui déclenche la commande.", ["Calcul", "Résultat"], [["Stock d'alerte", N(a)]], A_ALERTE, ["Stock d'alerte = 25 × 6 + 60 = 210."], S_CALC),
                 P("Fiche de stock", "La fiche de stock de mai", "Complète la fiche. La livraison du 16 mai correspond à la commande que tu as passée : à toi de trouver sa quantité.",
                   ["Date", "Mouvement", "Entrée", "Sortie", "Stock", "Commander ?"], lignes, A_FICHE + " " + A_QTE,
                   ["10 mai : 285 − 80 = 205, le stock passe sous 210. On commande 700 − 205 = 495, livrés le 16 mai.", "13 et 15 mai : la commande est en cours, on ne commande pas une deuxième fois.",
                    "16 mai : 80 + 495 = 575.", "28 mai : 250, encore au-dessus de 210. 31 mai : 200, on commande à nouveau."], S_FICHE),
                 P("Quantité à commander", "Les deux commandes", "Complète le suivi des commandes du mois.", ["Commande", "Date : le … mai", "Stock ce jour-là", "Quantité"],
                   [["N° 1", N(10), N(205), N(495)], ["N° 2", N(31), N(200), N(500)]], A_QTE, ["N° 1 : 700 − 205 = 495.", "N° 2 : 700 − 200 = 500."], S_CALC),
                 P("Bilan du stock", "Le bilan du mois", "Contrôle ton travail et réponds à M. Moreau.", ["Question", "Réponse"],
                   [["Total des sorties de mai", N(sorties)], ["Total des entrées de mai", N(q1)], ["Stock le plus bas du mois", N(80)], ["Le stock est-il passé sous le stock de sécurité ?", C("Non", OUI_NON, True)], ["Livraison de la commande n° 2 : le … juin", N(6)]],
                   "Contrôle : stock initial + entrées − sorties = stock final. Vérifie aussi que le stock ne passe jamais sous le stock de sécurité.",
                   [f"Sorties : {sorties}. Contrôle : 460 + 495 − {sorties} = 200, on retrouve bien le stock du 31 mai.", "Stock le plus bas : 80 le 15 mai, au-dessus du stock de sécurité (60).", "Livraison : 31 mai + 6 jours = 6 juin."], S_FICHE)])


def ex10():
    c, d, s, M = 18, 5, 30, 450
    a = alerte(c, d, s)
    x = [45, 38, 32, 30, 20]
    cases, st = fiche_de_stock(230, [(None, v) for v in x])
    coll = [185, 147, 125, 95, 75]
    assert a == 120 and st == [185, 147, 115, 85, 65] and coll[2] - 30 == 95 and coll[3] - 20 == 75
    V = ["Juste", "Erreur de calcul", "Erreur reportée"]
    ver = [V[0], V[0], V[1], V[2], V[2]]
    dates = ["4 juin", "6 juin", "9 juin", "11 juin", "12 juin"]
    return dict(niveau=3, titre="Contrôler la fiche d'un collègue", entreprise="Cycles Barnier", secteur="magasin de cycles",
        contexte="Tu es assistant(e) chez Cycles Barnier. Un collègue a tenu la fiche des chambres à air CA-26 pendant ton absence. Le comptage du 12 juin ne correspond pas à sa fiche. Le responsable te demande de tout vérifier.",
        documents=[dict(titre="Fiche article CA-26 « chambre à air »", champs=[["Consommation moyenne", "18 par jour"], ["Délai de livraison", "5 jours"], ["Stock de sécurité", "30"], ["Stock maximum", "450"]]),
                   dict(titre="Les notes du collègue", texte=["« Stock d'alerte : 18 × 5 = 90. Le 12 juin, le stock est à 75, donc sous 90 : je commande 450 − 75 = 375 chambres à air. »"])],
        parties=[P("Stock d'alerte", "Le stock d'alerte", "Refais le calcul et trouve l'erreur du collègue.", ["Question", "Réponse"],
                   [["Stock minimum", N(c * d)], ["Stock d'alerte", N(a)], ["Erreur du collègue", C("Il a oublié le stock de sécurité", ["Il a oublié le stock de sécurité", "Il s'est trompé de délai de livraison", "Il a ajouté le stock maximum", "Il n'a pas fait d'erreur"])]],
                   A_ALERTE, ["18 × 5 = 90 est le stock minimum. Il manque le stock de sécurité : 90 + 30 = 120. C'est un piège du cours."], S_PIEGES, True),
                 P("Fiche de stock", "La fiche de stock", "Recalcule chaque stock, puis juge la ligne du collègue : juste, erreur de calcul (il s'est trompé ici) ou erreur reportée (calcul bon, mais il part d'un stock faux).",
                   ["Date", "Sortie", "Stock du collègue", "Stock juste", "Contrôle"], [["2 juin", "", "230", "230", "Juste"]] + [[dt, str(v), str(k), cs, C(w, V, True)] for dt, v, k, cs, w in zip(dates, x, coll, cases, ver)],
                   "Repars du stock initial (230) et retire chaque sortie, sans regarder les stocks du collègue.",
                   ["9 juin : 147 − 32 = 115, et non 125. L'erreur est là.", "11 et 12 juin : ses soustractions sont bonnes, mais il part d'un stock trop haut de 10.", "Le vrai stock du 12 juin est 65."], S_FICHE),
                 P("Jour de commande", "La bonne commande", "Quelle commande aurait-il fallu passer ?", ["Question", "Réponse"],
                   [["Date de la commande : le … juin", N(9)], ["Stock ce jour-là", N(115)], ["Quantité à commander", N(M - 115)], ["Livraison prévue le … juin", N(14)]],
                   "On commande dès que le stock atteint le stock d'alerte ou passe dessous. " + A_QTE + " " + A_LIV,
                   ["Le 9 juin, le stock (115) passe sous le stock d'alerte (120).", "Quantité = 450 − 115 = 335. Livraison : 9 juin + 5 jours = 14 juin."], S_CALC),
                 P("Risque de rupture", "Les conséquences", "Le collègue a commandé le 12 juin seulement. Explique le risque.", ["Question", "Réponse"],
                   [["Jours de retard sur la commande", N(3)], ["Stock réel le 12 juin", N(65)], ["Consommation prévue pendant le délai de livraison", N(90)],
                    ["Quel est le risque ?", C("Une rupture de stock avant la livraison", ["Une rupture de stock avant la livraison", "Un surstockage avant la livraison", "Aucun risque : la commande est passée"])],
                    ["Que fais-tu ?", C("J'informe le responsable et je corrige la fiche", ["J'informe le responsable et je corrige la fiche", "Je corrige la fiche sans rien dire", "J'attends la livraison pour voir"])]],
                   "Compare le stock restant avec ce qu'on va consommer pendant le délai de livraison.",
                   ["Il fallait commander le 9 juin : 3 jours de retard.", "Pendant les 5 jours de délai, on consomme 90, mais il ne reste que 65 : on tombe en rupture avant la livraison."], S_PIEGES, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
