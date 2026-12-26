"""Dossier 15 · Prendre en charge les activités support : 10 exercices à compléter.
Règles : cours D15 (échéances en fin de mois). Prestataires, contrats et prix inventés."""
from commun import *

COMPETENCE = "2.3.1"
S_VOCA = "D15 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D15 · Fiche élève, partie 2 « La méthode en 4 étapes »"
S_EX = "D15 · Fiche élève, partie 3 « L'exemple résolu » · Fiche professeur, corrigé de la question 2"
S_REGLES = "D15 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D15 · Fiche élève, partie 5 « Les pièges à éviter »"
S_MAINT = "D15 · Dossier élève, partie 2 « Analyser la maintenance » (questions 4 et 5)"
S_CONT = "D15 · Dossier élève, document 2 et question 2"
A_LIM = "Date limite = fin du mois situé « préavis » mois avant l'échéance. Alerte = 1er jour du mois de la date limite."
A_AN = "Coût annuel = tout ce que l'on paie dans l'année : prix par mois × 12, plus les pages, les dépannages, les pièces."
A_REC = "Date limite dépassée : le contrat est reconduit pour un an. On programme déjà la date limite de l'année suivante."


def fm(a, m):
    """dernier jour du mois (m peut être ≤ 0 ou > 12)"""
    a, m = a + (m - 1) // 12, (m - 1) % 12 + 1
    return date(a + m // 12, m % 12 + 1, 1) - timedelta(1)


def limite(e, p):
    return fm(e.year, e.month - p)


def alerte(e, p):
    return limite(e, p).replace(day=1)


def exl(n, e, p):
    return f"{n} : {jj(e)} moins {p} mois = {jj(limite(e, p))}."


def ex1():
    c = [("Entretien des vitrines", fm(2027, 9), 2), ("Licence du logiciel de caisse", fm(2027, 12), 3), ("Extincteurs", fm(2027, 7), 1)]
    return EX(1, "Calculer une date limite", "opale", "Tu reprends le suivi des contrats. Tous finissent en fin de mois. Pour chacun, tu cherches la dernière date pour prévenir le prestataire.", [tab("Les contrats", ["Contrat", "Échéance", "Préavis"], [[n, jj(e), f"{p} mois"] for n, e, p in c])],
        [P("Date limite de résiliation", "Les dates", "Écris les dates (jj/mm/aaaa).", ["Contrat", "Date limite", "Alerte"], [[n, DT(limite(e, p)), DT(alerte(e, p))] for n, e, p in c], A_LIM + " Attention : 30 ou 31 jours.", [exl(n, e, p) + f" Alerte le {jj(alerte(e, p))}." for n, e, p in c], S_METH, True),
         vf("Pièges", [("L'échéance et la date limite sont la même date.", 0), ("L'alerte se programme avant la date limite.", 1), ("Le jour de l'échéance, il est encore temps de résilier.", 0)], A_LIM, ["À l'échéance, le délai de préavis est passé depuis longtemps."], S_PIEGES)])


def ex2():
    c = [("Hébergement du site", "35 € HT par mois", 420), ("Maintenance de l'imprimante", "180 € HT par an", 180), ("Logiciel de planning", "24,50 € HT par mois", 294), ("Alarme", "62 € HT par trimestre", 248)]
    return EX(1, "Calculer un coût annuel", "azur", "La gérante demande : « Combien nous coûtent nos contrats sur une année ? »", [],
        [P("Coût annuel", "Les coûts", "Calcule le coût annuel HT de chaque contrat.", ["Contrat", "Prix", "Coût annuel HT (€)"], [[n, p, L(m, f"c{i}")] for i, (n, p, m) in enumerate(c)] + [["Total", "", L(1142, c0=1, c1=1, c2=1, c3=1)]], "12 mois dans une année, 4 trimestres.", ["35 × 12 = 420 €.", "24,50 × 12 = 294 €.", "62 × 4 = 248 €.", "420 + 180 + 294 + 248 = 1 142 €."], S_CONT),
         P("Coût annuel", "La question de la gérante", "Réponds.", ["Question", "Réponse"], [["Contrat le plus cher sur l'année", C("Hébergement du site", [x[0] for x in c])], ["Pourquoi comparer sur une année ?", C("Les prix ne sont pas donnés sur la même durée", ["Les prix ne sont pas donnés sur la même durée", "Les contrats durent tous un mois", "La TVA change chaque mois"])]], "Compare des montants calculés sur la même durée.", ["35 € par mois paraît petit, mais c'est 420 € par an."], S_VOCA, True)])


def ex3():
    T = ["Échéance", "Préavis", "Date limite de résiliation", "Reconduction tacite", "Contrat de maintenance", "Licence", "Alerte"]
    return EX(1, "Les mots des contrats", "sport", "Tu rejoins le service administratif. Tu apprends le vocabulaire avant d'ouvrir le classeur des contrats.", [],
        [choix("Vocabulaire", "Le vocabulaire", "Choisis le terme qui correspond. Chaque terme sert une seule fois.", ["Définition", "Terme"], [("Date de fin de la période du contrat", T[0]), ("Délai pour prévenir avant la fin", T[1]), ("Après cette date, il est trop tard pour arrêter", T[2]), ("Le contrat continue tout seul", T[3]), ("Un prestataire entretient et répare un équipement", T[4]), ("Droit d'utiliser un logiciel", T[5]), ("Rappel dans l'agenda partagé", T[6])], T, "Préavis : un délai. Échéance : une date.", ["La reconduction tacite est prévue par le contrat : sans résiliation à temps, il continue."], S_VOCA),
         vf("Règles", [("C'est le contrat qui fixe le préavis.", 1), ("On arrête un contrat à durée déterminée quand on veut.", 0), ("On résilie souvent par lettre recommandée.", 1), ("Les dates se notent dans un carnet personnel.", 0)], "Relis la partie « Les règles à connaître ».", ["Un contrat à durée déterminée va jusqu'à son terme.", "Tableau et agenda partagés : toute l'équipe voit les dates."], S_REGLES)])


def ex4():
    c = [("Copieur", fm(2028, 1), 3, "110 € HT par mois", 1320), ("Licence comptable", fm(2027, 10), 2, "1 440 € HT par an", 1440), ("Entretien des machines", fm(2027, 12), 1, "2 100 € HT par an", 2100), ("Extincteurs", fm(2027, 8), 1, "195 € HT par an", 195)]
    return EX(2, "Le tableau de suivi des contrats", "morvan", "Nous sommes le 3 mai 2027. Le gérant garde tout dans un carnet. Tu construis un tableau de suivi pour l'équipe.", [tab("Les contrats", ["Contrat", "Échéance", "Préavis", "Prix"], [[n, jj(e), f"{p} mois", x] for n, e, p, x, _ in c], True)],
        [P("Tableau de suivi", "Le tableau", "Complète les dates (jj/mm/aaaa) et les coûts.", ["Contrat", "Date limite", "Alerte", "Coût annuel HT (€)"], [[n, DT(limite(e, p)), DT(alerte(e, p)), L(m, f"c{i}")] for i, (n, e, p, _, m) in enumerate(c)] + [["Total", "", "", L(sum(x[4] for x in c), c0=1, c1=1, c2=1, c3=1)]], A_LIM, [exl(n, e, p) for n, e, p, *_ in c] + ["110 × 12 = 1 320 €.", "1 320 + 1 440 + 2 100 + 195 = 5 055 €."], S_EX, True),
         P("Tableau de suivi", "Lire le tableau", "Réponds.", ["Question", "Réponse"], [["Première alerte qui va sonner", C("Extincteurs", [x[0] for x in c])], ["Où programmer les alertes ?", C("Dans l'agenda partagé", ["Dans l'agenda partagé", "Dans le carnet du gérant", "Sur la facture"])]], "Cherche l'alerte la plus proche du 3 mai 2027.", ["Extincteurs : alerte le 01/07/2027."], S_REGLES)])


def ex5():
    auj = date(2027, 5, 10)
    c = [("Fontaine à eau", fm(2027, 6), 2), ("Logiciel de réservation", fm(2027, 7), 1), ("Nettoyage des locaux", fm(2027, 5), 1), ("Alarme", fm(2027, 8), 3)]
    lg, ex_ = [], []
    for n, e, p in c:
        l = limite(e, p)
        ok = l >= auj
        lg.append([n, DT(l), C("Oui" if ok else "Non", OUI_NON, True), DT(e if ok else fm(e.year + 1, e.month))])
        ex_.append(exl(n, e, p) + (" Il est encore temps : le contrat peut finir à l'échéance." if ok else f" Trop tard : reconduit jusqu'au {jj(fm(e.year + 1, e.month))}."))
    return EX(2, "Peut-on encore résilier ?", "montel", "Nous sommes le 10 mai 2027. Le gérant veut arrêter quatre contrats le plus tôt possible. Sans résiliation à temps, chaque contrat est reconduit pour un an.", [tab("Les contrats", ["Contrat", "Échéance", "Préavis"], [[n, jj(e), f"{p} mois"] for n, e, p in c])],
        [P("Résilier un contrat", "La vérification", "Donne la date limite, puis la première date à laquelle le contrat peut s'arrêter.", ["Contrat", "Date limite", "Encore possible ?", "Fin au plus tôt"], lg, A_LIM + " " + A_REC, ex_, S_EX, True),
         P("Résilier un contrat", "L'action", "Le gérant confirme l'arrêt du logiciel de réservation.", ["Question", "Réponse"], [["Comment résilier ?", C("Par lettre recommandée", ["Par lettre recommandée", "Par un simple appel", "En arrêtant de payer"])], ["Au plus tard le (jj/mm/aaaa)", DT(limite(fm(2027, 7), 1))], ["Peut-on arrêter de payer dès aujourd'hui ?", C("Non", OUI_NON, True)]], "Un contrat s'exécute jusqu'à son terme.", ["On paie jusqu'à l'échéance, le 31/07/2027."], S_REGLES)])


def ex6():
    return EX(2, "Comparer deux contrats", "graphea", "Deux prestataires proposent d'entretenir la presse. La moins chère sur le papier est-elle vraiment la moins chère ?",
        [tab("Les deux offres", ["", "Offre A", "Offre B"], [["Forfait annuel", "1 200 € HT", "2 520 € TTC"], ["Dépannages", "95 € HT de déplacement + 60 € HT par heure", "Compris"], ["Pièces", "Non comprises", "Non comprises"]], True), lst("Prévision pour l'année", "4 dépannages, 2 heures chacun.", "Pièces : 300 € HT."), txt("Rappel", "TVA à 20 % : HT = TTC ÷ 1,20.")],
        [P("Comparer sur la même base", "Le coût total", "Calcule tout en HT.", ["Ligne", "Offre A (€)", "Offre B (€)"], [["Forfait HT", "1 200", L(2100, "fb")], ["Dépannages", L(860, "da"), N(0)], ["Pièces", "300", "300"], ["Coût total HT", L(2360, "ta", 1500, da=1), L(2400, "tb", 300, fb=1)]], "Un dépannage = déplacement + heures × prix d'une heure.", ["Offre B : 2 520 ÷ 1,20 = 2 100 € HT.", "Un dépannage : 95 + 2 × 60 = 215 €. Quatre dépannages : 4 × 215 = 860 €.", "A : 1 200 + 860 + 300 = 2 360 €. B : 2 100 + 300 = 2 400 €."], S_MAINT),
         P("Conseiller", "Le conseil", "Réponds.", ["Question", "Réponse"], [["Offre la moins chère avec 4 dépannages", C("Offre A", ["Offre A", "Offre B"], True)], ["Coût total de A avec 5 dépannages (€)", L(2575, None, 215, ta=1)], ["Offre la moins chère avec 5 dépannages", C("Offre B", ["Offre A", "Offre B"], True)], ["Écart entre les deux avec 5 dépannages (€)", L(175)]], "Un dépannage de plus coûte 215 € avec l'offre A et 0 € avec l'offre B.", ["2 360 + 215 = 2 575 €, contre 2 400 € pour B.", "2 575 − 2 400 = 175 €."], S_PIEGES, True)])


def ex7():
    return EX(2, "Combien coûte le copieur ?", "lumen", "Le copieur est payé par mois, plus un prix pour chaque page. Tu calcules son coût réel, puis tu regardes comment l'alléger.", [chp("Le contrat", ["Location", "95 € HT par mois"], ["Page en noir", "0,01 € HT"], ["Page en couleur", "0,08 € HT"], ["Toner", "Compris"], ["Échéance", "31/03/2028"], ["Préavis", "3 mois"]), chp("L'utilisation", ["Pages en noir", "3 000 par mois"], ["Pages en couleur", "500 par mois"])],
        [P("Coût d'un copieur", "Le coût", "Calcule le coût d'un mois, puis d'une année.", ["Ligne", "Montant HT (€)"], [["Pages en noir, un mois", L(30, "n")], ["Pages en couleur, un mois", L(40, "p")], ["Total d'un mois", L(165, "m", 95, n=1, p=1)], ["Total d'une année", L(1980, "a", m=12)]], A_AN, ["3 000 × 0,01 = 30 €.", "500 × 0,08 = 40 €.", "95 + 30 + 40 = 165 €.", "165 × 12 = 1 980 €."], S_EX),
         P("Réduire un coût", "L'économie", "L'équipe imprime la moitié des pages couleur en noir : 250 pages par mois.", ["Question", "Montant HT (€)"], [["Économie sur une page", L(.07, "e")], ["Économie d'un mois", L(17.5, "em", e=250)], ["Économie d'une année", L(210, None, em=12)]], "Économie = prix couleur − prix noir.", ["0,08 − 0,01 = 0,07 €.", "250 × 0,07 = 17,50 €.", "17,50 × 12 = 210 €."], S_CONT),
         P("Répondre à un collègue", "Deux questions", "Réponds.", ["Question", "Réponse"], [["« Plus de toner ! Je l'achète au magasin ? »", C("Non, il est compris dans le contrat", ["Non, il est compris dans le contrat", "Oui, garde bien le ticket", "Oui, mais seulement le noir"])], ["Date limite pour résilier (jj/mm/aaaa)", DT(limite(fm(2028, 3), 3))]], "Relis le contrat.", ["31/03/2028 moins 3 mois = 31/12/2027."], "D15 · Dossier élève, jeu oral et document 2", True)])


def ex8():
    auj = date(2027, 6, 14)
    c = [("Copieur", fm(2027, 8), 3, 1560), ("Logiciel de gestion", fm(2027, 11), 2, 1068), ("Maintenance du four", fm(2027, 12), 1, 1450), ("Fontaine à eau", fm(2027, 8), 1, 336)]
    lg, ex_ = [], []
    for i, (n, e, p, m) in enumerate(c):
        ok = limite(e, p) >= auj
        e2 = e if ok else fm(e.year + 1, e.month)
        lg.append([n, DT(limite(e, p)), C("À temps" if ok else "Dépassée", ["À temps", "Dépassée"], True), DT(alerte(e2, p)), L(m, f"c{i}")])
        ex_.append(exl(n, e, p) + ("" if ok else f" Dépassée : contrat reconduit jusqu'au {jj(e2)}, prochaine date limite le {jj(limite(e2, p))}.") + f" Alerte : {jj(alerte(e2, p))}.")
    return EX(3, "Reprendre tous les contrats", "lacombe", "Nous sommes le 14 juin 2027. Personne n'a suivi les contrats depuis un an. Tu fais seul(e) le point complet pour la responsable, Mme Oriol.",
        [tab("Le classeur des contrats", ["Contrat", "Échéance", "Préavis", "Prix"], [["Copieur", "31/08/2027", "3 mois", "130 € HT par mois"], ["Logiciel de gestion", "30/11/2027", "2 mois", "89 € HT par mois"], ["Maintenance du four", "31/12/2027", "1 mois", "1 450 € HT par an"], ["Fontaine à eau", "31/08/2027", "1 mois", "28 € HT par mois"]], True), txt("À savoir", "Chaque contrat est reconduit pour un an s'il n'est pas résilié à temps. Si la date limite est dépassée, on programme l'alerte de l'année suivante.")],
        [P("Tableau de suivi", "Le tableau", "Complète les dates (jj/mm/aaaa) et les coûts.", ["Contrat", "Date limite", "Au 14 juin", "Prochaine alerte utile", "Coût annuel HT (€)"], lg + [["Total", "", "", "", L(sum(x[3] for x in c), c0=1, c1=1, c2=1, c3=1)]], A_LIM + " " + A_REC, ex_ + ["130 × 12 = 1 560 € ; 89 × 12 = 1 068 € ; 28 × 12 = 336 €.", "1 560 + 1 068 + 1 450 + 336 = 4 414 €."], S_EX, True),
         P("Rendre compte", "Le compte rendu", "Mme Oriol veut arrêter le copieur et la fontaine à eau.", ["Question", "Réponse"], [["Peut-on arrêter la fontaine le 31/08/2027 ?", C("Oui", OUI_NON, True)], ["Dernier jour pour envoyer la lettre (jj/mm/aaaa)", DT(fm(2027, 7))], ["Peut-on arrêter le copieur le 31/08/2027 ?", C("Non", OUI_NON, True)], ["Fin du copieur au plus tôt (jj/mm/aaaa)", DT(fm(2028, 8))]], A_REC, ["Fontaine : 31/08/2027 moins 1 mois = 31/07/2027, il est encore temps.", "Copieur : la date limite du 31/05/2027 est passée."], S_REGLES, True)])


def ex9():
    d = [("12/02/2026", "Four", 2, 85), ("20/05/2026", "Pétrin", 1, 0), ("08/10/2026", "Four", 4, 260), ("17/12/2026", "Tempéreuse", 1, 45)]
    dep = [80 + 55 * h for _, _, h, _ in d]
    sd, sp = sum(dep), sum(x[3] for x in d)
    ta, tb = 1500 + sd + sp, 2150 + sp
    assert ta > tb
    return EX(3, "Changer de contrat de maintenance ?", "maelle", "Le prestataire propose le contrat Confort. Tu analyses les dépannages de 2026 et tu conseilles la gérante. Nous sommes le 6 septembre 2027.",
        [tab("Les dépannages de 2026", ["Date", "Machine", "Main-d'œuvre", "Pièces HT"], [[a, b, f"{h} h", EI(p) if p else "—"] for a, b, h, p in d], True), lst("Les deux contrats", "Basique (contrat actuel) : 1 500 € HT par an. Chaque dépannage : 80 € HT de déplacement + 55 € HT par heure. Pièces en plus.", "Confort : 2 150 € HT par an. Dépannages compris. Pièces en plus.", "Contrat Basique : échéance le 31/12/2027, préavis de 1 mois.")],
        [P("Analyser les dépannages", "Le coût des dépannages", "Calcule chaque dépannage, sans les pièces.", ["Dépannage", "Montant HT (€)"], [[f"{a} · {b}", L(m, f"d{i}")] for i, ((a, b, *_), m) in enumerate(zip(d, dep))] + [["Total des dépannages", L(sd, "sd", d0=1, d1=1, d2=1, d3=1)], ["Total des pièces", L(sp, "sp")]], "Déplacement + heures × 55 €.", [f"{a} : 80 + {h} × 55 = {m} €." for (a, _, h, _), m in zip(d, dep)] + [f"{' + '.join(map(str, dep))} = {I(sd)} €.", f"85 + 260 + 45 = {sp} €."], S_MAINT),
         P("Comparer deux contrats", "Le coût total", "Compare les deux contrats pour une année comme 2026.", ["Ligne", "Basique (€)", "Confort (€)"], [["Forfait", "1 500", "2 150"], ["Dépannages", L(sd, "x", sd=1), N(0)], ["Pièces", L(sp, "y", sp=1), L(sp, "z", sp=1)], ["Coût total HT", L(ta, "ta", 1500, x=1, y=1), L(tb, "tb", 2150, z=1)], ["Économie avec Confort", "", L(ta - tb, None, ta=1, tb=-1)]], "Coût total = forfait + dépannages + pièces.", [f"Basique : 1 500 + {sd} + {sp} = {EI(ta)}.", f"Confort : 2 150 + {sp} = {EI(tb)}.", f"{I(ta)} − {I(tb)} = {EI(ta - tb)}."], S_MAINT),
         P("Conseiller", "Le conseil", "Prépare la suite.", ["Question", "Réponse"], [["Contrat à conseiller", C("Confort", ["Basique", "Confort"], True)], ["Date limite pour résilier Basique (jj/mm/aaaa)", DT(limite(fm(2027, 12), 1))], ["Début du contrat Confort (jj/mm/aaaa)", DT(date(2028, 1, 1))], ["Pourquoi pas dès demain ?", C("On paierait deux contrats en même temps", ["On paierait deux contrats en même temps", "Le contrat Confort est plus cher", "Les machines sont neuves"])]], "Le nouveau contrat commence le lendemain de l'échéance.", ["31/12/2027 moins 1 mois = 30/11/2027.", "Basique va jusqu'à son terme : Confort commence le 01/01/2028."], S_MAINT, True)])


def ex10():
    J = ["Juste", "Échéance au lieu de la date limite", "Coût incomplet", "Prix TTC au lieu de HT"]
    return EX(3, "Contrôler le tableau d'un collègue", "arlequin", "Nous sommes le 5 avril 2027. Rayan a rempli le tableau de suivi, mais la responsable a un doute. Tu vérifies chaque ligne.",
        [tab("Les contrats (exacts)", ["Contrat", "Échéance", "Préavis", "Prix"], [["Extincteurs", "30/09/2027", "1 mois", "210 € HT par an"], ["Logiciel de paie", "31/10/2027", "2 mois", "75 € HT par mois"], ["Copieur", "31/12/2027", "3 mois", "90 € HT par mois + 25 € HT de pages par mois"], ["Alarme", "31/07/2027", "1 mois", "480 € TTC par an (TVA à 20 %)"]], True), tab("Le tableau de Rayan", ["Contrat", "Date limite", "Coût annuel HT"], [["Extincteurs", "31/08/2027", "210 €"], ["Logiciel de paie", "31/10/2027", "900 €"], ["Copieur", "30/09/2027", "1 080 €"], ["Alarme", "30/06/2027", "480 €"]], True)],
        [choix("Contrôler un tableau", "Le contrôle", "Trouve l'erreur de chaque ligne.", ["Contrat", "Ton avis"], [("Extincteurs", J[0]), ("Logiciel de paie", J[1]), ("Copieur", J[2]), ("Alarme", J[3])], J, A_LIM + " " + A_AN, ["Logiciel de paie : il a recopié l'échéance.", "Copieur : il a oublié les pages.", "Alarme : le prix est TTC."], S_PIEGES, True),
         P("Corriger", "Le tableau corrigé", "Écris les bonnes valeurs.", ["Contrat", "Date limite", "Coût annuel HT (€)"], [["Extincteurs", DT(fm(2027, 8)), L(210, "a")], ["Logiciel de paie", DT(fm(2027, 8)), L(900, "b")], ["Copieur", DT(fm(2027, 9)), L(1380, "c")], ["Alarme", DT(fm(2027, 6)), L(400, "e")], ["Total", "", L(2890, a=1, b=1, c=1, e=1)]], A_LIM, ["Logiciel de paie : 31/10/2027 moins 2 mois = 31/08/2027 ; 75 × 12 = 900 €.", "Copieur : (90 + 25) × 12 = 1 380 €.", "Alarme : 480 ÷ 1,20 = 400 €.", "210 + 900 + 1 380 + 400 = 2 890 €."], S_EX, True),
         P("Partager l'information", "Le conseil à Rayan", "Complète.", ["Phrase", "À compléter"], [["Avec la date de Rayan, le logiciel de paie aurait été… pour un an.", C("reconduit", ["reconduit", "remboursé", "résilié"])], ["Je programme une alerte dans l'agenda…", C("partagé", ["partagé", "personnel", "papier"])], ["Alerte du logiciel de paie (jj/mm/aaaa)", DT(date(2027, 8, 1))]], A_LIM, ["Résilier le 31 octobre aurait été trop tard.", "Alerte : 1er jour du mois de la date limite."], S_REGLES, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
