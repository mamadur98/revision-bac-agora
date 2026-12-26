"""Dossier 10 · Préparer la déclaration de TVA (réel normal) : 10 exercices à compléter.
Règles : cours D10. Entreprises, factures et montants inventés."""
from commun import *

COMPETENCE = "2.2.4"
S_VOCA = "D10 · Fiche élève, partie 1 « Le vocabulaire »"
S_CALC = "D10 · Fiche élève, partie 2 « Les calculs »"
S_METH = "D10 · Fiche élève, partie 3 « La méthode en 5 étapes »"
S_EX = "D10 · Fiche élève, partie 4 « L'exemple résolu »"
S_REGLES = "D10 · Fiche élève, partie 5 « Les règles à connaître »"
S_PIEGES = "D10 · Fiche élève, partie 6 « Les pièges à éviter »"
COLL, IMMO, ABS_, REP, DEC = "44571 TVA collectée", "44562 TVA déductible sur immobilisations", "44566 TVA déductible sur autres biens et services", "44567 Crédit de TVA à reporter", "44551 TVA à décaisser"
CPT = [DEC, IMMO, ABS_, REP, COLL]
L19, L20, ND, SANS = "Ligne 19 (immobilisations)", "Ligne 20 (autres biens et services)", "TVA non déductible", "Pas de TVA"
CL = [L19, L20, ND, SANS]
A_CALC = "Du HT : TVA = HT × taux. Du TTC à 20 % : HT = TTC ÷ 1,20, puis TVA = TTC − HT."
A_CL = "Machines, ordinateurs : ligne 19. Marchandises, fournitures, énergie : ligne 20. Voiture de tourisme : TVA non déductible. Frais bancaires : pas de TVA."
A_CA3 = "Ligne 23 = lignes 19 + 20 + 22. Puis ligne 16 − ligne 23 : positif, c'est la TVA nette due ; négatif, c'est un crédit de TVA."
A_LIQ = "TVA collectée au débit ; TVA déductible et crédit reporté au crédit ; la TVA à décaisser équilibre l'écriture."


def tva(ht, taux=20):
    return round(ht * taux / 100, 2)


def ca3(titre, coll, immo, abs_, rep, p="", liens=None, consigne="Complète la CA3 simplifiée. Écris 0 si une ligne est vide."):
    """liens : {ligne: {clé: coef}} pour accepter une erreur faite dans la partie précédente."""
    li = liens or {}
    tot = round(immo + abs_ + rep, 2)
    net = round(coll - tot, 2)
    def cel(v, n):
        return L(v, p + n, **li.get(n, {}))
    lg = [["16", "TVA collectée", cel(coll, "l16")], ["19", "TVA déductible sur immobilisations", cel(immo, "l19")], ["20", "TVA déductible sur autres biens et services", cel(abs_, "l20")], ["22", "Report du crédit précédent", cel(rep, "l22")],
          ["23", "Total de la TVA déductible", L(tot, p + "l23", **{p + "l19": 1, p + "l20": 1, p + "l22": 1})]]
    if net >= 0:
        lg += [["", "TVA nette due", L(net, p + "due", **{p + "l16": 1, p + "l23": -1})], ["", "Crédit de TVA", N(0)]]
    else:
        lg += [["", "TVA nette due", N(0)], ["", "Crédit de TVA", L(-net, p + "cre", **{p + "l16": -1, p + "l23": 1})]]
    ex_ = [f"Ligne 23 : {somme(immo, [abs_] + ([rep] if rep else []))}",
           f"{M(coll)} − {M(tot)} = {E(net)}" + (" : TVA nette due." if net >= 0 else " : résultat négatif, c'est un crédit de TVA.")]
    return P("Préparer la CA3", titre, consigne, ["Ligne", "Libellé", "Montant (€)"], lg, A_CA3, ex_, S_EX)


def liquidation(titre, consigne, coll, immo, abs_, rep, p=""):
    tot = round(immo + abs_ + rep, 2)
    net = round(coll - tot, 2)
    lg = [("TVA des ventes", COLL, coll, None), ("TVA des marchandises et services", ABS_, None, abs_)]
    if immo:
        lg.append(("TVA des immobilisations", IMMO, None, immo))
    if rep:
        lg.append(("Crédit du mois précédent", REP, None, rep))
    lg.append(("TVA à payer", DEC, None, net) if net >= 0 else ("Crédit à reporter", REP, -net, None))
    return ECR("Liquidation de la TVA", titre, consigne, lg, CPT, A_LIQ + ("" if net >= 0 else " Ici, le résultat est un crédit de TVA : il se met au débit du 44567."),
               [f"Débits et crédits sont égaux : {E(max(coll, tot))} de chaque côté."], S_EX)


def ex1():
    return EX(1, "Calculer HT, TVA et TTC", "barnier", "Tu prépares les chiffres du mois. Certaines factures donnent le montant HT, d'autres le TTC.", [],
        [P("Calculer la TVA", "Les calculs", "Complète chaque ligne.", ["Article", "Taux", "HT (€)", "TVA (€)", "TTC (€)"],
           [["Casques", "20 %", "480,00", L(96, "a"), L(576, None, 480, a=1)], ["Vélo électrique", "20 %", L(1450, "b"), L(290, None, 1740, b=-1), "1 740,00"], ["Livres sur le vélo", "5,5 %", "200,00", L(11, "c"), L(211, None, 200, c=1)], ["Pompes", "20 %", L(83, "e"), L(16.6, None, 99.6, e=-1), "99,60"]], A_CALC,
           ["Casques : 480,00 × 20 ÷ 100 = 96,00 € ; 480,00 + 96,00 = 576,00 €.", "Vélo : 1 740,00 ÷ 1,20 = 1 450,00 € ; 1 740,00 − 1 450,00 = 290,00 €.", "Livres : 200,00 × 5,5 ÷ 100 = 11,00 €.", "Pompes : 99,60 ÷ 1,20 = 83,00 € ; 99,60 − 83,00 = 16,60 €."], S_CALC),
         vf("Pièges", [("Pour trouver la TVA, on multiplie le TTC par 20 %.", 0), ("TTC = HT + TVA.", 1), ("La TVA collectée est la TVA facturée aux clients.", 1), ("L'entreprise garde la TVA collectée.", 0)], A_CALC, ["20 % se calcule sur le HT, jamais sur le TTC.", "L'entreprise collecte la TVA pour l'État."], S_PIEGES)])


def ex2():
    o = [("Ballons pour la revente", L20), ("Machine à corder les raquettes", L19), ("Voiture de tourisme du gérant", ND), ("Frais de tenue de compte", SANS), ("Ordinateur de la caisse", L19), ("Électricité du magasin", L20), ("Ramettes de papier", L20)]
    return EX(1, "Classer la TVA des achats", "sport", "Avant de remplir la CA3, tu classes les factures d'achat du mois.", [],
        [choix("Classer la TVA", "La bonne ligne", "Où va la TVA de chaque dépense ?", ["Dépense", "Classement"], o, CL, A_CL, ["Une machine et un ordinateur servent plusieurs années : immobilisations.", "La TVA d'une voiture de tourisme n'est pas déductible.", "Il n'y a pas de TVA sur les frais bancaires."], S_PIEGES, True),
         choix("Vocabulaire", "Les mots de la CA3", "Choisis le terme qui correspond.", ["Définition", "Terme"], [("TVA collectée − TVA déductible, quand c'est positif", "TVA nette due"), ("TVA déductible plus grande que la TVA collectée", "Crédit de TVA"), ("TVA payée aux fournisseurs, que l'on récupère", "TVA déductible"), ("Déclaration de TVA du réel normal", "CA3")], ["TVA nette due", "Crédit de TVA", "TVA déductible", "CA3"], "Positif : on paie. Négatif : on reporte.", ["Le crédit de TVA se reporte sur la déclaration suivante."], S_VOCA)])


def ex3():
    return EX(1, "Remplir une CA3 simple", "opale", "Les montants de TVA de mai 2027 sont déjà calculés. Tu les places au bon endroit dans la déclaration.", [chp("Les chiffres de mai 2027", ["TVA facturée aux clients", E(8400)], ["TVA sur une serre et un ordinateur", E(600)], ["TVA sur les marchandises et l'électricité", E(3950)], ["Crédit de TVA d'avril", "Aucun"])],
        [ca3("La CA3 de mai", 8400, 600, 3950, 0),
         P("Déposer la CA3", "Les délais", "Réponds.", ["Question", "Réponse"], [["Mois où l'on dépose la CA3 de mai", C("Juin", ["Mai", "Juin", "Juillet"], True)], ["Entre quels jours du mois ?", C("Entre le 15 et le 24", ["Entre le 1er et le 5", "Entre le 15 et le 24", "Le dernier jour"], True)], ["Comment ?", C("En ligne", ["En ligne", "Par courrier", "Au guichet"])]], "CA3 : chaque mois, en ligne, le mois suivant.", ["La TVA de mai se déclare et se paie en juin, entre le 15 et le 24."], S_REGLES)])


def ex4():
    return EX(2, "Calculer la TVA du mois", "lumen", "La papeterie vend des fournitures (TVA à 20 %) et des livres (TVA à 5,5 %). Tu calcules la TVA de septembre 2027 à partir des montants HT.",
        [tab("Ventes et achats de septembre", ["Opération", "Taux", "Montant HT"], [["Ventes de fournitures", "20 %", E(24600)], ["Ventes de livres", "5,5 %", E(3000)], ["Achats de fournitures", "20 %", E(11200)], ["Achats de livres", "5,5 %", E(2000)], ["Achat d'un ordinateur", "20 %", E(1500)]])],
        [P("Calculer la TVA", "La TVA de chaque opération", "Calcule la TVA.", ["Opération", "TVA (€)"], [["Ventes de fournitures", L(4920, "v1")], ["Ventes de livres", L(165, "v2")], ["Achats de fournitures", L(2240, "a1")], ["Achats de livres", L(110, "a2")], ["Ordinateur", L(300, "a3")]], "TVA = HT × taux.",
           ["24 600,00 × 20 ÷ 100 = 4 920,00 €.", "3 000,00 × 5,5 ÷ 100 = 165,00 €.", "11 200,00 × 20 ÷ 100 = 2 240,00 €.", "2 000,00 × 5,5 ÷ 100 = 110,00 €.", "1 500,00 × 20 ÷ 100 = 300,00 €."], S_CALC),
         ca3("La CA3 de septembre", 5085, 300, 2350, 0, "", {"l16": {"v1": 1, "v2": 1}, "l19": {"a3": 1}, "l20": {"a1": 1, "a2": 1}})])


def ex5():
    return EX(2, "Reporter un crédit de TVA", "morvan", "En février, l'ébénisterie avait un crédit de TVA de 460,00 €. Tu prépares la CA3 de mars 2027 : tous les montants sont HT, à 20 %.",
        [tab("Le mois de mars", ["Opération", "Montant HT"], [["Ventes de meubles", E(38500)], ["Achats de bois et de vernis", E(14200)], ["Achat d'une scie électrique", E(5500)]])],
        [ca3("La CA3 de mars", tva(38500), tva(5500), tva(14200), 460),
         P("Crédit de TVA", "Le rôle du crédit", "Réponds.", ["Question", "Réponse"], [["Ligne du crédit de février", C("Ligne 22", ["Ligne 16", "Ligne 19", "Ligne 20", "Ligne 22"], True)], ["TVA à payer si on oublie ce crédit (€)", L(3760)], ["Le crédit de février fait-il baisser le montant à payer ?", C("Oui", OUI_NON, True)]], "Sans le crédit, la ligne 23 est plus petite.", ["7 700,00 − 3 940,00 = 3 760,00 €.", "3 760,00 − 3 300,00 = 460,00 € payés en trop si on oublie le report."], S_PIEGES, True)])


def ex6():
    return EX(2, "Un résultat négatif", "azur", "En janvier 2027, la savonnerie a acheté une nouvelle cuve. Les montants sont HT, à 20 %.",
        [tab("Le mois de janvier", ["Opération", "Montant HT"], [["Ventes de savons", E(9600)], ["Achats d'huiles et de flacons", E(7400)], ["Achat de la cuve", E(6000)]]), chp("Déclaration de décembre", ["Crédit de TVA", "Aucun"])],
        [ca3("La CA3 de janvier", tva(9600), tva(6000), tva(7400), 0),
         P("Crédit de TVA", "Que faire du résultat ?", "Réponds à la gérante.", ["Question", "Réponse"], [["Que paie-t-on à l'État pour janvier ? (€)", N(0)], ["Que devient le crédit ?", C("Il est reporté sur la CA3 de février", ["Il est reporté sur la CA3 de février", "Il est perdu", "Il est payé avec un mois de retard"])], ["Sur quelle ligne de la CA3 de février ?", N(22)]], "Un crédit de TVA n'est jamais « à payer ».", ["TVA déductible plus grande que la TVA collectée : rien à payer.", "Le crédit de 760,00 € ira en ligne 22 de la CA3 de février."], S_PIEGES, True)])


def ex7():
    return EX(2, "Enregistrer la liquidation", "arlequin", "Les CA3 d'avril et de juillet sont prêtes. Tu passes l'écriture de liquidation de chaque mois.",
        [tab("Extraits des deux CA3", ["Ligne", "Avril", "Juillet"], [["16 · TVA collectée", E(12480), E(3000)], ["19 · Immobilisations", E(900), E(0)], ["20 · Autres biens et services", E(6215), E(3400)], ["22 · Crédit reporté", E(365), E(0)]])],
        [liquidation("La liquidation d'avril", "Choisis les comptes et place les montants. Laisse vide la case inutile.", 12480, 900, 6215, 365), liquidation("La liquidation de juillet", "Attention : en juillet, le résultat n'est pas à payer.", 3000, 0, 3400, 0)])


def ex8():
    return EX(3, "Une CA3 complète", "montel", "Tu prépares seul(e) la CA3 de juin 2027 à partir des factures. Le taux est de 20 % partout où il y a de la TVA. Attention aux pièges.",
        [tab("Les opérations de juin", ["Opération", "Montant"], [["Total des ventes et réparations", "57 600,00 € TTC"], ["Pièces détachées", "17 400,00 € HT"], ["Pont élévateur", "9 000,00 € HT"], ["Électricité", "1 080,00 € TTC"], ["Voiture de tourisme pour le gérant", "21 600,00 € TTC"], ["Frais bancaires", "45,00 €"]]), chp("CA3 de mai", ["Crédit de TVA à reporter", E(240)])],
        [P("Calculer et classer", "La TVA de chaque opération", "Calcule la TVA, puis classe-la.", ["Opération", "TVA (€)", "Classement"], [["Ventes et réparations", L(9600, "v"), C("Ligne 16 (TVA collectée)", ["Ligne 16 (TVA collectée)"] + CL, True)]] + [[n, L(t, q), C(c, ["Ligne 16 (TVA collectée)"] + CL, True)] for n, t, q, c in (("Pièces détachées", 3480, "a", L20), ("Pont élévateur", 1800, "b", L19), ("Électricité", 180, "c", L20), ("Voiture de tourisme", 3600, "e", ND), ("Frais bancaires", 0, "f", SANS))],
           A_CALC + " " + A_CL, ["57 600,00 ÷ 1,20 = 48 000,00 € ; 57 600,00 − 48 000,00 = 9 600,00 €.", "17 400,00 × 20 ÷ 100 = 3 480,00 €.", "9 000,00 × 20 ÷ 100 = 1 800,00 €.", "1 080,00 ÷ 1,20 = 900,00 € ; 1 080,00 − 900,00 = 180,00 €.", "21 600,00 ÷ 1,20 = 18 000,00 € : la TVA de 3 600,00 € existe, mais on ne peut pas la déduire."], S_PIEGES, True),
         ca3("La CA3 de juin", 9600, 1800, 3660, 240, "", {"l16": {"v": 1}, "l19": {"b": 1}, "l20": {"a": 1, "c": 1}}),
         liquidation("L'écriture de liquidation", "Enregistre la liquidation de juin.", 9600, 1800, 3660, 240)])


def ex9():
    return EX(3, "Deux mois qui s'enchaînent", "graphea", "En mars 2027, l'imprimerie achète une presse. Tu prépares la CA3 de mars, puis celle d'avril. Tous les montants sont HT, à 20 %.",
        [tab("Les deux mois", ["Opération", "Mars", "Avril"], [["Ventes", E(31000), E(43200)], ["Papier et encres", E(14500), E(16550)], ["Presse", E(24000), "—"]]), chp("CA3 de février", ["Crédit de TVA", "Aucun"])],
        [ca3("La CA3 de mars", tva(31000), tva(24000), tva(14500), 0, "m"),
         ca3("La CA3 d'avril", tva(43200), 0, tva(16550), 1500, "a", {"l22": {"mcre": 1}}, "Pense au résultat de mars."),
         P("Expliquer", "La question du gérant", "« Pourquoi ne paie-t-on rien en mars ? »", ["Phrase", "À compléter"], [["La TVA de la presse a rendu la TVA… plus grande que l'autre.", C("déductible", ["déductible", "collectée", "nette due"])], ["En mars, nous avons un…", C("crédit de TVA", ["crédit de TVA", "retard de TVA", "remboursement de facture"])], ["Il a fait baisser le paiement d'avril de (€)", L(1500, mcre=1)]], "Relis les deux résultats.", ["Sans le crédit de mars, avril aurait coûté 1 500,00 € de plus."], S_VOCA, True)])


def ex10():
    J = ["Juste", "TVA non déductible comptée", "TVA mal calculée", "Report oublié"]
    return EX(3, "Trouver trois erreurs", ("Literie du Lac", "magasin de literie", "à la Literie du Lac"), "Camille a préparé la CA3 d'octobre 2027. Trois erreurs s'y cachent. Tu la contrôles avant l'envoi.",
        [tab("Les opérations d'octobre", ["Opération", "Montant"], [["Ventes de matelas", "56 500,00 € HT"], ["Machine d'emballage", "6 000,00 € HT"], ["Voiture de tourisme", "TVA de 3 000,00 €"], ["Marchandises", "21 000,00 € HT"], ["Téléphone et internet", "1 200,00 € TTC"], ["Crédit de TVA de septembre", E(310)]]),
         tab("La CA3 de Camille", ["Ligne", "Son calcul", "Montant"], [["16", "56 500 × 20 %", E(11300)], ["19", "1 200 + 3 000", E(4200)], ["20", "4 200 + (1 200 × 20 %)", E(4440)], ["22", "Rien", E(0)], ["23", "4 200 + 4 440", E(8640)], ["TVA nette due", "11 300 − 8 640", E(2660)]])],
        [choix("Contrôler une CA3", "Le contrôle", "Que penses-tu de chaque ligne ?", ["Ligne", "Ton avis"], [("Ligne 16", J[0]), ("Ligne 19", J[1]), ("Ligne 20", J[2]), ("Ligne 22", J[3])], J, A_CL + " " + A_CALC, ["Ligne 19 : la TVA de la voiture de tourisme ne se déduit pas.", "Ligne 20 : 1 200,00 ÷ 1,20 = 1 000,00 €, donc 200,00 € de TVA, et pas 240,00 €.", "Ligne 22 : le crédit de septembre manque."], S_PIEGES, True),
         ca3("La CA3 corrigée", 11300, 1200, 4400, 310),
         P("Mesurer l'erreur", "La conséquence", "Compare les deux déclarations.", ["Question", "Réponse"], [["Différence entre la bonne TVA et celle de Camille (€)", L(2730, due=1, cste=-2660)], ["Avec la CA3 de Camille, l'entreprise aurait payé…", C("Trop peu", ["Trop peu", "Trop", "Le bon montant"])]], "TVA corrigée − TVA de Camille.", ["5 390,00 − 2 660,00 = 2 730,00 € : l'État aurait reçu trop peu."], S_METH, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
