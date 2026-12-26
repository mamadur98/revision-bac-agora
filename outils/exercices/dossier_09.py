"""Dossier 9 · Suivre les mouvements de trésorerie : 10 exercices à compléter.
Règles : cours D9. Entreprises, opérations et montants inventés."""
from commun import *

COMPETENCE = "2.2.3"
S_VOCA = "D9 · Fiche élève, partie 1 « Le vocabulaire »"
S_REGLE = "D9 · Fiche élève, partie 2 « La règle du débit et du crédit »"
S_METH = "D9 · Fiche élève, partie 3 « La méthode en 5 étapes »"
S_TROIS = "D9 · Fiche élève, partie 4 « Trois règles à connaître »"
S_EX = "D9 · Fiche élève, partie 5 « L'exemple résolu »"
S_PIEGES = "D9 · Fiche élève, partie 6 « Les pièges à éviter »"
B, K, CLI, FRS, VTE, SUB, ACH, POSTE, ASS = "512 Banque", "530 Caisse", "411 Clients", "401 Fournisseurs", "701 Ventes", "741 Subventions d'exploitation", "606 Achats non stockés", "626 Frais postaux", "616 Primes d'assurance"
CPT = sorted([B, K, CLI, FRS, VTE, SUB, ACH, POSTE])
CPTA = sorted(CPT + [ASS])
ED = ["Encaissement", "Décaissement"]
JR = ["BQ (banque)", "CA (caisse)"]
A_REGLE = "Encaissement : la trésorerie (512 ou 530) est au débit. Décaissement : la trésorerie est au crédit."
A_SOLDE = "Nouveau solde = solde précédent + entrée − sortie."
A_ECART = "Écart de caisse = compté − théorique. Négatif : il manque de l'argent."


def billets(titre, comptage, p="b", notion="Billetage"):
    """comptage = [(valeur, nombre)]"""
    t = sum(v * n for v, n in comptage)
    return P(notion, titre, "Calcule chaque ligne, puis le total de la caisse.", ["Billet ou pièce", "Nombre", "Montant (€)"], [[EI(v), str(n), L(v * n, f"{p}{i}")] for i, (v, n) in enumerate(comptage)] + [["Total compté", "", L(t, p, **{f"{p}{i}": 1 for i in range(len(comptage))})]],
             "Montant = valeur × nombre.", [f"{I(v)} × {n} = {I(v*n)}." for v, n in comptage] + [f"Total : {somme(comptage[0][0]*comptage[0][1], [v*n for v, n in comptage[1:]])}"], S_VOCA), t


def brouillard(titre, depart, ops, p="s", consigne="Place chaque montant en entrée ou en sortie, puis calcule le solde. Laisse vide la case inutile."):
    """ops = [(date, libellé, montant signé)]"""
    lg, s, ex_ = [["", "Fonds de caisse", "", "", M(depart)]], depart, []
    for i, (d, t, m) in enumerate(ops):
        av, s = s, round(s + m, 2)
        c = L(abs(m), f"{p}m{i}")
        sg = {f"{p}m{i}": 1 if m > 0 else -1}
        lg.append([d, t, c if m > 0 else N(None), c if m < 0 else N(None), L(s, f"{p}{i}", 0 if i else depart, **(({f"{p}{i-1}": 1} if i else {}) | sg))])
        ex_.append(f"{t} : {somme(av, [m])}")
    return P("Brouillard de caisse", titre, consigne, ["Date", "Libellé", "Entrée", "Sortie", "Solde"], lg, A_SOLDE, ex_, S_EX), s


def ex1():
    o = [("Un client paie par virement", ED[0], JR[0]), ("Achat de timbres en espèces", ED[1], JR[1]), ("Vente en boutique payée en espèces", ED[0], JR[1]), ("Virement à un fournisseur", ED[1], JR[0]), ("La Région verse une subvention par virement", ED[0], JR[0]), ("Achat de piles en espèces", ED[1], JR[1])]
    return EX(1, "Banque ou caisse ?", "opale", "Le PGI a deux journaux de trésorerie. Pour chaque pièce justificative, tu choisis le bon.", [],
        [choix("Classer un mouvement", "Le classement", "L'argent entre-t-il ou sort-il ? Quel journal ouvres-tu ?", ["Opération", "Mouvement", "Journal"], o, [ED, JR], "Virement : banque. Espèces : caisse. L'argent entre : encaissement. L'argent sort : décaissement.", ["Virements : journal BQ. Espèces : journal CA.", "Une subvention est de l'argent qui entre : c'est un encaissement."], S_METH, True),
         vf("Vocabulaire", [("La trésorerie, c'est l'argent en banque et en caisse.", 1), ("On peut saisir une opération sans pièce justificative.", 0), ("Le brouillard de caisse suit les virements.", 0)], "Relis le vocabulaire.", ["Pas d'écriture sans pièce justificative.", "Le brouillard de caisse suit les entrées et les sorties d'espèces."], S_VOCA)])


def ex2():
    return EX(1, "Choisir les comptes", "lacombe", "Tu prépares les écritures de la semaine. Chaque opération touche deux comptes : la trésorerie et un autre.",
        [tab("Les opérations", ["Opération", "Paiement", "Montant"], [["Le client Épicerie Pasteur paie sa facture", "Virement", E(1896)], ["Ventes de la boutique", "Espèces", E(224)], ["Nous payons Farines de Beauce", "Virement", E(2412)], ["Achat de timbres", "Espèces", E(24)], ["Subvention de la Région", "Virement", E(3000)]], True)],
        [DC("Choisir les comptes", "Les écritures", "Choisis le compte débité et le compte crédité, puis écris le montant.", [("Paiement d'Épicerie Pasteur", B, CLI, 1896), ("Ventes de la boutique", K, VTE, 224), ("Paiement de Farines de Beauce", FRS, B, 2412), ("Timbres", POSTE, K, 24), ("Subvention de la Région", B, SUB, 3000)], CPT, A_REGLE,
            ["Encaissements : 512 ou 530 au débit.", "Décaissements : 512 ou 530 au crédit.", "Une subvention n'est pas une vente : compte 741."], S_REGLE)])


def ex3():
    b, t = billets("Le comptage", [(50, 4), (20, 9), (10, 7), (5, 6), (2, 14), (1, 12), (.5, 9)])
    return EX(1, "Compter la caisse", "maelle", "La boutique ferme. Tu comptes les billets et les pièces, puis tu compares avec le brouillard de caisse.", [chp("Le brouillard de caisse", ["Solde théorique", E(t)])],
        [b, P("Contrôle de caisse", "Le contrôle", "Compare avec le solde théorique.", ["Question", "Réponse"], [["Écart de caisse (€)", L(0, b=1, cste=-t)], ["La caisse est-elle juste ?", C("Oui", OUI_NON, True)]], A_ECART, [f"{M(t)} − {M(t)} = 0,00 €."], S_VOCA, True),
         vf("Billetage", [("Le billetage est le comptage des billets et des pièces.", 1), ("Le solde théorique est ce que la caisse devrait contenir.", 1), ("Un écart négatif signifie qu'il y a trop d'argent.", 0)], A_ECART, ["Écart négatif : on a compté moins que prévu, il manque de l'argent."], S_VOCA)])


def ex4():
    o = [("05/04", "B1", "Virement reçu du client Mobilier Conseil", "E", CLI, 2760), ("06/04", "B2", "Virement au fournisseur Bois des Vosges", "D", FRS, 1482.6), ("08/04", "B3", "Subvention du département, reçue par virement", "E", SUB, 1500), ("09/04", "B4", "Virement au fournisseur Vernis Pro", "D", FRS, 396)]
    lg = []
    for d, p, t, s, c, m in o:
        a, z = (B, c) if s == "E" else (c, B)
        lg += [[f"{d} · {p} · débit", C(a, CPT, True), L(m), N(None)], [f"{d} · {p} · crédit", C(z, CPT, True), N(None), L(m)]]
    ent, sor = 4260, 1878.6
    return EX(2, "Tenir le journal de banque", "morvan", "Tu saisis dans le PGI les quatre opérations de banque de la semaine.", [tab("Les pièces justificatives", ["Date", "Pièce", "Opération", "Montant"], [[d, p, t, E(m)] for d, p, t, s, c, m in o], True)],
        [P("Journal de banque", "Le journal BQ", "Pour chaque pièce, la première ligne est le compte débité et la seconde le compte crédité. Laisse vide la case inutile.", ["Date et pièce", "Compte", "Débit", "Crédit"], lg, A_REGLE, ["B1 et B3 : l'argent entre, 512 au débit.", "B2 et B4 : l'argent sort, 512 au crédit et 401 au débit."], S_EX, True),
         P("Suivre le solde", "Le solde de la banque", "Le compte 512 avait un solde débiteur de 5 320,00 € le lundi matin.", ["Calcul", "Montant (€)"], [["Total des encaissements", L(ent, "e")], ["Total des décaissements", L(sor, "tdec")], ["Solde du compte 512 le vendredi", L(5320 + ent - sor, cste=5320, e=1, tdec=-1)]], "Solde = départ + encaissements − décaissements.",
           ["2 760,00 + 1 500,00 = 4 260,00 €.", "1 482,60 + 396,00 = 1 878,60 €.", somme(5320, [ent, -sor])], S_METH)])


def ex5():
    o = [("07/06", "Ventes de la boutique (ticket Z n° 14)", 134), ("08/06", "Timbres", -18.4), ("09/06", "Ventes de la boutique (ticket Z n° 15)", 276.4), ("10/06", "Ramettes de papier", -21.6), ("11/06", "Ventes de la boutique (ticket Z n° 16)", 208.6)]
    b, s = brouillard("Le brouillard de caisse", 180, o)
    return EX(2, "Tenir le brouillard de caisse", "azur", "Les tickets de la semaine sont dans une enveloppe. Le lundi 7 juin au matin, il y a 180,00 € dans la caisse.", [lst("Les tickets", *[f"{d} · {t} : {E(abs(m))}" for d, t, m in o])],
        [b, DC("Choisir les comptes", "Trois écritures", "Enregistre ces opérations dans le journal CA.", [("Ventes du 7 juin", K, VTE, 134), ("Timbres", POSTE, K, 18.4), ("Ramettes de papier", ACH, K, 21.6)], CPT, A_REGLE, ["Ventes : la caisse augmente, 530 au débit.", "Timbres : 626. Papier : 606. La caisse diminue, 530 au crédit."], S_REGLE)])


def ex6():
    b, t = billets("Le comptage", [(50, 3), (20, 11), (10, 8), (5, 5), (2, 16), (1, 9), (.2, 12)])
    theo = 533.4
    e = round(t - theo, 2)
    return EX(2, "Un écart de caisse", "arlequin", "Vendredi soir, le brouillard de caisse affiche un solde de 533,40 €. Tu fais le billetage.", [lst("Trouvé dans la poche du tablier, le lendemain", "Ticket de caisse d'un magasin : aiguilles et fil, payés en espèces le vendredi, 15,00 €.")],
        [b, P("Écart de caisse", "L'écart", "Calcule et explique l'écart.", ["Question", "Réponse"], [["Écart de caisse, avec son signe (€)", L(e, "e", b=1, cste=-theo)], ["Que signifie-t-il ?", C("Il manque de l'argent", ["Il manque de l'argent", "Il y a trop d'argent", "La caisse est juste"])], ["Cause de l'écart", C("Un ticket de dépense oublié", ["Un ticket de dépense oublié", "Une vente non enregistrée", "Une erreur de la banque"])], ["Solde théorique après correction (€)", L(theo - 15)]], A_ECART,
           [f"{M(t)} − {M(theo)} = {M(e)} €.", "Le ticket de 15,00 € n'était pas dans le brouillard.", somme(theo, [-15]) + " : c'est le montant compté."], S_EX, True),
         DC("Régulariser", "L'écriture oubliée", "Enregistre le ticket retrouvé.", [("Aiguilles et fil", ACH, K, 15)], CPT, A_REGLE, ["606 au débit, 530 au crédit."], S_REGLE),
         choix("Réagir à un écart", "Les bons réflexes", "Est-ce une bonne réaction ?", ["Réaction", "Bonne ?"], [("Mettre 15 € de sa poche dans la caisse", "Non"), ("Chercher la pièce oubliée", "Oui"), ("Prévenir la responsable", "Oui"), ("Changer le montant compté", "Non")], OUI_NON, "On ne comble jamais un écart avec son argent.", ["On cherche la pièce, puis on prévient."], S_PIEGES, True)])


def ex7():
    R = ["J'accepte", "Je refuse"]
    s = [("Un hôtel veut payer 1 200 € en espèces.", R[1], "Maximum 1 000 € en espèces"), ("Un garage veut payer 640 € en espèces.", R[0], "Montant autorisé"), ("Un collègue demande 30 € sans ticket.", R[1], "Pas de sortie sans pièce"), ("On te demande de jeter les tickets de 2024.", R[1], "Pièces gardées 10 ans"), ("La caisse a 45 € et on veut payer 60 € d'achats.", R[1], "Caisse jamais créditrice")]
    M_ = ["Montant autorisé", "Maximum 1 000 € en espèces", "Pas de sortie sans pièce", "Pièces gardées 10 ans", "Caisse jamais créditrice"]
    return EX(2, "Accepter ou refuser ?", "graphea", "Nous sommes en juin 2027. Tu tiens la caisse de l'accueil : cinq demandes arrivent, et tu réponds avec la bonne règle. Tous les clients cités sont des professionnels.", [],
        [choix("Règles de caisse", "Les demandes", "Que réponds-tu, et pourquoi ?", ["Demande", "Réponse", "Règle"], s, [R, M_], "1 000 € au maximum en espèces entre professionnels ; pièces gardées 10 ans ; la caisse ne peut pas être « dans le rouge ».", ["1 200 € dépasse 1 000 € : on propose un virement ou un chèque.", "Les tickets de 2024 se gardent jusqu'en 2034.", "Avec 45 €, on ne peut pas sortir 60 €."], S_TROIS, True),
         P("Règles de caisse", "Calculs utiles", "Complète.", ["Question", "Réponse"], [["Année jusqu'à laquelle on garde une pièce de 2027", X("2037")], ["Montant maximum en espèces entre professionnels (€)", N(1000)], ["Caisse : 45 €. Il faut payer 60 €. Combien manque-t-il ? (€)", N(15)]], "10 ans après 2027.", ["2027 + 10 = 2037.", "60 − 45 = 15 €."], S_TROIS),
         P("Règles de caisse", "La réponse à l'hôtel", "Complète ton message.", ["Phrase", "À compléter"], [["Nous ne pouvons pas accepter ce paiement en…", C("espèces", ["espèces", "virement", "chèque"])], ["La loi fixe un maximum de… entre professionnels.", C("1 000 €", ["1 000 €", "1 200 €", "3 000 €"], True)], ["Vous pouvez payer par…", C("virement ou chèque", ["virement ou chèque", "billets de 500 €", "deux paiements en espèces"])]], "Explique la règle, puis propose une solution.", ["On refuse poliment et on propose un autre moyen de paiement."], S_PIEGES, True)])


def ex8():
    bo = [("13/09", "Virement reçu du Comité Solveo", 5040, CLI), ("14/09", "Virement à Cacao des Îles", -3216, FRS), ("16/09", "Subvention de la Région", 4000, SUB), ("17/09", "Prélèvement de l'assurance", -214.5, ASS)]
    co = [("13/09", "Ventes, ticket Z n° 88", 482.5), ("15/09", "Timbres", -27.6), ("16/09", "Ventes, ticket Z n° 89", 338.9), ("17/09", "Rubans", -34)]
    dep = 2874.3
    fin = dep + sum(x[2] for x in bo)
    b, s = brouillard("Le brouillard de caisse", 300, co)
    return EX(3, "Une semaine de trésorerie", ("Confiserie Bellevue", "confiserie artisanale", "à la Confiserie Bellevue"), "Tu gères seul(e) la trésorerie de la semaine du 13 au 17 septembre 2027 : la banque, la caisse, puis le bilan pour la gérante.",
        [tab("En banque", ["Date", "Opération", "Montant"], [[d, t, E(abs(m))] for d, t, m, _ in bo], True), tab("En espèces", ["Date", "Opération", "Montant"], [[d, t, E(abs(m))] for d, t, m in co], True), chp("Lundi matin", ["Compte 512, solde débiteur", E(dep)], ["Fonds de caisse", E(300)], ["Caisse comptée vendredi soir", E(s)])],
        [DC("Journal de banque", "Le journal de banque", "Enregistre les quatre opérations de banque.", [(t, *((B, c) if m > 0 else (c, B)), abs(m)) for _, t, m, c in bo], CPTA, A_REGLE, ["Client : 411. Fournisseur : 401. Subvention : 741. Assurance : 616."], S_EX),
         b, P("Trésorerie", "Le bilan de la semaine", "Calcule pour la gérante.", ["Question", "Réponse"], [["Solde de la banque vendredi (€)", L(fin, "q")], ["Écart de caisse (€)", L(0)], ["Trésorerie totale vendredi (€)", L(fin + s, q=1, s3=1)]], "Trésorerie = banque + caisse.", [somme(dep, [x[2] for x in bo]), f"Caisse : {M(s)} comptés, {M(s)} attendus, aucun écart.", somme(fin, [s])], S_VOCA, True)])


def ex9():
    o = [("01/03", "Ventes, ticket Z n° 40", 390), ("02/03", "Produits d'entretien", -15.4), ("03/03", "Ventes, ticket Z n° 41", 145.5), ("04/03", "Timbres", -13.9), ("05/03", "Ventes, ticket Z n° 42", 212)]
    b, s = brouillard("Le brouillard de départ", 250, o)
    c, t = billets("Le billetage du vendredi", [(50, 8), (20, 18), (10, 14), (5, 7), (2, 9), (1, 3), (.1, 3)], "k")
    e = round(t - s, 2)
    assert e == -11.9, (t, s, e)
    return EX(3, "Le ticket oublié", ("Vélos du Canal", "atelier de vélos", "à l'atelier Vélos du Canal"), "Vendredi 5 mars, la caisse ne tombe pas juste. Tu reprends tout le travail depuis lundi.", [lst("Les tickets de l'enveloppe", *[f"{d} · {x} : {E(abs(m))}" for d, x, m in o]), chp("Lundi matin", ["Fonds de caisse", E(250)]), lst("Les trois papiers retrouvés sous le comptoir", "Ticket du 4 mars : piles payées en espèces, 11,90 €.", "Facture de Pneus Vallée, 119,00 €, payée par virement.", "Ticket du 26 février : café payé en espèces, 11,90 €, déjà dans le brouillard de février.")],
        [b, c, P("Écart de caisse", "L'enquête", "Trouve l'origine de l'écart.", ["Question", "Réponse"], [["Écart de caisse, avec son signe (€)", {**L(e), "lin": [[1, "k"], [-1, "s4"]]}], ["Le papier qui explique l'écart", C("Le ticket des piles", ["Le ticket des piles", "La facture de Pneus Vallée", "Le ticket du café"])], ["Pourquoi pas la facture de Pneus Vallée ?", C("Elle est payée par virement", ["Elle est payée par virement", "Elle est trop ancienne", "Elle n'est pas signée"])], ["Pourquoi pas le ticket du café ?", C("Il est déjà enregistré", ["Il est déjà enregistré", "Il est payé par chèque", "Son montant est différent"])]], A_ECART,
             [f"{M(t)} − {M(s)} = {M(e)} €.", "Le ticket des piles est daté de la semaine et n'est pas dans le brouillard."], S_EX, True),
         P("Régulariser", "La correction", "Corrige la caisse.", ["Question", "Réponse"], [["Compte débité", C(ACH, CPT, True)], ["Compte crédité", C(K, CPT, True)], ["Montant (€)", L(11.9)], ["Solde théorique corrigé (€)", L(t)]], A_REGLE, [somme(s, [-11.9]) + " : la caisse est juste."], S_REGLE, True)])


def ex10():
    J = ["Juste", "Débit et crédit inversés", "Mauvais compte", "Mauvais journal"]
    o = [("1", "BQ", "Virement reçu d'un client, 1 356,00", B, CLI, J[0]), ("2", "BQ", "Virement à un fournisseur, 1 140,00", B, FRS, J[1]), ("3", "BQ", "Subvention de la Région, 1 200,00", B, VTE, J[2]), ("4", "BQ", "Timbres payés en espèces, 19,90", POSTE, K, J[3]), ("5", "CA", "Ventes en espèces, 208,60", K, VTE, J[0])]
    return EX(3, "Contrôler les saisies d'un collègue", ("Menuiserie Tessier", "menuiserie", "à la Menuiserie Tessier"), "Avant la clôture du mois, tu contrôles cinq écritures saisies par Lucas dans le PGI.", [tab("Les écritures de Lucas", ["N°", "Journal", "Opération", "Compte débité", "Compte crédité"], [x[:5] for x in o], True)],
        [choix("Contrôler une saisie", "Le contrôle", "Trouve l'erreur de chaque écriture.", ["Écriture", "Ton avis"], [(f"N° {x[0]}", x[5]) for x in o], J, A_REGLE + " Espèces : journal CA.", ["N° 2 : l'argent sort, 512 doit être au crédit.", "N° 3 : une subvention va au compte 741, pas en ventes.", "N° 4 : un paiement en espèces se saisit dans le journal CA."], S_PIEGES, True),
         P("Corriger", "Les écritures corrigées", "Passe les bonnes écritures.", ["Écriture", "Journal", "Compte débité", "Compte crédité"], [["N° 2", C("BQ", ["BQ", "CA"], True), C(FRS, CPT, True), C(B, CPT, True)], ["N° 3", C("BQ", ["BQ", "CA"], True), C(B, CPT, True), C(SUB, CPT, True)], ["N° 4", C("CA", ["BQ", "CA"], True), C(POSTE, CPT, True), C(K, CPT, True)]], A_REGLE, ["N° 2 : 401 au débit, 512 au crédit.", "N° 3 : 512 au débit, 741 au crédit.", "N° 4 : 626 au débit, 530 au crédit, dans le journal CA."], S_REGLE, True),
         P("Mesurer l'erreur", "L'effet sur la banque", "Avant ces écritures, le solde débiteur du compte 512 était de 2 600,00 €.", ["Calcul", "Montant (€)"], [["Solde du 512 avec les écritures fausses de Lucas", L(2600 + 1356 + 1140 + 1200)], ["Solde du 512 corrigé", L(2600 + 1356 - 1140 + 1200)]], "Débit du 512 : +. Crédit du 512 : −.", [somme(2600, [1356, 1140, 1200]), somme(2600, [1356, -1140, 1200]), "Les timbres et les ventes en espèces ne touchent pas la banque."], S_REGLE)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
