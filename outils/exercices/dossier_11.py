"""Dossier 11 · Préparer la déclaration de TVA (réel simplifié) : 10 exercices à compléter.
Règles : cours D11. Année 2026, dernière année du régime simplifié. Entreprises et montants inventés."""
from commun import *

COMPETENCE = "2.2.4"
S_VOCA = "D11 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D11 · Fiche élève, partie 2 « La méthode en 5 étapes »"
S_EX = "D11 · Fiche élève, partie 3 « L'exemple résolu »"
S_REGLES = "D11 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D11 · Fiche élève, partie 5 « Les pièges à éviter »"
COLL, IMMO, ABS_, ACPT, DEC, BQ = "44571 TVA collectée", "44562 TVA déductible sur immobilisations", "44566 TVA déductible sur autres biens et services", "44581 Acomptes, régime simplifié", "44551 TVA à décaisser", "512 Banque"
CPT = [DEC, IMMO, ABS_, COLL, ACPT, BQ]
A_AC = "Acompte de juillet : 55 % de la TVA due l'année précédente. Acompte de décembre : 40 %."
A_CA12 = "TVA nette due = TVA collectée − total de la TVA déductible. Solde = TVA nette due − acomptes. Négatif : c'est un excédent."
A_DISP = "Moins de 1 000 € de TVA due l'année précédente : l'entreprise est dispensée d'acomptes."
A_ECR = "Acompte payé : 44581 au débit, 512 au crédit. Solde payé avec la CA12 : 44551 au débit, 512 au crédit."
EXC = ["Solde à payer", "Excédent de versement"]


def acomptes(titre, tva25, p="", notion="Calculer les acomptes"):
    j, d = round(tva25 * .55, 2), round(tva25 * .4, 2)
    return P(notion, titre, "Calcule les acomptes de 2026.", ["Acompte", "Montant (€)"], [["Juillet 2026 (55 %)", L(j, p + "jui")], ["Décembre 2026 (40 %)", L(d, p + "dec")], ["Total des acomptes", L(j + d, p + "act", **{p + "jui": 1, p + "dec": 1})]], A_AC,
             [f"{M(tva25)} × 55 ÷ 100 = {E(j)}", f"{M(tva25)} × 40 ÷ 100 = {E(d)}", somme(j, [d])], S_METH)


def ca12(titre, coll, immo, abs_, ac, liens=None, consigne="Complète la CA12 simplifiée."):
    li = liens or {}
    tot, net = immo + abs_, coll - immo - abs_
    s = net - ac
    lg = [["TVA collectée", L(coll, "coll", **li.get("coll", {}))], ["TVA déductible sur immobilisations", L(immo, "immo", **li.get("immo", {}))], ["TVA déductible sur autres biens et services", L(abs_, "abs", **li.get("abs", {}))],
          ["Total de la TVA déductible", L(tot, "tot", immo=1, abs=1)], ["TVA nette due de l'année", L(net, "net", coll=1, tot=-1)], ["Acomptes versés", L(ac, "ac", **li.get("ac", {}))],
          ["Solde à payer" if s >= 0 else "Excédent de versement", L(abs(s), "solde", net=1 if s >= 0 else -1, ac=-1 if s >= 0 else 1)]]
    return P("Préparer la CA12", titre, consigne, ["Ligne", "Montant (€)"], lg, A_CA12,
             [somme(immo, [abs_]), somme(coll, [-tot]), somme(net, [-ac]) if s >= 0 else f"{M(net)} − {M(ac)} = {M(s)} € : les acomptes dépassent la TVA due."], S_EX)


def ex1():
    m = [("Magasin de Dijon", 8400), ("Magasin de Lyon", 5200), ("Magasin de Nîmes", 10600)]
    lg = [[n, E(t), L(t * .55, f"j{i}"), L(t * .4, f"d{i}"), L(t * .95, **{f"j{i}": 1, f"d{i}": 1})] for i, (n, t) in enumerate(m)]
    return EX(1, "Calculer les acomptes", "sport", "Trois magasins partenaires sont au régime simplifié. Tu calcules leurs acomptes de TVA de 2026.", [],
        [P("Calculer les acomptes", "Les acomptes de 2026", "Complète le tableau.", ["Magasin", "TVA due en 2025", "Juillet, 55 % (€)", "Décembre, 40 % (€)", "Total (€)"], lg, A_AC, [f"{n} : {M(t)} × 55 ÷ 100 = {E(t*.55)} ; {M(t)} × 40 ÷ 100 = {E(t*.4)}" for n, t in m], S_EX, True),
         vf("Acomptes", [("Les acomptes de 2026 se calculent sur la TVA due en 2025.", 1), ("On paie trois acomptes par an.", 0), ("Un acompte est payé avant de connaître la TVA exacte de l'année.", 1)], A_AC, ["Deux acomptes : juillet et décembre.", "La CA12 régularise ensuite."], S_VOCA)])


def ex2():
    R = ["Réel simplifié", "Réel normal"]
    e = [("Café des Arts : ventes 190 000 €, TVA 9 000 €", R[0]), ("Meubles Rivière : ventes 1 100 000 €, TVA 62 000 €", R[1]), ("Bijoux Ondine : ventes 400 000 €, TVA 18 000 €", R[1]), ("Jouets Pirouette : ventes 620 000 €, TVA 14 200 €", R[0])]
    T = ["CA12", "Acompte", "Excédent de versement", "Dispense", "Solde à payer"]
    return EX(1, "Le régime simplifié en 2026", "lumen", "La papeterie est au régime simplifié en 2026. Tu apprends à reconnaître ce régime et ses mots.", [],
        [choix("Reconnaître le régime", "Simplifié ou normal ?", "Quel régime de TVA pour ces entreprises en 2026 ? Montants annuels.", ["Entreprise", "Régime"], e, R, "Simplifié : ventes HT entre 85 000 € et 840 000 €, et moins de 15 000 € de TVA par an. Il faut les deux conditions.", ["Meubles Rivière dépasse 840 000 € de ventes.", "Bijoux Ondine dépasse 15 000 € de TVA."], S_REGLES, True),
         choix("Vocabulaire", "Le vocabulaire", "Choisis le terme qui correspond. Chaque terme sert une seule fois.", ["Définition", "Terme"], [("Déclaration annuelle de TVA", T[0]), ("Somme payée à l'avance", T[1]), ("Acomptes plus élevés que la TVA due", T[2]), ("Pas d'acompte à payer cette année", T[3]), ("TVA nette due − acomptes, quand c'est positif", T[4])], T, "CA12 : une seule déclaration par an.", ["Excédent : on a trop versé. Solde : il reste à payer."], S_VOCA)])


def ex3():
    m = [("Atelier Nacre", 800), ("Encadrements Bret", 1000), ("Lutherie Soubise", 640), ("Poterie Vasseur", 3500)]
    return EX(1, "Dispensé ou non ?", "opale", "L'association des commerçants te demande de vérifier qui doit payer des acomptes de TVA en 2026.", [tab("TVA due en 2025", ["Entreprise", "TVA nette due"], [[n, E(t)] for n, t in m])],
        [P("Dispense d'acomptes", "Les acomptes de chacun", "Écris 0 si l'entreprise est dispensée.", ["Entreprise", "Dispensée ?", "Juillet (€)", "Décembre (€)"], [[n, C("Oui" if t < 1000 else "Non", OUI_NON, True), L(0 if t < 1000 else t * .55), L(0 if t < 1000 else t * .4)] for n, t in m], A_DISP + " " + A_AC,
           ["800,00 € et 640,00 € : moins de 1 000 €, dispense.", "1 000,00 € : ce n'est pas moins de 1 000 €, donc pas de dispense. 1 000,00 × 55 ÷ 100 = 550,00 €.", "3 500,00 × 55 ÷ 100 = 1 925,00 € ; 3 500,00 × 40 ÷ 100 = 1 400,00 €."], S_REGLES, True),
         vf("Dispense d'acomptes", [("Une entreprise dispensée ne paiera jamais de TVA pour 2026.", 0), ("Une entreprise dispensée paie tout avec la CA12.", 1)], A_DISP, ["La dispense porte sur les acomptes, pas sur la TVA elle-même."], S_PIEGES)])


def ex4():
    return EX(2, "Remplir une CA12", "barnier", "L'année 2026 est terminée. Tu prépares la CA12 à partir des totaux du PGI.", [chp("Les totaux de 2026", ["TVA collectée", E(28460)], ["TVA déductible sur immobilisations", E(620)], ["TVA déductible sur autres biens et services", E(17340)]), chp("Rappel", ["TVA nette due en 2025", E(9600)])],
        [acomptes("Les acomptes versés", 9600), ca12("La CA12 de 2026", 28460, 620, 17340, 9120, {"ac": {"act": 1}}),
         P("Déposer la CA12", "Le dépôt", "Réponds.", ["Question", "Réponse"], [["Date limite de la CA12 de 2026", C("4 mai 2027", ["31 décembre 2026", "24 janvier 2027", "4 mai 2027"], True)], ["Comment la dépose-t-on ?", C("En ligne", ["En ligne", "Par courrier", "Par téléphone"])], ["Que paie-t-on ce jour-là ?", C("Le solde", ["Le solde", "La TVA collectée", "Les deux acomptes"])]], "Au plus tard le 2e jour ouvré après le 1er mai.", ["Le samedi 1er mai est férié : 1er jour ouvré, le lundi 3 mai ; 2e jour ouvré, le mardi 4 mai 2027."], S_REGLES)])


def ex5():
    return EX(2, "Enregistrer les acomptes", "azur", "Tu enregistres dans le PGI les paiements de TVA de l'année 2026, puis le solde.", [chp("Les chiffres", ["TVA nette due en 2025", E(7800)], ["TVA nette due en 2026", E(8350)])],
        [acomptes("Les acomptes", 7800),
         DC("Enregistrer les paiements", "Les écritures", "Enregistre chaque paiement par la banque.", [("Acompte de juillet", ACPT, BQ, L(4290, jui=1)), ("Acompte de décembre", ACPT, BQ, L(3120, dec=1)), ("Solde payé avec la CA12", DEC, BQ, L(940, None, 8350, act=-1))], CPT, A_ECR, ["Les acomptes vont au 44581, pas au 44551.", "Solde : 8 350,00 − 7 410,00 = 940,00 €."], S_EX),
         vf("Pièges", [("Le compte 44581 est débité à chaque acompte.", 1), ("On oublie les acomptes quand on calcule le solde.", 0)], A_ECR, ["Le solde tient compte de ce qui est déjà versé."], S_PIEGES)])


def ex6():
    m = [("Boutique A", 9640, 8550), ("Boutique B", 6200, 7125), ("Boutique C", 4880, 4750)]
    lg = [[n, E(a), E(b), L(abs(a - b)), C(EXC[0] if a > b else EXC[1], EXC, True)] for n, a, b in m]
    return EX(2, "Solde ou excédent ?", "arlequin", "Trois boutiques du groupe ont calculé leur TVA de 2026. Tu dis à chacune ce qu'elle doit faire.", [],
        [P("Solde ou excédent", "Le résultat", "Calcule la différence, puis nomme-la.", ["Boutique", "TVA nette due 2026", "Acomptes versés", "Différence (€)", "Nom"], lg, A_CA12, ["A : 9 640,00 − 8 550,00 = 1 090,00 € à payer.", "B : 7 125,00 − 6 200,00 = 925,00 € versés en trop.", "C : 4 880,00 − 4 750,00 = 130,00 € à payer."], S_METH, True),
         P("Solde ou excédent", "La suite", "Que fait chaque boutique ?", ["Question", "Réponse"], [["Somme payée par A avec la CA12 (€)", L(1090)], ["Somme payée par B avec la CA12 (€)", N(0)], ["Que devient l'excédent de B ?", C("Il est remboursé ou imputé", ["Il est remboursé ou imputé", "Il est perdu", "Il est payé une deuxième fois"])]], "Excédent : rien à payer.", ["B a versé plus que la TVA due."], S_PIEGES, True)])


def ex7():
    CL = ["Immobilisations", "Autres biens et services", "TVA non déductible"]
    o = [("Cartons, papiers et encres", 17600, CL[1]), ("Ordinateur", 280, CL[0]), ("Machine à relier", 1040, CL[0]), ("Électricité", 1260, CL[1]), ("Voiture de tourisme", 3100, CL[2])]
    return EX(2, "Classer, puis déclarer", "graphea", "Tu prépares la CA12 de 2026. Les achats ne sont pas encore classés.", [tab("La TVA des achats de 2026", ["Achat", "TVA payée"], [[n, E(t)] for n, t, _ in o]), chp("Les ventes de 2026", ["Total des ventes HT (TVA à 20 %)", E(164000)], ["Acomptes déjà versés", E(11400)])],
        [choix("Classer la TVA", "Le classement", "Dans quelle ligne va la TVA de chaque achat ?", ["Achat", "Classement"], [(n, c) for n, _, c in o], CL, "Machines et ordinateurs : immobilisations. La TVA d'une voiture de tourisme n'est pas déductible.", ["L'ordinateur et la machine à relier servent plusieurs années.", "La TVA de la voiture n'entre nulle part."], "D11 · Fiche élève, partie 3 « L'exemple résolu », et D10, partie 6 « Les pièges à éviter »", True),
         ca12("La CA12 de 2026", 32800, 1320, 18860, 11400)])


def liq(coll, immo, abs_, ac):
    s = coll - immo - abs_ - ac
    return ECR("Liquidation de la TVA", "L'écriture de liquidation", "Enregistre la liquidation au 31 décembre 2026. Laisse vide la case inutile.", [("TVA des ventes", COLL, coll, None), ("TVA des marchandises et services", ABS_, None, abs_), ("TVA des immobilisations", IMMO, None, immo), ("Acomptes déjà versés", ACPT, None, L(ac, act=1)), ("Solde à payer", DEC, None, L(s, solde=1))], CPT,
               "TVA collectée au débit. TVA déductible, acomptes et solde au crédit.", [f"Crédits : {somme(abs_, [immo, ac, s])} : c'est le montant du débit."], S_EX)


def ex8():
    return EX(3, "Une année complète", ("Vannerie Collin", "atelier de vannerie", "à la Vannerie Collin"), "Tu gères seul(e) la TVA de 2026 : acomptes, CA12, liquidation et paiement. Le taux est de 20 %.", [tab("L'année 2026", ["Opération", "Montant HT"], [["Ventes", E(152500)], ["Achats de matières et de services", E(84750)], ["Achat de machines", E(5500)]]), chp("Rappel", ["TVA nette due en 2025", E(11000)])],
        [acomptes("Les acomptes de 2026", 11000), ca12("La CA12 de 2026", 30500, 1100, 16950, 10450, {"ac": {"act": 1}}, "Calcule d'abord la TVA de chaque ligne (HT × 20 %)."), liq(30500, 1100, 16950, 10450),
         DC("Payer le solde", "Le paiement avec la CA12", "Enregistre le paiement du solde, le 4 mai 2027.", [("Paiement du solde", DEC, BQ, L(2000, solde=1))], CPT, A_ECR, ["44551 au débit, 512 au crédit : 2 000,00 €."], S_EX)])


def ex9():
    return EX(3, "Trop d'acomptes versés", "lacombe", "En 2026, la biscuiterie a moins vendu qu'en 2025 et elle a acheté un four. La gérante s'inquiète : « Combien devons-nous encore payer ? »", [chp("Les totaux de 2026", ["TVA collectée", E(21300)], ["TVA sur les matières et les services", E(12900)], ["TVA sur le four", E(1400)]), chp("Rappel", ["TVA nette due en 2025", E(9000)])],
        [acomptes("Les acomptes de 2026", 9000), ca12("La CA12 de 2026", 21300, 1400, 12900, 8550, {"ac": {"act": 1}}),
         P("Expliquer un excédent", "La réponse à la gérante", "Complète.", ["Phrase", "À compléter"], [["Avec la CA12, nous devons payer (€)", N(0)], ["Les acomptes étaient calculés sur la TVA de l'année…", X("2025")], ["Nous avons donc versé…", C("trop", ["trop", "trop peu", "le bon montant"])], ["L'excédent sera…", C("remboursé ou imputé", ["remboursé ou imputé", "perdu", "payé en mai"])]], "Relis la CA12 : acomptes et TVA nette due.", ["TVA due : 7 000,00 €. Acomptes : 8 550,00 €. Excédent : 1 550,00 €."], S_PIEGES, True),
         P("Après 2026", "Le changement de 2027", "Le régime simplifié disparaît le 1er janvier 2027. Complète.", ["Question", "Réponse"], [["Y a-t-il encore des acomptes en 2027 ?", C("Non", OUI_NON, True)], ["Quelle déclaration remplace la CA12 ?", C("La CA3", ["La CA3", "La CA12 bis", "Aucune"])], ["À quel rythme pour une petite entreprise ?", C("Chaque trimestre", ["Chaque semaine", "Chaque trimestre", "Tous les deux ans"], True)]], "Relis la note « À savoir » de la fiche.", ["Plus de CA12 ni d'acomptes : une CA3 chaque trimestre, ou chaque mois au-delà de 1 000 000 € de chiffre d'affaires."], "D11 · Fiche élève, note « À savoir » en bas de page")])


def ex10():
    J = ["Juste", "Mauvaise année", "Mauvais compte", "Mauvaise date"]
    return EX(3, "Contrôler la TVA d'un collègue", "maelle", "Théo a préparé la TVA de 2026. Tu contrôles son dossier avant l'envoi de la CA12.",
        [chp("Les chiffres exacts", ["TVA nette due en 2025", E(10000)], ["TVA collectée en 2026", E(29800)], ["TVA sur immobilisations en 2026", E(900)], ["TVA sur autres biens et services en 2026", E(18100)]),
         tab("Le dossier de Théo", ["Point", "Ce qu'il a fait"], [["1", "TVA nette due de 2026 : 10 800,00 €"], ["2", "Acompte de juillet : 10 800 × 55 % = 5 940,00 €"], ["3", "Acompte de décembre : 10 800 × 40 % = 4 320,00 €"], ["4", "Écriture des acomptes : 44551 au débit, 512 au crédit"], ["5", "Date limite de la CA12 : 31 décembre 2027"]], True)],
        [choix("Contrôler un dossier", "Le contrôle", "Que penses-tu de chaque point ?", ["Point", "Ton avis"], [("1 · TVA nette due", J[0]), ("2 · Acompte de juillet", J[1]), ("3 · Acompte de décembre", J[1]), ("4 · Écriture des acomptes", J[2]), ("5 · Date limite", J[3])], J, A_AC + " Acomptes : compte 44581.", ["Points 2 et 3 : on part de la TVA due en 2025, soit 10 000,00 €.", "Point 4 : le compte des acomptes est le 44581.", "Point 5 : la CA12 de 2026 se dépose au plus tard le 4 mai 2027."], S_PIEGES, True),
         acomptes("Les bons acomptes", 10000), ca12("La bonne CA12", 29800, 900, 18100, 9500, {"ac": {"act": 1}}),
         P("Mesurer l'erreur", "La conséquence", "Avec les acomptes de Théo, le solde aurait été différent.", ["Question", "Montant (€)"], [["Total des acomptes de Théo", L(10260, "th")], ["Solde calculé avec ses chiffres", L(540, None, 10800, th=-1)], ["Différence avec le bon solde", L(760)]], "Solde = TVA nette due − acomptes.", ["5 940,00 + 4 320,00 = 10 260,00 €.", "10 800,00 − 10 260,00 = 540,00 €.", "1 300,00 − 540,00 = 760,00 €."], S_METH)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
