"""Dossier 13 · Rendre compte de l'équilibre financier : 10 exercices à compléter.
Formules : cours D13. Entreprises et bilans inventés."""
from commun import *

COMPETENCE = "2.2.6"
S_VOCA = "D13 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D13 · Fiche élève, partie 2 « La méthode en 4 étapes »"
S_EX = "D13 · Fiche élève, partie 3 « L'exemple résolu »"
S_FORM = "D13 · Fiche élève, partie 4 « Les formules »"
S_PIEGES = "D13 · Fiche élève, partie 5 « Les pièges à éviter »"
A_FR = "FR = ressources stables − actif immobilisé. Ressources stables = capitaux propres + emprunts."
A_BFR = "BFR = (stocks + créances) − dettes d'exploitation. Les disponibilités n'entrent pas dans le BFR."
A_TR = "Trésorerie = FR − BFR. On vérifie avec disponibilités − découvert."
MASSES = ["Actif immobilisé", "Stocks et créances", "Disponibilités", "Ressources stables", "Dettes d'exploitation", "Découvert"]


def bilan(titre, immo, sto, cre, dis, cap, emp, det, dec):
    assert immo + sto + cre + dis == cap + emp + det + dec, titre
    b = dict(immo=immo, sto=sto, cre=cre, dis=dis, cap=cap, emp=emp, det=det, dec=dec)
    b.update(rs=cap + emp, ac=sto + cre)
    b.update(fr=b["rs"] - immo, bfr=b["ac"] - det)
    b["tr"] = b["fr"] - b["bfr"]
    assert b["tr"] == dis - dec
    b["doc"] = tab(titre, ["Actif", "€", "Passif", "€"], [["Actif immobilisé (net)", I(immo), "Capitaux propres", I(cap)], ["Stocks", I(sto), "Emprunts à long terme", I(emp)], ["Créances clients", I(cre), "Dettes d'exploitation", I(det)], ["Disponibilités", I(dis), "Découvert bancaire", I(dec)], ["Total", I(immo + sto + cre + dis), "Total", I(cap + emp + det + dec)]])
    return b


def exp_ind(b):
    return [f"FR : ({I(b['cap'])} + {I(b['emp'])}) − {I(b['immo'])} = {EI(b['fr'])}.", f"BFR : ({I(b['sto'])} + {I(b['cre'])}) − {I(b['det'])} = {EI(b['bfr'])}.", f"Trésorerie : {I(b['fr'])} − {I(b['bfr'])} = {EI(b['tr'])}." if b["bfr"] >= 0 else f"Trésorerie : {EI(b['tr'])}.", f"Vérification : {I(b['dis'])} − {I(b['dec'])} = {EI(b['tr'])}."]


def indic(titre, b, p="", detail=True, consigne="Calcule les indicateurs, en euros. Un montant négatif s'écrit avec le signe −."):
    lg = []
    if detail:
        lg += [["Ressources stables", L(b["rs"], p + "rs")], ["Fonds de roulement (FR)", L(b["fr"], p + "fr", -b["immo"], **{p + "rs": 1})], ["Stocks + créances", L(b["ac"], p + "ac")], ["Besoin en fonds de roulement (BFR)", L(b["bfr"], p + "bfr", -b["det"], **{p + "ac": 1})]]
    else:
        lg += [["Fonds de roulement (FR)", L(b["fr"], p + "fr")], ["Besoin en fonds de roulement (BFR)", L(b["bfr"], p + "bfr")]]
    lg += [["Trésorerie = FR − BFR", L(b["tr"], p + "tr", **{p + "fr": 1, p + "bfr": -1})], ["Vérification : disponibilités − découvert", L(b["dis"] - b["dec"])]]
    return P("FR, BFR et trésorerie", titre, consigne, ["Indicateur", "Montant (€)"], lg, A_FR + " " + A_BFR + " " + A_TR, exp_ind(b), S_FORM)


def equi(b, *plus):
    return P("Commenter", "Le commentaire", "Complète le commentaire.", ["Phrase", "À compléter"], [["Le fonds de roulement est…", C("positif" if b["fr"] > 0 else "négatif", ["positif", "négatif"], True)], ["Il … le besoin en fonds de roulement.", C("couvre" if b["tr"] >= 0 else "ne couvre pas", ["couvre", "ne couvre pas"], True)], ["La trésorerie est…", C("positive" if b["tr"] > 0 else "négative", ["positive", "négative"], True)], ["L'entreprise est-elle équilibrée ?", C("Oui" if b["tr"] > 0 and b["fr"] > 0 else "Non", OUI_NON, True)], *plus],
             "Équilibrée : le FR finance les biens durables et couvre le BFR, donc la trésorerie est positive.", [f"FR : {EI(b['fr'])}. BFR : {EI(b['bfr'])}. Trésorerie : {EI(b['tr'])}."], S_VOCA, True)


def ex1():
    o = [("Machines, en valeur nette", MASSES[0]), ("Marchandises en stock", MASSES[1]), ("Factures que les clients n'ont pas encore payées", MASSES[1]), ("Argent sur le compte en banque", MASSES[2]), ("Capitaux propres", MASSES[3]), ("Emprunt sur 7 ans", MASSES[3]), ("Dettes envers les fournisseurs", MASSES[4]), ("Concours bancaires courants", MASSES[5])]
    return EX(1, "Classer les postes du bilan", "opale", "Le bilan de la jardinerie vient d'arriver. Tu ranges d'abord chaque poste dans une grande masse.", [],
        [choix("Grandes masses du bilan", "Les grandes masses", "Où ranges-tu chaque poste ?", ["Poste", "Grande masse"], o, MASSES, "Actif : ce que l'entreprise possède. Passif : comment c'est financé.", ["L'emprunt à long terme est une ressource stable.", "« Concours bancaires courants » est le nom du découvert."], S_VOCA, True),
         vf("Bilan", [("Le bilan est une photo du patrimoine à une date.", 1), ("Le découvert est une ressource stable.", 0), ("Les immobilisations sont prises en valeur nette.", 1)], "Relis les pièges du cours.", ["Le découvert est une dette de trésorerie.", "Valeur nette : valeur d'achat − amortissements."], S_PIEGES)])


def ex2():
    m = [("Boutique A", 52000, 18000, 58000), ("Boutique B", 30000, 9000, 44000), ("Boutique C", 75000, 25000, 86000)]
    return EX(1, "Calculer le fonds de roulement", "azur", "La savonnerie a trois boutiques. La gérante veut savoir lesquelles ont une réserve.", [],
        [P("Fonds de roulement", "Le FR", "Calcule les ressources stables, puis le FR. Un montant négatif s'écrit avec le signe −.", ["Boutique", "Capitaux propres", "Emprunts", "Actif immobilisé net", "Ressources stables (€)", "FR (€)"], [[n, EI(a), EI(b), EI(c), L(a + b, f"r{i}"), L(a + b - c, None, -c, **{f"r{i}": 1})] for i, (n, a, b, c) in enumerate(m)], A_FR,
           [f"{n} : {I(a)} + {I(b)} = {I(a + b)} ; {I(a + b)} − {I(c)} = {EI(a + b - c)}." for n, a, b, c in m], S_FORM, True),
         P("Fonds de roulement", "La lecture", "Réponds.", ["Question", "Réponse"], [["Quelle boutique a un FR négatif ?", C("Boutique B", ["Boutique A", "Boutique B", "Boutique C"], True)], ["Que veut dire un FR négatif ?", C("Les ressources stables ne financent pas tous les biens durables", ["Les ressources stables ne financent pas tous les biens durables", "L'entreprise a trop d'argent en banque", "Les clients paient trop vite"])]], "Le FR est la réserve qui reste après avoir financé les biens durables.", ["Boutique B : il manque 5 000 € de ressources stables."], S_VOCA)])


def ex3():
    b = bilan("Bilan au 31/12/2026", 45000, 26000, 14000, 5000, 48000, 12000, 30000, 0)
    return EX(1, "FR, BFR et trésorerie", "lumen", "Tu calcules les trois indicateurs de la papeterie, étape par étape.", [b["doc"]], [indic("Les indicateurs", b), equi(b)])


def ex4():
    b = bilan("Bilan", 48000, 26000, 18000, 7000, 57000, 14000, 28000, 0)
    return EX(2, "Du bilan aux grandes masses", "morvan", "Le comptable t'envoie les postes au 31/12/2026, sans les classer. Tu construis les grandes masses.",
        [tab("Les postes de l'actif", ["Poste", "Valeur d'achat", "Amortissements"], [["Machines", EI(64000), EI(24000)], ["Mobilier", EI(12000), EI(4000)]]), lst("Les autres postes", "Stock de bois : 15 000 €. Stock de meubles finis : 11 000 €.", "Créances clients : 18 000 €.", "Banque : 6 500 €. Caisse : 500 €.", "Capital : 40 000 €. Réserves : 12 000 €. Résultat de l'année : 5 000 €.", "Emprunt sur 5 ans : 14 000 €.", "Fournisseurs : 20 000 €. État et organismes sociaux : 8 000 €.")],
        [P("Grandes masses du bilan", "Les grandes masses", "Calcule chaque masse, en euros.", ["Grande masse", "Montant (€)"], [["Actif immobilisé net", L(48000, "ai")], ["Stocks", L(26000, "s")], ["Créances", L(18000)], ["Disponibilités", L(7000, "di")], ["Capitaux propres", L(57000, "cp")], ["Emprunts à long terme", L(14000)], ["Dettes d'exploitation", L(28000, "de")]], "Valeur nette = valeur d'achat − amortissements. Le résultat de l'année fait partie des capitaux propres.",
           ["Actif immobilisé : (64 000 − 24 000) + (12 000 − 4 000) = 48 000 €.", "Stocks : 15 000 + 11 000 = 26 000 €.", "Disponibilités : 6 500 + 500 = 7 000 €.", "Capitaux propres : 40 000 + 12 000 + 5 000 = 57 000 €.", "Dettes d'exploitation : 20 000 + 8 000 = 28 000 €."], S_METH),
         P("Équilibre du bilan", "Le contrôle", "Vérifie que le bilan est équilibré.", ["Total", "Montant (€)"], [["Total de l'actif", L(99000, None, 18000, ai=1, s=1, di=1)], ["Total du passif", L(99000, None, 14000, cp=1, de=1)]], "Actif = passif.", ["48 000 + 26 000 + 18 000 + 7 000 = 99 000 €.", "57 000 + 14 000 + 28 000 = 99 000 €."], S_VOCA),
         indic("Les indicateurs", b, "i", False)])


def ex5():
    b = bilan("Bilan au 31/12/2026", 60000, 32000, 26000, 1000, 52000, 15000, 39000, 13000)
    return EX(2, "Une entreprise à découvert", "arlequin", "La banque a appelé : le compte est souvent à découvert. Tu cherches pourquoi.", [b["doc"]],
        [indic("Les indicateurs", b), equi(b, ["Le découvert finance…", C("une partie des stocks et des créances", ["une partie des stocks et des créances", "les capitaux propres", "l'emprunt"])]),
         choix("Améliorer la trésorerie", "Que faire ?", "Cette action améliore-t-elle la trésorerie ?", ["Action", "Oui ou non ?"], [("Faire payer les clients plus vite", "Oui"), ("Garder plus de stock", "Non"), ("Apporter de nouveaux capitaux", "Oui"), ("Acheter une machine au comptant", "Non")], OUI_NON, "Il faut augmenter le FR ou diminuer le BFR.", ["Clients plus rapides : moins de créances, donc un BFR plus petit.", "Nouveaux capitaux : plus de ressources stables, donc un FR plus grand."], S_FORM, True)])


def ex6():
    lg = [("Ressources stables", 95000, 95000, 115000, "r"), ("Actif immobilisé net", 70000, 90000, 90000, "a")]
    return EX(2, "Comptant ou emprunt ?", "graphea", "L'imprimerie veut acheter une machine à 20 000 €. Le gérant hésite : payer comptant ou emprunter sur 5 ans ?", [chp("Aujourd'hui", ["Ressources stables", EI(95000)], ["Actif immobilisé net", EI(70000)], ["BFR", EI(18000)])],
        [P("Financer un investissement", "Les deux solutions", "Calcule la situation juste après l'achat. Le BFR ne change pas.", ["Ligne", "Aujourd'hui", "Payée comptant", "Avec un emprunt"],
           [[n, I(x), L(y, k + "1"), L(z, k + "2")] for n, x, y, z, k in lg] + [["FR", "25 000", L(5000, "f1", r1=1, a1=-1), L(25000, "f2", r2=1, a2=-1)], ["BFR", "18 000", "18 000", "18 000"], ["Trésorerie", "7 000", L(-13000, None, -18000, f1=1), L(7000, None, -18000, f2=1)]], "La machine augmente l'actif immobilisé dans les deux cas. L'emprunt augmente aussi les ressources stables.",
           ["Comptant : 95 000 − 90 000 = 5 000 € de FR ; 5 000 − 18 000 = −13 000 €.", "Emprunt : 95 000 + 20 000 = 115 000 € ; 115 000 − 90 000 = 25 000 € ; 25 000 − 18 000 = 7 000 €."], S_EX, True),
         P("Conseiller", "Le conseil", "Réponds au gérant.", ["Question", "Réponse"], [["Solution à conseiller", C("L'emprunt", ["L'emprunt", "Le paiement comptant"], True)], ["Règle à citer", C("Un investissement durable se finance par une ressource durable", ["Un investissement durable se finance par une ressource durable", "Une machine se paie toujours comptant", "Le découvert finance les machines"])], ["De combien le FR baisse-t-il si on paie comptant ? (€)", N(20000)]], "Compare les deux trésoreries.", ["25 000 − 5 000 = 20 000 € de baisse : le prix de la machine."], S_METH, True)])


def ex7():
    a = bilan("Magasin de Nantes", 50000, 20000, 16000, 9000, 58000, 12000, 25000, 0)
    b = bilan("Magasin de Rennes", 82000, 30000, 24000, 2000, 60000, 16000, 44000, 18000)
    return EX(2, "Comparer deux magasins", "sport", "La direction compare deux magasins du réseau. Elle veut savoir lequel est en difficulté, et pourquoi.", [a["doc"], b["doc"]],
        [indic("Nantes", a, "a", False), indic("Rennes", b, "b", False),
         P("Comparer", "La comparaison", "Réponds à la direction.", ["Question", "Réponse"], [["Magasin équilibré", C("Nantes", ["Nantes", "Rennes"], True)], ["Problème principal de l'autre magasin", C("Ses ressources stables ne financent pas ses biens durables", ["Ses ressources stables ne financent pas ses biens durables", "Il n'a pas assez de stocks", "Il a trop d'argent en banque"])], ["Un bilan plus gros veut-il dire une meilleure santé ?", C("Non", OUI_NON, True)]], "Compare d'abord les deux FR.", ["Rennes a un bilan plus gros (138 000 €), mais un FR négatif."], S_VOCA, True)])


def ex8():
    b = bilan("Bilan", 93000, 34500, 41200, 3300, 97000, 22000, 51000, 2000)
    return EX(3, "Un diagnostic complet", ("Ferronnerie Delage", "atelier de ferronnerie", "à la Ferronnerie Delage"), "La gérante rencontre la banque demain. Tu prépares seul(e) le diagnostic au 31/12/2026, puis tu étudies l'achat d'une machine à 15 000 €.",
        [tab("Les biens durables", ["Bien", "Valeur d'achat", "Amortissements"], [["Machines", EI(120000), EI(45000)], ["Véhicules", EI(30000), EI(12000)]]), lst("Les autres postes", "Stocks : 34 500 €. Créances clients : 41 200 €. Banque : 3 300 €.", "Capital et réserves : 88 000 €. Résultat de l'année : 9 000 €. Emprunt sur 6 ans : 22 000 €.", "Fournisseurs : 36 800 €. État et organismes sociaux : 14 200 €.", "Concours bancaires courants : 2 000 €.")],
        [P("Grandes masses du bilan", "Les grandes masses", "Calcule chaque masse, en euros.", ["Grande masse", "Montant (€)"], [["Actif immobilisé net", L(93000, "ai")], ["Stocks + créances", L(75700, "ac")], ["Ressources stables", L(119000, "rs")], ["Dettes d'exploitation", L(51000, "de")]], "Attention à la valeur nette et au découvert.", ["Actif immobilisé : (120 000 − 45 000) + (30 000 − 12 000) = 93 000 €.", "34 500 + 41 200 = 75 700 €.", "88 000 + 9 000 + 22 000 = 119 000 €.", "36 800 + 14 200 = 51 000 €."], S_METH),
         P("FR, BFR et trésorerie", "Les indicateurs", "Calcule, en euros.", ["Indicateur", "Montant (€)"], [["FR", L(26000, "fr", rs=1, ai=-1)], ["BFR", L(24700, "bfr", ac=1, de=-1)], ["Trésorerie = FR − BFR", L(1300, "tr", fr=1, bfr=-1)], ["Vérification : disponibilités − découvert", L(1300)]], A_FR + " " + A_BFR, ["119 000 − 93 000 = 26 000 €.", "75 700 − 51 000 = 24 700 €.", "26 000 − 24 700 = 1 300 €.", "3 300 − 2 000 = 1 300 €."], S_FORM),
         P("Financer un investissement", "Le projet de machine", "Calcule la trésorerie juste après l'achat.", ["Question", "Réponse"], [["Trésorerie si on paie comptant (€)", L(-13700, None, -15000, tr=1)], ["Trésorerie avec un emprunt de 15 000 € (€)", L(1300, tr=1)], ["Conseil", C("Emprunter", ["Emprunter", "Payer comptant"], True)], ["L'entreprise est-elle équilibrée avant l'achat ?", C("Oui", OUI_NON, True)]], "Comptant : le FR baisse du prix de la machine. Emprunt : le FR ne change pas.", ["1 300 − 15 000 = −13 700 €.", "Avec l'emprunt, le FR reste à 26 000 €."], S_EX, True)])


def ex9():
    b = bilan("Bilan au 31/12/2026", 64000, 28000, 42000, 2000, 60000, 18000, 44000, 14000)
    return EX(3, "Faire baisser le BFR", ("Menuiserie Tessier", "menuiserie", "à la Menuiserie Tessier"), "L'entreprise est à découvert. Le gérant a deux idées : faire payer les clients plus vite, puis réduire les stocks. Tu mesures leur effet.", [b["doc"]],
        [indic("La situation de départ", b),
         P("Agir sur le BFR", "Les deux idées", "Le FR ne change pas. Calcule après chaque action, l'une après l'autre.", ["Ligne", "Clients plus rapides : − 15 000 € de créances", "Puis − 4 000 € de stocks"], [["Stocks + créances", L(55000, "x1", -15000, ac=1), L(51000, "x2", -4000, x1=1)], ["BFR", L(11000, "y1", -44000, x1=1), L(7000, "y2", -44000, x2=1)], ["Trésorerie", L(3000, None, fr=1, y1=-1), L(7000, None, fr=1, y2=-1)]], A_BFR + " " + A_TR,
           ["70 000 − 15 000 = 55 000 ; 55 000 − 44 000 = 11 000 ; 14 000 − 11 000 = 3 000 €.", "55 000 − 4 000 = 51 000 ; 51 000 − 44 000 = 7 000 ; 14 000 − 7 000 = 7 000 €."], S_FORM, True),
         P("Commenter", "Le commentaire", "Complète la note au gérant.", ["Phrase", "À compléter"], [["Le BFR est l'argent… par l'activité.", C("bloqué", ["bloqué", "gagné", "emprunté"])], ["Quand les clients paient plus vite, le BFR…", C("diminue", ["diminue", "augmente", "ne change pas"])], ["Et la trésorerie…", C("s'améliore", ["s'améliore", "se dégrade", "ne change pas"])], ["Une seule action suffit-elle à supprimer le découvert ?", C("Oui", OUI_NON, True)]], "Regarde la trésorerie après la première action.", ["Après la première action, la trésorerie passe de −12 000 € à 3 000 €."], S_VOCA, True)])


def ex10():
    b = bilan("Bilan", 56000, 22000, 19000, 4000, 54000, 16000, 28000, 3000)
    J = ["Juste", "Valeur d'achat au lieu de valeur nette", "Emprunt oublié", "Disponibilités comptées en trop"]
    return EX(3, "Contrôler le calcul d'un collègue", "barnier", "Hugo annonce une trésorerie de −53 000 €. La gérante est très inquiète. Tu refais ses calculs.",
        [chp("Les chiffres exacts au 31/12/2026", ["Biens durables, valeur d'achat", EI(90000)], ["Amortissements", EI(34000)], ["Stocks", EI(22000)], ["Créances clients", EI(19000)], ["Disponibilités", EI(4000)], ["Capitaux propres", EI(54000)], ["Emprunt à long terme", EI(16000)], ["Dettes d'exploitation", EI(28000)], ["Découvert", EI(3000)]),
         tab("Les calculs d'Hugo", ["Ligne", "Son calcul", "Résultat"], [["Actif immobilisé", "90 000", "90 000 €"], ["Ressources stables", "54 000", "54 000 €"], ["Stocks et créances", "22 000 + 19 000 + 4 000", "45 000 €"], ["Dettes d'exploitation", "28 000", "28 000 €"], ["Trésorerie", "(54 000 − 90 000) − (45 000 − 28 000)", "−53 000 €"]])],
        [choix("Contrôler un calcul", "Le contrôle", "Que penses-tu de chaque ligne ?", ["Ligne", "Ton avis"], [("Actif immobilisé", J[1]), ("Ressources stables", J[2]), ("Stocks et créances", J[3]), ("Dettes d'exploitation", J[0])], J, A_FR + " " + A_BFR, ["Actif immobilisé : 90 000 − 34 000 = 56 000 €.", "Ressources stables : 54 000 + 16 000 = 70 000 €.", "Les disponibilités ne vont pas dans le BFR."], S_PIEGES, True),
         indic("Les bons indicateurs", b),
         P("Rassurer", "Le message à la gérante", "Complète.", ["Phrase", "À compléter"], [["La trésorerie est en réalité de (€)", L(1000, tr=1)], ["L'entreprise est donc…", C("équilibrée, mais de peu", ["équilibrée, mais de peu", "en grave difficulté", "très riche"])], ["Un bénéfice est-il la même chose que de la trésorerie ?", C("Non", OUI_NON, True)]], A_TR, ["La trésorerie est positive, mais petite : il faut la surveiller.", "Le résultat va dans les capitaux propres ; la trésorerie, c'est FR − BFR."], S_PIEGES, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
