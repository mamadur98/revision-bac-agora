"""Dossier 14 · Rendre compte de la situation économique : 10 exercices à compléter.
Formules : cours D14. Entreprises et montants inventés."""
from commun import *

COMPETENCE = "2.2.6"
S_VOCA = "D14 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D14 · Fiche élève, partie 2 « La méthode en 4 étapes »"
S_EX = "D14 · Fiche élève, partie 3 « L'exemple résolu »"
S_FORM = "D14 · Fiche élève, partie 4 « Les formules »"
S_PIEGES = "D14 · Fiche élève, partie 5 « Les pièges à éviter »"
S_PROF = "D14 · Fiche professeur, corrigé (dotation de la première année, charges non décaissées)"
PC = ["Produit", "Charge"]
A_RES = "Résultat = produits − charges. Résultat net = résultat d'exploitation + résultat financier − impôt."
A_DOT = "Dotation annuelle = valeur du bien ÷ durée. Dotation d'un mois = dotation annuelle ÷ 12."
A_EVO = "Taux d'évolution = (N − N-1) ÷ N-1 × 100. On divise par l'année de départ. Arrondis à un chiffre après la virgule."
A_NON = "Dotations aux amortissements et aux provisions : charges non décaissées, aucun argent ne sort."


def tx(n, a):
    return round((n - a) / a * 100 + (1e-9 if n >= a else -1e-9), 1)


def pct(x):
    return ("+" if x > 0 else "−" if x < 0 else "") + f"{abs(x):.1f}".replace(".", ",") + " %"


def expl_tx(nom, n, a):
    return f"{nom} : ({I(n)} − {I(a)}) ÷ {I(a)} × 100 = {pct(tx(n, a))}."


def resultats(titre, prod, chg, pf, cf, imp, p="", source=None):
    """prod, chg : listes [(libellé, montant)]"""
    tp, tc = sum(m for _, m in prod), sum(m for _, m in chg)
    re_, rf = tp - tc, pf - cf
    net = re_ + rf - imp
    lg = [["Produits d'exploitation", L(tp, p + "tp")], ["Charges d'exploitation", L(tc, p + "tc")], ["Résultat d'exploitation", L(re_, p + "re", **{p + "tp": 1, p + "tc": -1})], ["Résultat financier", L(rf, p + "rf")], ["Impôt", I(imp)], ["Résultat net", L(net, p + "net", -imp, **{p + "re": 1, p + "rf": 1})]]
    ex_ = ([f"Produits : {' + '.join(I(m) for _, m in prod)} = {EI(tp)}."] if len(prod) > 1 else []) + [f"Charges : {' + '.join(I(m) for _, m in chg)} = {EI(tc)}.", f"Résultat d'exploitation : {I(tp)} − {I(tc)} = {EI(re_)}.", f"Résultat financier : {I(pf)} − {I(cf)} = {EI(rf)}.", f"Résultat net : {I(re_)} {'+' if rf >= 0 else '−'} {I(abs(rf))}" + (f" − {I(imp)}" if imp else "") + f" = {EI(net)}."]
    return P("Compte de résultat", titre, "Calcule chaque ligne, en euros. Un montant négatif s'écrit avec le signe −.", ["Ligne", "Montant (€)"], lg, A_RES, ex_, source or S_METH), dict(tp=tp, tc=tc, re=re_, rf=rf, net=net)


def ex1():
    o = [("Ventes de la boutique", PC[0]), ("Salaires", PC[1]), ("Subvention de la Région", PC[0]), ("Loyer", PC[1]), ("Intérêts de l'emprunt", PC[1]), ("Dotation aux amortissements", PC[1]), ("Achats de marchandises", PC[1])]
    return EX(1, "Produit ou charge ?", "opale", "Tu découvres le compte de résultat de la jardinerie. Tu classes d'abord chaque ligne.", [],
        [choix("Produits et charges", "Le classement", "Est-ce un produit ou une charge ?", ["Ligne", "Classement"], o, PC, "Produit : ce que l'entreprise gagne. Charge : ce qu'elle consomme.", ["L'amortissement est une charge, même si aucun argent ne sort.", "Les intérêts sont une charge financière."], S_VOCA, True),
         vf("Compte de résultat", [("Le compte de résultat est le film de l'année.", 1), ("Le chiffre d'affaires est un montant TTC.", 0), ("Un résultat net négatif est une perte.", 1), ("Le bilan et le compte de résultat sont le même document.", 0)], "Bilan : une photo. Compte de résultat : un film.", ["Le compte de résultat est toujours hors taxes."], S_VOCA)])


def ex2():
    m = [("Machine à coudre", 7200, 6), ("Ordinateur", 1500, 3), ("Véhicule", 24000, 5)]
    return EX(1, "Calculer un amortissement", "arlequin", "L'atelier a acheté trois biens durables. Tu calcules la perte de valeur de chaque année.", [],
        [P("Dotation aux amortissements", "Les dotations", "Calcule la dotation annuelle, puis celle d'un mois.", ["Bien", "Valeur HT", "Durée", "Dotation annuelle (€)", "Dotation d'un mois (€)"], [[n, EI(v), f"{d} ans", L(v / d, f"a{i}"), L(v / d / 12, None, **{f"a{i}": 1 / 12})] for i, (n, v, d) in enumerate(m)], A_DOT, [f"{n} : {I(v)} ÷ {d} = {EI(v / d)} par an ; {I(v / d)} ÷ 12 = {EI(v / d / 12)} par mois." for n, v, d in m], S_FORM, True),
         vf("Amortissement", [("L'amortissement fait sortir de l'argent chaque année.", 0), ("L'amortissement diminue le résultat.", 1), ("Plus la durée est longue, plus la dotation annuelle est petite.", 1)], A_NON, ["L'argent est sorti une seule fois : le jour de l'achat.", "C'est une charge : elle diminue le résultat."], S_PIEGES)])


def ex3():
    p, _ = resultats("Les résultats", [("Ventes", 214000)], [("Achats", 92000), ("Salaires", 78500), ("Autres charges", 25500)], 200, 1400, 2800)
    return EX(1, "Trois étapes jusqu'au résultat net", "azur", "Tu calcules le résultat de 2026 de la savonnerie, une étape après l'autre.", [tab("Les chiffres de 2026", ["Ligne", "Montant"], [["Ventes HT", EI(214000)], ["Achats", EI(92000)], ["Salaires", EI(78500)], ["Autres charges d'exploitation", EI(25500)], ["Produits financiers", EI(200)], ["Intérêts d'emprunt", EI(1400)], ["Impôt", EI(2800)]])],
        [p, P("Lire le résultat", "La lecture", "Réponds.", ["Question", "Réponse"], [["Bénéfice ou perte ?", C("Bénéfice", ["Bénéfice", "Perte"], True)], ["Résultat d'exploitation : quelles opérations ?", C("L'activité normale", ["L'activité normale", "Les emprunts", "L'impôt"])]], "Positif : bénéfice. Négatif : perte.", ["Le résultat net est positif : 14 000 €."], S_VOCA)])


def ex4():
    prod, chg = [("v", 386000), ("s", 6000)], [("a", 148000), ("t", 52000), ("p", 151000), ("d", 14400), ("pr", 3000)]
    p, r = resultats("Le compte de résultat", prod, chg, 0, 2600, 3500)
    return EX(2, "Construire un compte de résultat", "morvan", "Tu prépares le compte de résultat de 2026. Il manque encore l'amortissement des machines.",
        [tab("Les chiffres de 2026", ["Ligne", "Montant"], [["Ventes de meubles HT", EI(386000)], ["Subvention d'exploitation", EI(6000)], ["Achats de bois", EI(148000)], ["Loyer, énergie et assurance", EI(52000)], ["Salaires et cotisations", EI(151000)], ["Dotation aux provisions (client en difficulté)", EI(3000)], ["Intérêts d'emprunt", EI(2600)], ["Impôt", EI(3500)]]), txt("Les machines", "Valeur HT : 72 000 €. Durée d'utilisation : 5 ans. Elles ont servi toute l'année.")],
        [P("Dotation aux amortissements", "L'amortissement des machines", "Calcule la dotation de 2026.", ["Calcul", "Montant (€)"], [["Dotation annuelle", L(14400)]], A_DOT, ["72 000 ÷ 5 = 14 400 €."], S_FORM), p,
         P("Provision", "La provision", "Réponds.", ["Question", "Réponse"], [["Pourquoi une dotation aux provisions ?", C("Un client risque de ne pas payer", ["Un client risque de ne pas payer", "Une machine est usée", "La banque a prêté de l'argent"])], ["Est-ce que de l'argent est sorti ?", C("Non", OUI_NON, True)]], "Provision : une perte probable, inscrite à l'avance.", ["La perte n'est pas encore certaine, mais on la prévoit."], S_VOCA)])


def ex5():
    l = [("Chiffre d'affaires", 432000, 400000), ("Achats", 190400, 170000), ("Salaires", 137800, 130000), ("Résultat net", 18900, 21000)]
    return EX(2, "Mesurer une évolution", "lacombe", "La gérante compare 2025 et 2026. Elle veut des pourcentages, pas seulement des montants.", [tab("Deux années", ["Ligne", "2026", "2025"], [[n, EI(a), EI(b)] for n, a, b in l])],
        [P("Taux d'évolution", "Les évolutions", "Calcule la différence en euros, puis le taux d'évolution. Une baisse s'écrit avec le signe −.", ["Ligne", "Différence (€)", "Taux (%)"], [[n, L(a - b, f"d{i}"), L(tx(a, b), None, 0, 1)] for i, (n, a, b) in enumerate(l)], A_EVO, [expl_tx(n, a, b) for n, a, b in l], S_FORM),
         P("Commenter", "Le commentaire", "Complète la note à la gérante.", ["Phrase", "À compléter"], [["L'activité…", C("progresse", ["progresse", "recule"], True)], ["Les achats augmentent… que les ventes.", C("plus vite", ["plus vite", "moins vite"], True)], ["Le bénéfice…", C("baisse", ["baisse", "augmente"], True)], ["Un chiffre d'affaires qui monte donne toujours un bénéfice qui monte.", C("Faux", VF, True)]], "Compare les taux entre eux.", ["Ventes : +8,0 %. Achats : +12,0 %. Les charges ont mangé la hausse des ventes."], S_PIEGES, True)])


def ex6():
    m = [("Four à chocolat", 18000, 5, "1er mai 2027", 8), ("Vitrine réfrigérée", 9600, 8, "1er octobre 2027", 3), ("Ordinateur", 1800, 3, "1er janvier 2027", 12)]
    return EX(2, "La première année d'un bien", "maelle", "En 2027, la chocolaterie a acheté trois biens, à des dates différentes. La première année, on compte seulement les mois d'utilisation, jusqu'au 31 décembre.", [tab("Les achats de 2027", ["Bien", "Valeur HT", "Durée", "Début d'utilisation"], [[n, EI(v), f"{d} ans", q] for n, v, d, q, _ in m])],
        [P("Dotation de la première année", "Les dotations de 2027", "Complète, en euros.", ["Bien", "Dotation annuelle", "Mois en 2027", "Dotation de 2027"], [[n, L(v / d, f"a{i}"), N(k), L(v / d / 12 * k, f"t{i}", **{f"a{i}": k / 12})] for i, (n, v, d, _, k) in enumerate(m)] + [["Total", "", "", L(sum(v / d / 12 * k for _, v, d, _, k in m), t0=1, t1=1, t2=1)]], A_DOT + " Dotation de 2027 = dotation d'un mois × nombre de mois.",
           [f"{n} : {I(v)} ÷ {d} = {I(v / d)} ; {I(v / d)} ÷ 12 × {k} = {EI(v / d / 12 * k)}." for n, v, d, _, k in m] + ["2 400 + 300 + 600 = 3 300 €."], S_PROF),
         P("Dotation de la première année", "L'année suivante", "Réponds.", ["Question", "Réponse"], [["Dotation du four en 2028 (€)", L(3600, a0=1)], ["Pourquoi est-elle plus grande qu'en 2027 ?", C("Le four sert toute l'année", ["Le four sert toute l'année", "Le four a pris de la valeur", "Le four est plus vieux"])]], "En 2028, le four sert 12 mois.", ["12 mois au lieu de 8 : la dotation annuelle complète, 3 600 €."], S_PROF)])


def ex7():
    o = [("Achats de pièces", "Oui", 96000), ("Salaires", "Oui", 84000), ("Loyer", "Oui", 18000), ("Dotation aux amortissements", "Non", 9500), ("Dotation aux provisions", "Non", 2500)]
    return EX(2, "Charge décaissée ou non ?", "montel", "Le gérant ne comprend pas : « Toutes ces charges sont-elles vraiment payées ? » Tu lui expliques.", [tab("Les charges de 2026", ["Charge", "Montant"], [[n, EI(m)] for n, _, m in o]), chp("Les ventes de 2026", ["Montant HT", EI(224000)])],
        [choix("Charges décaissées", "Le tri", "De l'argent sort-il pour cette charge ?", ["Charge", "Décaissée ?"], [(n, r) for n, r, _ in o], OUI_NON, A_NON, ["Achats, salaires, loyer : on paie quelqu'un.", "Amortissement et provision : on constate une perte de valeur ou un risque."], S_PROF, True),
         P("Charges décaissées", "Les calculs", "Calcule, en euros.", ["Calcul", "Montant (€)"], [["Charges décaissées", L(198000, "x")], ["Charges non décaissées", L(12000, "y")], ["Total des charges", L(210000, "z", x=1, y=1)], ["Résultat (ventes − charges)", L(14000, None, 224000, z=-1)]], A_RES, ["96 000 + 84 000 + 18 000 = 198 000 €.", "9 500 + 2 500 = 12 000 €.", "198 000 + 12 000 = 210 000 €.", "224 000 − 210 000 = 14 000 €."], S_PROF),
         P("Résultat et trésorerie", "L'explication", "Complète ta réponse au gérant.", ["Phrase", "À compléter"], [["Le résultat n'est pas la même chose que la…", C("trésorerie", ["trésorerie", "vente", "charge"])], ["L'amortissement diminue le résultat, mais pas l'argent en…", C("banque", ["banque", "stock", "facture"])], ["Si un client n'a pas encore payé, la vente est-elle déjà dans le résultat ?", C("Oui", OUI_NON, True)]], "Relis le dernier piège du cours.", ["La vente compte dans l'année où elle est faite, même si le client paie plus tard."], S_PIEGES, True)])


def ex8():
    a, r = resultats("Les résultats de 2026", [("CA", 624000)], [("x", 262000), ("y", 81000), ("z", 233000), ("d", 19200)], 0, 1800, 5600)
    old = dict(ca=600000, re=24000, net=18000)
    l = [("Chiffre d'affaires", 624000, 600000, None), ("Résultat d'exploitation", r["re"], old["re"], "re"), ("Résultat net", r["net"], old["net"], "net")]
    gain = round(r["net"] / 624000 * 100 + 1e-9, 1)
    return EX(3, "Analyser deux années", "graphea", "L'assemblée des associés a lieu vendredi. Tu calcules les résultats de 2026, tu les compares à 2025 et tu rédiges le commentaire.",
        [tab("Les chiffres de 2026", ["Ligne", "Montant"], [["Chiffre d'affaires HT", EI(624000)], ["Achats", EI(262000)], ["Services extérieurs", EI(81000)], ["Salaires et cotisations", EI(233000)], ["Dotation aux amortissements", EI(19200)], ["Intérêts d'emprunt", EI(1800)], ["Impôt", EI(5600)]]), chp("Les résultats de 2025", ["Chiffre d'affaires", EI(old["ca"])], ["Résultat d'exploitation", EI(old["re"])], ["Résultat net", EI(old["net"])])],
        [a, P("Taux d'évolution", "L'évolution depuis 2025", "Calcule les taux, avec un chiffre après la virgule.", ["Ligne", "Taux (%)"], [[n, L(tx(x, y), None, *((-100, 1) if k else (0, 1)), **({k: 100 / y} if k else {}))] for n, x, y, k in l], A_EVO, [expl_tx(n, x, y) for n, x, y, _ in l], S_FORM),
         P("Commenter", "Le commentaire", "Complète le texte pour les associés.", ["Phrase", "À compléter"], [["L'activité progresse un peu, et le bénéfice progresse…", C("beaucoup plus", ["beaucoup plus", "beaucoup moins", "autant"], True)], ["L'entreprise a mieux maîtrisé ses…", C("charges", ["charges", "ventes", "clients"])], ["Bénéfice pour 100 € de ventes en 2026 (€)", L(gain, None, 0, 1)], ["Peut-on dire que ce bénéfice est en banque ?", C("Non", OUI_NON, True)]], "Bénéfice pour 100 € de ventes = résultat net ÷ chiffre d'affaires × 100.", [f"{I(r['net'])} ÷ 624 000 × 100 = {str(gain).replace('.', ',')} : environ {str(gain).replace('.', ',')} € pour 100 € de ventes."], S_EX, True)])


def ex9():
    p, r = resultats("Le résultat de 2026", [("CA", 550000)], [("a", 248000), ("s", 206000), ("e", 71000), ("d", 12000)], 0, 3000, 1500)
    return EX(3, "Le dirigeant a-t-il raison ?", "sport", "Le directeur écrit : « Notre chiffre d'affaires augmente de 10 %, donc notre bénéfice augmente aussi de 10 %. Et cet argent est sur notre compte ! » Tu vérifies.",
        [tab("Les chiffres", ["Ligne", "2026", "2025"], [["Chiffre d'affaires HT", EI(550000), EI(500000)], ["Achats", EI(248000), EI(215000)], ["Salaires", EI(206000), EI(190000)], ["Énergie et loyers", EI(71000), EI(62000)], ["Dotation aux amortissements", EI(12000), EI(12000)], ["Intérêts d'emprunt", EI(3000), EI(3000)], ["Impôt", EI(1500), EI(3000)], ["Résultat net", "à calculer", EI(15000)]])],
        [p, P("Taux d'évolution", "Les évolutions", "Calcule les taux, avec un chiffre après la virgule.", ["Ligne", "Taux (%)"], [["Chiffre d'affaires", L(10, None, 0, 1)], ["Achats", L(tx(248000, 215000), None, 0, 1)], ["Énergie et loyers", L(tx(71000, 62000), None, 0, 1)], ["Résultat net", L(tx(r["net"], 15000), None, -100, 1, net=100 / 15000)]], A_EVO, [expl_tx("Chiffre d'affaires", 550000, 500000), expl_tx("Achats", 248000, 215000), expl_tx("Énergie et loyers", 71000, 62000), expl_tx("Résultat net", r["net"], 15000)], S_FORM),
         P("Répondre", "Ta réponse au directeur", "Vrai ou faux ?", ["Affirmation", "Réponse"], [["Le chiffre d'affaires augmente de 10 %.", C("Vrai", VF, True)], ["Le bénéfice augmente de 10 %.", C("Faux", VF, True)], ["Certaines charges ont augmenté plus vite que les ventes.", C("Vrai", VF, True)], ["Le bénéfice est forcément sur le compte en banque.", C("Faux", VF, True)]], "Appuie-toi sur tes calculs.", [f"Le bénéfice passe de 15 000 € à {EI(r['net'])} : il baisse.", "Clients pas encore payés, amortissements : résultat et trésorerie sont différents."], S_PIEGES, True)])


def ex10():
    J = ["Juste", "Montant TTC", "Mauvaise division", "Ligne oubliée"]
    p, r = resultats("Les résultats corrigés", [("CA", 240000)], [("a", 104000), ("s", 88000), ("e", 27000), ("d", 6000)], 0, 1000, 2000)
    assert r["net"] == 12000
    return EX(3, "Contrôler l'analyse d'un collègue", "lumen", "Sarah a préparé l'analyse de 2026. Trois lignes sont fausses. Tu les trouves et tu les corriges.",
        [tab("Les chiffres exacts", ["Ligne", "Montant"], [["Ventes de 2026, HT", EI(240000)], ["Ventes de 2026, TTC", EI(288000)], ["Achats", EI(104000)], ["Salaires", EI(88000)], ["Loyer et énergie", EI(27000)], ["Ordinateurs et mobilier : 30 000 € HT, sur 5 ans", "à amortir"], ["Intérêts d'emprunt", EI(1000)], ["Impôt", EI(2000)], ["Ventes de 2025, HT", EI(200000)]]),
         tab("L'analyse de Sarah", ["Ligne", "Son calcul"], [["1 · Dotation aux amortissements", "30 000 ÷ 5 = 6 000 €"], ["2 · Chiffre d'affaires", "288 000 €"], ["3 · Résultat net", "Résultat d'exploitation − impôt"], ["4 · Évolution des ventes HT", "(240 000 − 200 000) ÷ 240 000 × 100 = 16,7 %"]], True)],
        [choix("Contrôler une analyse", "Le contrôle", "Que penses-tu de chaque ligne ?", ["Ligne", "Ton avis"], [("1 · Dotation", J[0]), ("2 · Chiffre d'affaires", J[1]), ("3 · Résultat net", J[3]), ("4 · Évolution", J[2])], J, A_RES + " " + A_EVO, ["Le chiffre d'affaires est hors taxes : 240 000 €.", "Résultat net : il manque les intérêts d'emprunt.", "On divise par l'année de départ, 2025."], S_PIEGES, True),
         p, P("Taux d'évolution", "L'évolution corrigée", "Calcule le bon taux.", ["Calcul", "Taux (%)"], [["Évolution des ventes HT", L(20, None, 0, 1)]], A_EVO, [expl_tx("Ventes", 240000, 200000)], S_FORM)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
