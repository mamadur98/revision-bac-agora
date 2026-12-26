"""Dossier 2 · Valoriser les stocks et suivre les coûts : 10 exercices à compléter.
Méthodes : séance du professeur « Combien vaut notre stock ? ». Forme inspirée de l'atelier du CERPEG
« Le suivi et la valorisation du stock ». Entreprises et chiffres inventés."""
from commun import *

COMPETENCE = "2.1.1"
_D = "D2 · Diaporama « Combien vaut notre stock ? », diapo "
S_POURQUOI, S_COUT = _D + "6 « Pourquoi donner une valeur au stock ? »", _D + "7 « Une entrée vaut son coût d'achat »"
S_CMUP, S_FICHE = _D + "9 « Le CMUP, le calcul »", _D + "10 « La fiche de stock valorisée au CMUP »"
S_PEPS, S_COMP = _D + "11 « Premier entré, premier sorti »", _D + "12 « Deux méthodes, deux résultats »"
A_COUT = "Prix net = prix brut − remise. Transport par unité = frais de transport ÷ quantité livrée. Coût d'achat unitaire = prix net + frais d'achat par unité."
A_CMUP = "CMUP = (valeur du stock avant + valeur de l'entrée) ÷ (quantité avant + quantité entrée). On le recalcule après chaque entrée."
A_FICHE = "Une entrée vaut son coût d'achat. Une sortie vaut quantité × CMUP. Le CMUP ne change qu'après une entrée."
A_PEPS = "Premier entré, premier sorti : on vide d'abord les articles les plus anciens, à leur coût. Quand ils sont finis, on prend dans la livraison suivante."


def ex1():
    art = [("Cahiers", 2.5, 10, 400, 60), ("Stylos", .8, 5, 500, 20), ("Classeurs", 3, 20, 200, 50)]
    lg, ex_ = [], []
    for i, (n, b, r, q, t) in enumerate(art):
        net, tu = b * (100 - r) / 100, t / q
        lg.append([n, L(net, f"n{i}"), L(tu, f"t{i}"), L(net + tu, **{f"n{i}": 1, f"t{i}": 1})])
        ex_.append(f"{n} : prix net = {M(b)} − {M(b*r/100)} = {M(net)} ; transport = {t} ÷ {q} = {M(tu)} ; coût d'achat = {M(net)} + {M(tu)} = {M(net+tu)} €.")
    return EX(1, "Calculer un coût d'achat", "lumen", "Trois livraisons sont arrivées ce matin. Avant de les entrer en stock, tu calcules combien coûte vraiment chaque article.",
        [tab("Les trois livraisons (montants hors taxes)", ["Article", "Prix brut", "Remise", "Quantité", "Transport total"], [[n, E(b), f"{r} %", q, E(t)] for n, b, r, q, t in art])],
        [P("Coût d'achat", "Le coût d'achat unitaire", "Calcule, pour une unité de chaque article.", ["Article", "Prix net", "Transport par unité", "Coût d'achat"], lg, A_COUT, ex_, S_COUT),
         choix("Frais d'achat", "Les frais à compter", "Ces frais entrent-ils dans le coût d'achat ?", ["Frais", "Dans le coût d'achat ?"],
               [("Le transport payé au fournisseur", "Oui"), ("Les droits de douane", "Oui"), ("La publicité pour vendre les cahiers", "Non"), ("L'assurance du transport de la marchandise", "Oui"), ("Le loyer du magasin", "Non"), ("La livraison chez les clients", "Non")],
               OUI_NON, "Les frais d'achat sont ceux que l'on paie pour faire venir l'article jusqu'à l'entreprise.",
               ["Transport, douane et assurance du transport : payés pour faire venir l'article.", "Publicité, loyer, livraison aux clients : ils ne servent pas à acheter l'article."], S_COUT, True)])


def ex2():
    art = [("Casques", 30, 21, 70, 24), ("Sonnettes", 100, 4, 300, 4.4), ("Antivols", 40, 15, 60, 17.5)]
    l1, l2, e1, e2 = [], [], [], []
    for i, (n, q0, c0, q1, c1) in enumerate(art):
        v0, v1 = q0 * c0, q1 * c1
        l1.append([n, L(v0, f"a{i}"), L(v1, f"b{i}"), L(v0 + v1, f"v{i}", **{f"a{i}": 1, f"b{i}": 1}), N(q0 + q1)])
        l2.append([n, L((v0 + v1) / (q0 + q1), **{f"v{i}": 1 / (q0 + q1)})])
        e1.append(f"{n} : {q0} × {M(c0)} = {M(v0)} ; {q1} × {M(c1)} = {M(v1)} ; total {M(v0+v1)} € pour {q0+q1} articles.")
        e2.append(f"{n} : {M(v0+v1)} ÷ {q0+q1} = {M((v0+v1)/(q0+q1))} €.")
    return EX(1, "Le CMUP après une livraison", "barnier", "Trois articles viennent d'être livrés, à un prix différent de l'ancien. Tu calcules leur nouveau coût moyen.",
        [tab("Avant et après la livraison", ["Article", "En stock", "Coût unitaire", "Livrés", "Coût d'achat unitaire"], [[n, a, E(b), c, E(d)] for n, a, b, c, d in art])],
        [P("CMUP", "Les valeurs", "Calcule la valeur du stock d'avant, celle de la livraison, puis les totaux.", ["Article", "Valeur du stock avant", "Valeur de l'entrée", "Valeur totale", "Quantité totale"], l1,
           "Valeur = quantité × coût unitaire. Puis on additionne les valeurs, et les quantités.", e1, S_CMUP, True),
         P("CMUP", "Le CMUP", "Calcule le coût moyen de chaque article.", ["Article", "CMUP"], l2, "CMUP = valeur totale ÷ quantité totale.",
           e2 + ["On ne fait pas la moyenne simple des deux prix : les articles les plus nombreux pèsent plus lourd."], S_CMUP)])


def ex3():
    T = ["Coût d'achat", "CMUP", "PEPS", "Prix net", "Frais d'achat"]
    return EX(1, "Les mots de la valorisation", "sport", "Ta responsable veut s'assurer que tu connais le vocabulaire avant de te confier la valeur du stock.", [],
        [choix("Vocabulaire", "Le vocabulaire", "Choisis le terme qui correspond. Chaque terme sert une seule fois.", ["Description", "Terme"],
               [("Le prix du fournisseur, une fois la remise enlevée", "Prix net"), ("Le transport, les droits de douane, l'assurance du transport", "Frais d'achat"), ("Le prix net plus les frais pour faire venir l'article", "Coût d'achat"),
                ("Un coût moyen, recalculé après chaque entrée", "CMUP"), ("On sort d'abord les articles les plus anciens, à leur coût", "PEPS")], T,
               "CMUP : coût moyen unitaire pondéré. PEPS : premier entré, premier sorti.",
               ["« Pondéré » veut dire que l'on tient compte des quantités.", "Le PEPS s'appelle aussi FIFO."], S_COMP),
         vf("Règles", [("Une entrée en stock se note à son coût d'achat.", 1), ("On recalcule le CMUP après chaque sortie.", 0), ("Pour le CMUP, on additionne les deux prix et on divise par 2.", 0),
                       ("L'entreprise garde la même méthode d'une année sur l'autre.", 1), ("Quand les prix montent, le PEPS donne un stock final plus élevé que le CMUP.", 1)], A_CMUP,
            ["Le CMUP change après une entrée, jamais après une sortie.", "La moyenne simple oublie les quantités.", "Prix en hausse : en PEPS, il reste les articles les plus récents, donc les plus chers."], S_COMP),
         choix("Pourquoi valoriser", "À quoi sert la valeur du stock ?", "Associe chaque situation à la personne ou au calcul concerné.", ["Situation", "La valeur du stock sert…"],
               [("Un incendie détruit la réserve.", "À l'assureur, pour le remboursement"), ("On veut savoir ce que rapportent les articles vendus.", "À calculer la marge")],
               ["À l'assureur, pour le remboursement", "À calculer la marge", "À choisir les horaires d'ouverture"], "Pense à ce que l'on doit savoir dans chaque cas : une valeur perdue, ou un coût à comparer au prix de vente.",
               ["L'assureur rembourse la valeur du stock : il faut la connaître.", "Marge : on compare ce que l'article a coûté et ce qu'il rapporte."], S_POURQUOI)])


def fiche(depart, mvts, p="f"):
    """mvts : [(date, libellé, +q ou −q, coût d'achat ou None)] -> lignes, explications, état final"""
    q, c = depart
    v = q * c
    lg, ex_, kv, kc = [], [], None, None
    for i, (dt, lib, dq, cu) in enumerate(mvts):
        kq = f"{p}{i}"
        if dq > 0:
            m = dq * cu
            q2, v2 = q + dq, v + m
            c2 = v2 / q2
            assert abs(c2 - num(c2)) < 1e-9, (dt, c2)
            lg.append([dt, lib, L(m, kq + "m"), N(q2), L(c2, kq + "c", **{kq + "v": 1 / q2}), L(v2, kq + "v", cste=0 if kv else v, **({kv: 1} if kv else {}), **{kq + "m": 1})])
            ex_.append(f"{dt} : entrée de {dq} × {M(cu)} = {M(m)} €. Stock : {M(v)} + {M(m)} = {M(v2)} €. CMUP : {M(v2)} ÷ {q2} = {M(c2)} €.")
            c, kc = c2, kq + "c"
        else:
            m = -dq * c
            q2, v2 = q + dq, v - m
            lg.append([dt, lib, L(m, kq + "m", **({kc: -dq} if kc else {})), N(q2), L(c), L(v2, kq + "v", cste=0 if kv else v, **({kv: 1} if kv else {}), **{kq + "m": -1})])
            ex_.append(f"{dt} : sortie de {-dq} × {M(c)} = {M(m)} €. Il reste {q2} articles : {M(v)} − {M(m)} = {M(v2)} €.")
        assert abs(q2 * c - v2) < 1e-6
        q, v, kv = q2, v2, kq + "v"
    # « lin » du CMUP utilise la valeur du stock de la même ligne : la clé doit exister avant le contrôle
    return lg, ex_, (q, c, v)


COLS = ["Date", "Mouvement", "Valeur du mouvement", "Quantité en stock", "Valeur du stock", "CMUP"]


def fiche_ordre(*a, **k):
    lg, ex_, fin = fiche(*a, **k)
    return [[l[0], l[1], l[2], l[3], l[5], l[4]] for l in lg], ex_, fin


def ex4():
    mv = [("4 mars", "Sortie de 80", -80, None), ("10 mars", "Livraison de 180 à 6,50 €", 180, 6.5), ("16 mars", "Sortie de 100", -100, None), ("24 mars", "Sortie de 50", -50, None)]
    lg, ex_, fin = fiche_ordre((200, 6), mv)
    return EX(2, "La fiche de stock au CMUP", "opale", "Tu tiens la fiche de stock des sacs de graines, en quantité et en valeur. Le magasin utilise la méthode du CMUP.",
        [chp("Sacs de graines", ["Stock au 1er mars", "200 sacs"], ["Coût unitaire", E(6)], ["Valeur du stock", E(1200)], ["Méthode", "CMUP après chaque entrée"])],
        [P("Fiche de stock au CMUP", "La fiche de mars", "Complète chaque ligne. Le prix de la livraison est déjà un coût d'achat, transport compris.", COLS, lg, A_FICHE, ex_, S_FICHE, True)])


def ex5():
    return EX(2, "Une sortie en PEPS", "montel", "Le garage revend des pneus et valorise son stock en PEPS. Les pneus de janvier et ceux de mars n'ont pas le même coût.",
        [tab("Stock de pneus au 5 mars", ["Lot", "Quantité", "Coût unitaire"], [["Ancien stock", 60, E(30)], ["Livraison du 5 mars", 100, E(33)]]), lst("Les sorties", "12 mars : 90 pneus", "20 mars : 20 pneus")],
        [P("Sortie en PEPS", "La sortie du 12 mars", "D'où viennent les 90 pneus ? Complète la quantité prise dans chaque lot et sa valeur.", ["Lot", "Quantité sortie", "Valeur"],
           [["Ancien stock à 30,00 €", N(60, "q1"), L(1800, "v1", q1=30)], ["Livraison à 33,00 €", N(30, "q2"), L(990, "v2", q2=33)], ["Total de la sortie", "90", L(2790, "vt", v1=1, v2=1)]], A_PEPS,
           ["On prend d'abord les 60 anciens : 60 × 30,00 = 1 800,00 €.", "Il en manque 90 − 60 = 30, pris dans la livraison : 30 × 33,00 = 990,00 €.", "Sortie : 1 800,00 + 990,00 = 2 790,00 €."], S_PEPS),
         P("Stock final en PEPS", "Le stock qui reste", "Calcule le stock après chaque sortie.", ["Date", "Valeur de la sortie", "Quantité en stock", "Valeur du stock"],
           [["12 mars", "voir partie 1", N(70), L(2310, "s1")], ["20 mars", L(660, "o2"), N(50), L(1650, s1=1, o2=-1)]], "Les anciens pneus sont tous sortis : tout ce qui reste vient de la livraison.",
           ["12 mars : 160 − 90 = 70 pneus. 70 × 33,00 = 2 310,00 €.", "20 mars : 20 × 33,00 = 660,00 €. Il reste 70 − 20 = 50 pneus : 50 × 33,00 = 1 650,00 €."], S_PEPS)])


def ex6():
    return EX(2, "De la facture à la valeur du stock", "lacombe", "La biscuiterie reçoit des boîtes en métal. Tu pars de la facture du fournisseur pour mettre à jour la valeur du stock, au CMUP.",
        [chp("Stock avant la livraison", ["Boîtes en métal", "300"], ["Coût unitaire", E(1.76)]), chp("Facture Métal Déco (hors taxes)", ["Quantité", "700 boîtes"], ["Prix brut", E(2.2)], ["Remise", "10 %"], ["Transport", E(56) + " pour toute la livraison"])],
        [P("Coût d'achat", "Le coût d'achat des boîtes livrées", "Calcule, pour une boîte.", ["Étape", "Montant"], [["Prix net après remise", L(1.98, "n")], ["Transport par boîte", L(.08, "t")], ["Coût d'achat unitaire", L(2.06, "c", n=1, t=1)]], A_COUT,
           ["2,20 − 10 % : 2,20 − 0,22 = 1,98 €.", "Transport : 56 ÷ 700 = 0,08 €.", "Coût d'achat : 1,98 + 0,08 = 2,06 €."], S_COUT),
         P("CMUP", "Le nouveau CMUP", "Calcule la valeur du stock après la livraison, puis le CMUP.", ["Étape", "Résultat"],
           [["Valeur du stock avant", L(528, "a")], ["Valeur de l'entrée", L(1442, "b", c=700)], ["Valeur du stock après", L(1970, "v", a=1, b=1)], ["Quantité en stock après", N(1000)], ["CMUP", L(1.97, "m", v=.001)]], A_CMUP,
           ["Avant : 300 × 1,76 = 528,00 €.", "Entrée : 700 × 2,06 = 1 442,00 €.", "Après : 528,00 + 1 442,00 = 1 970,00 € pour 1 000 boîtes. CMUP : 1 970,00 ÷ 1 000 = 1,97 €."], S_CMUP),
         P("Sortie au CMUP", "La sortie du lendemain", "L'atelier prend 400 boîtes.", ["Question", "Résultat"], [["Valeur de la sortie", L(788, "s", m=400)], ["Quantité restante", N(600)], ["Valeur du stock restant", L(1182, v=1, s=-1)]], A_FICHE,
           ["Sortie : 400 × 1,97 = 788,00 €.", "Reste : 1 970,00 − 788,00 = 1 182,00 €. Contrôle : 600 × 1,97 = 1 182,00 €."], S_FICHE)])


def ex7():
    return EX(2, "CMUP ou PEPS : comparer", "azur", "La gérante se demande quelle différence cela ferait de changer de méthode. Tu calcules les deux avec les mêmes chiffres.",
        [tab("Les flacons en avril", ["Mouvement", "Quantité", "Coût d'achat unitaire"], [["Stock au 1er avril", 400, E(.6)], ["Livraison du 6 avril", 600, E(.8)], ["Sortie du 15 avril", 700, "à calculer"]])],
        [P("CMUP", "Avec le CMUP", "Calcule la sortie et le stock final au CMUP.", ["Étape", "Montant"], [["CMUP après la livraison", L(.72, "m")], ["Valeur de la sortie", L(504, "s", m=700)], ["Valeur du stock final", L(216, "f", m=300)]], A_CMUP,
           ["(400 × 0,60 + 600 × 0,80) ÷ 1 000 = 0,72 €.", "Sortie : 700 × 0,72 = 504,00 €.", "Stock final : 300 × 0,72 = 216,00 €."], S_CMUP),
         P("PEPS", "Avec le PEPS", "Calcule la sortie et le stock final en PEPS.", ["Étape", "Montant"], [["Valeur de la sortie", L(480, "p")], ["Valeur du stock final", L(240, "g", cste=720, p=-1)]], A_PEPS,
           ["Sortie : 400 × 0,60 + 300 × 0,80 = 480,00 €.", "Stock final : 300 × 0,80 = 240,00 €."], S_PEPS),
         P("Comparer CMUP et PEPS", "La comparaison", "Compare les deux résultats.", ["Question", "Réponse"],
           [["Écart entre les deux stocks finaux (€)", L(24, g=1, f=-1)], ["Méthode qui donne le stock final le plus élevé", C("PEPS", ["CMUP", "PEPS"], True)],
            ["Peut-on changer de méthode chaque année ?", C("Non : on garde la même", ["Non : on garde la même", "Oui : on prend la plus élevée"])]], "Le prix des flacons a monté. Quels flacons reste-t-il en PEPS ?",
           ["240,00 − 216,00 = 24,00 €.", "En PEPS, il reste les flacons les plus récents, donc les plus chers.", "L'entreprise choisit une méthode et la garde d'une année sur l'autre."], S_COMP, True)])


def ex8():
    mv = [("3 mai", "Sortie de 200", -200, None), ("7 mai", "Livraison de 300", 300, 1.2), ("12 mai", "Sortie de 350", -350, None), ("19 mai", "Livraison de 750", 750, 1.3), ("27 mai", "Sortie de 400", -400, None)]
    lg, ex_, fin = fiche_ordre((500, 1), mv)
    assert fin == (600, 1.25, 750)
    return EX(3, "Un mois complet au CMUP", "maelle", "Tu tiens seul(e) la fiche des boîtes en carton pour le mois de mai. Deux livraisons sont arrivées, à deux prix différents.",
        [chp("Boîtes en carton", ["Stock au 1er mai", "500 boîtes à 1,00 €"], ["Méthode", "CMUP après chaque entrée"]),
         tab("Les deux factures (hors taxes)", ["Date", "Quantité", "Prix net", "Transport total"], [["7 mai", 300, E(1.14), E(18)], ["19 mai", 750, E(1.26), E(30)]])],
        [P("Coût d'achat", "Le coût d'achat", "Calcule le coût d'achat unitaire de chaque livraison.", ["Livraison", "Transport par boîte", "Coût d'achat"], [["7 mai", L(.06, "t1"), L(1.2, cste=1.14, t1=1)], ["19 mai", L(.04, "t2"), L(1.3, cste=1.26, t2=1)]], A_COUT,
           ["7 mai : 18 ÷ 300 = 0,06 ; 1,14 + 0,06 = 1,20 €.", "19 mai : 30 ÷ 750 = 0,04 ; 1,26 + 0,04 = 1,30 €."], S_COUT),
         P("Fiche de stock au CMUP", "La fiche de mai", "Complète la fiche.", COLS, lg, A_FICHE, ex_, S_FICHE, True)])


def ex9():
    return EX(3, "Trois lots en PEPS", "arlequin", "L'atelier valorise ses rouleaux de tissu en PEPS. Trois lots se suivent, à trois prix. Tu calcules les deux sorties de septembre.",
        [tab("Les mouvements de septembre", ["Date", "Mouvement", "Quantité", "Coût d'achat"], [["1er sept.", "Stock initial", 40, E(48)], ["6 sept.", "Livraison", 60, E(50)], ["10 sept.", "Sortie", 70, ""], ["17 sept.", "Livraison", 50, E(52)], ["24 sept.", "Sortie", 45, ""]])],
        [P("Sortie en PEPS", "La sortie du 10 septembre", "Répartis les 70 rouleaux entre les lots.", ["Lot", "Quantité", "Valeur"], [["Stock initial à 48,00 €", N(40, "a"), L(1920, "va", a=48)], ["Livraison du 6 à 50,00 €", N(30, "b"), L(1500, "vb", b=50)], ["Total", "70", L(3420, va=1, vb=1)]],
           A_PEPS, ["40 × 48,00 = 1 920,00 €.", "70 − 40 = 30 rouleaux de la livraison : 30 × 50,00 = 1 500,00 €.", "Total : 1 920,00 + 1 500,00 = 3 420,00 €."], S_PEPS),
         P("Sortie en PEPS", "La sortie du 24 septembre", "Répartis les 45 rouleaux entre les lots.", ["Lot", "Quantité", "Valeur"], [["Livraison du 6 à 50,00 €", N(30, "c"), L(1500, "vc", c=50)], ["Livraison du 17 à 52,00 €", N(15, "d"), L(780, "vd", d=52)], ["Total", "45", L(2280, vc=1, vd=1)]],
           A_PEPS, ["Il restait 60 − 30 = 30 rouleaux à 50,00 € : 30 × 50,00 = 1 500,00 €.", "45 − 30 = 15 rouleaux à 52,00 € : 15 × 52,00 = 780,00 €.", "Total : 1 500,00 + 780,00 = 2 280,00 €."], S_PEPS),
         P("Stock final en PEPS", "Le stock au 30 septembre", "Donne le stock final et contrôle-le.", ["Question", "Résultat"], [["Quantité en stock", N(35)], ["Valeur du stock final", L(1820)], ["Contrôle : stock initial + les deux livraisons", L(7520)], ["Contrôle : total des deux sorties", L(5700)]],
           "Contrôle : stock initial + entrées − sorties = stock final.", ["50 − 15 = 35 rouleaux à 52,00 € : 35 × 52,00 = 1 820,00 €.", "40 × 48,00 + 60 × 50,00 + 50 × 52,00 = 7 520,00 €.", "3 420,00 + 2 280,00 = 5 700,00 €. On retrouve 7 520,00 − 5 700,00 = 1 820,00 €."], S_PEPS)])


def ex10():
    J = ["Juste", "Faux"]
    return EX(3, "Contrôler la fiche d'un collègue", "graphea", "Karim a valorisé le stock de cartons de papier pendant ton absence. La valeur finale te semble bizarre : tu contrôles son travail avant de le transmettre.",
        [chp("Les données", ["Stock au 1er juin", "100 cartons à 15,00 €"], ["5 juin", "Sortie de 40 cartons"], ["11 juin", "Livraison de 90 cartons : prix net 16,00 €, transport 90,00 €"], ["18 juin", "Sortie de 70 cartons"], ["Méthode", "CMUP"]),
         tab("Le brouillon de Karim", ["Étape", "Son résultat"], [["Stock après la sortie du 5 juin", "60 cartons"], ["Coût d'achat de la livraison", E(16)], ["CMUP après la livraison", "(15,00 + 16,00) ÷ 2 = 15,50 €"], ["Quantité après la livraison", "150 cartons"], ["Valeur de la sortie du 18 juin", "70 × 15,50 = 1\u202f085,00 €"]])],
        [choix("Contrôler une fiche", "Juste ou faux ?", "Contrôle chaque résultat de Karim.", ["Résultat de Karim", "Ton avis"], [("60 cartons après la sortie du 5 juin", "Juste"), ("Coût d'achat de 16,00 €", "Faux"), ("CMUP de 15,50 €", "Faux"), ("150 cartons après la livraison", "Juste"), ("Sortie de 1\u202f085,00 €", "Faux")], J,
               A_COUT + " " + A_CMUP, ["100 − 40 = 60 cartons et 60 + 90 = 150 cartons : les quantités sont justes.", "Le coût d'achat oublie le transport, le CMUP oublie les quantités : la valeur de la sortie est donc fausse aussi."], S_FICHE, True),
         P("CMUP", "La correction", "Refais les calculs.", ["Étape", "Résultat"], [["Transport par carton", L(1, "t")], ["Coût d'achat unitaire", L(17, "c", cste=16, t=1)], ["Valeur du stock avant la livraison", L(900, "a")], ["Valeur de la livraison", L(1530, "b", c=90)], ["CMUP", L(16.2, "m", a=1 / 150, b=1 / 150)],
                                                                                 ["Valeur de la sortie du 18 juin", L(1134, "s", m=70)], ["Valeur du stock final (80 cartons)", L(1296, m=80)]], A_CMUP,
           ["Transport : 90 ÷ 90 = 1,00 € ; coût d'achat : 16,00 + 1,00 = 17,00 €.", "60 × 15,00 = 900,00 € ; 90 × 17,00 = 1 530,00 €.", "CMUP : (900,00 + 1 530,00) ÷ 150 = 16,20 €.", "Sortie : 70 × 16,20 = 1 134,00 € ; stock final : 80 × 16,20 = 1 296,00 €."], S_CMUP),
         choix("Expliquer une erreur", "Expliquer à Karim", "Quelle est la cause de chaque erreur ?", ["Erreur", "Cause"], [("Coût d'achat de 16,00 €", "Il a oublié les frais de transport"), ("CMUP de 15,50 €", "Il a fait une moyenne simple, sans les quantités")],
               ["Il a oublié les frais de transport", "Il a fait une moyenne simple, sans les quantités", "Il a utilisé la méthode PEPS", "Il a ajouté la TVA"], "Compare chaque calcul de Karim avec le tien.",
               ["Une entrée se note à son coût d'achat : prix net + frais d'achat.", "« Pondéré » : 60 cartons à 15,00 € et 90 à 17,00 € n'ont pas le même poids."], S_COUT)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
