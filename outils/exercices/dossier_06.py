"""Dossier 6 · Mettre à disposition des plannings d'activité actualisés : 10 exercices à compléter.
Méthode : cours D6. Entreprises, commandes et dates inventées (dates de 2027 sans jour férié)."""
from commun import *

COMPETENCE = "2.1.5"
S_VOCA = "D6 · Fiche élève, partie 1 « Le vocabulaire »"
S_GANTT = "D6 · Fiche élève, partie 2 « Construire un diagramme de Gantt »"
S_ACTU = "D6 · Fiche élève, partie 3 « Actualiser et diffuser le planning »"
S_PIEGES = "D6 · Fiche élève, partie 4 « Les pièges à éviter »"
A_OUV = "On compte en jours ouvrés, du lundi au vendredi. Le jour du début compte pour 1. On saute le samedi et le dimanche."
A_PLACE = "Une tâche sans tâche antérieure commence le premier jour. Les autres commencent le jour ouvré après la fin de leur dernière tâche antérieure."
A_MARGE = "Marge = jours ouvrés libres entre la fin de la tâche et le début de la suivante. Une tâche sans marge est critique : son retard retarde tout."
A_ALEA = "Retard ≤ marge : la date de fin ne change pas. Sinon, on décale les tâches suivantes, en jours ouvrés."
A_DIFF = "Un planning diffusé porte une date et un numéro de version. On écrit « absent », jamais le motif : une raison médicale est une donnée de santé."


def plan(taches, debut, retard=None):
    """taches : {code: (nom, durée, [antérieures])}. Renvoie {code: (début, fin, marge)} et la fin du projet."""
    retard = retard or {}
    deb, fin = {}, {}
    for k, (n, d, ant) in taches.items():
        deb[k] = max([fin[a] + 1 for a in ant], default=0)
        fin[k] = deb[k] + d + retard.get(k, 0) - 1
    der = max(fin.values())
    tard = {}
    for k in reversed(list(taches)):
        suiv = [tard[s] - (taches[s][1] + retard.get(s, 0)) for s in taches if k in taches[s][2]]
        tard[k] = min(suiv, default=der)
    return {k: (ouvre(debut, deb[k]), ouvre(debut, fin[k]), tard[k] - fin[k]) for k in taches}, ouvre(debut, der)


def jours(debut, fin):
    """Tous les jours, week-ends compris (pièges)."""
    return [lettres(debut + timedelta(i), True) for i in range((fin - debut).days + 1)]


def doc_taches(t, titre="Les tâches"):
    return tab(titre, ["Code", "Tâche", "Durée (jours)", "Antérieures"], [[k, n, d, ", ".join(a) or "—"] for k, (n, d, a) in t.items()])


def P_dates(t, debut, titre="Le planning", retard=None, fixe=(), consigne="Donne le premier et le dernier jour de chaque tâche."):
    r, fin = plan(t, debut, retard)
    o = jours(debut, ouvre(fin, 2))
    lg, ex_ = [], []
    for k, (n, d, a) in t.items():
        x, y, m = r[k]
        lg.append([f"{k} · {n}"] + ([lettres(x, True), lettres(y, True)] if k in fixe else [C(lettres(x, True), o, True), C(lettres(y, True), o, True)]))
        dd = d + (retard or {}).get(k, 0)
        ex_.append(f"{k} ({dd} jour{'s' if dd > 1 else ''}) : " + (f"après {(', '.join(a[:-1]) + ' et ' if a[1:] else '') + a[-1]}, " if a else "dès le premier jour, ") + (f"du {lettres(x, True)} au {lettres(y, True)}." if x != y else f"le {lettres(x, True)}."))
    return P("Placer les tâches", titre, consigne, ["Tâche", "Début", "Fin"], lg, A_PLACE + " " + A_OUV, ex_, S_GANTT, True)


def P_marge(t, debut, titre="Les marges", retard=None):
    r, fin = plan(t, debut, retard)
    return P("Marge et tâche critique", titre, "Calcule la marge de chaque tâche, en jours ouvrés. Est-elle critique ?", ["Tâche", "Marge (jours)", "Critique ?"],
             [[f"{k} · {t[k][0]}", N(r[k][2]), C("Non" if r[k][2] else "Oui", OUI_NON, True)] for k in t], A_MARGE,
             [f"{k} finit le {lettres(r[k][1], True)} : elle a {r[k][2]} jour{'s' if r[k][2] > 1 else ''} de marge." for k in t if r[k][2]] + ["Les autres tâches s'enchaînent sans jour libre : elles sont critiques."], S_GANTT, True)


def ex1():
    d = [("Poncer les étagères", date(2027, 6, 9), 2), ("Vernir", date(2027, 6, 10), 3), ("Préparer les colis", date(2027, 6, 11), 2), ("Imprimer les notices", date(2027, 6, 7), 5), ("Monter les meubles", date(2027, 6, 15), 6)]
    o = jours(date(2027, 6, 7), date(2027, 6, 24))
    lg, ex_ = [], []
    for n, x, k in d:
        y = ouvre(x, k - 1)
        lg.append([n, lettres(x, True), str(k), C(lettres(y, True), o, True)])
        ex_.append(f"{n} : {k} jours ouvrés à partir du {lettres(x, True)}, fin le {lettres(y, True)}.")
    return EX(1, "Compter en jours ouvrés", "morvan", "L'atelier travaille du lundi au vendredi. Tu calcules quand chaque tâche sera finie.", [],
        [P("Jours ouvrés", "La date de fin", "Trouve le dernier jour de travail de chaque tâche.", ["Tâche", "Début", "Durée (jours)", "Dernier jour"], lg, A_OUV, ex_, S_PIEGES, True),
         vf("Jours ouvrés", [("On compte le samedi dans la durée d'une tâche.", 0), ("Une tâche d'un jour commence et finit le même jour.", 1), ("Le jour ouvré après le vendredi 11 juin est le lundi 14 juin.", 1), ("On compte les jours fériés comme des jours ouvrés.", 0)], A_OUV, ["Jour ouvré : jour de travail, du lundi au vendredi, hors jours fériés."], S_VOCA)])


def ex2():
    T = ["Tâche antérieure", "Tâche critique", "Marge", "Aléa", "Diagramme de Gantt", "Agenda partagé", "Actualiser"]
    return EX(1, "Les mots du planning", "sport", "Avant de te confier le planning du magasin, on vérifie que tu parles le même langage que l'équipe.", [],
        [choix("Vocabulaire", "Le vocabulaire", "Choisis le terme qui correspond. Chaque terme sert une seule fois.", ["Définition", "Terme"], [("Tâche à finir avant qu'une autre commence", T[0]), ("Tâche dont le retard retarde toute la commande", T[1]), ("Jours de retard possibles sans changer la date de fin", T[2]), ("Événement imprévu : retard, absence, panne", T[3]), ("Tableau : tâches en lignes, jours en colonnes", T[4]), ("Outil en ligne où chacun voit le même planning", T[5]), ("Mettre le planning à jour après un imprévu", T[6])], T,
               "Critique : aucune marge. Antérieure : avant.", ["Une tâche critique n'a pas de marge : chaque jour de retard décale la fin."], S_VOCA),
         choix("Diffuser un planning", "Ce que l'on écrit", "Peut-on l'écrire sur un planning partagé ?", ["Mention", "Oui ou non ?"], [("Version 2 du 14 juin 2027", "Oui"), ("Lina : absente", "Oui"), ("Lina : arrêt maladie", "Non"), ("Lina remplacée par Omar", "Oui"), ("Lina opérée du genou", "Non")], OUI_NON, A_DIFF, ["Le motif d'une absence est une donnée de santé, protégée par le RGPD.", "La version et la date disent quel planning est le bon."], S_PIEGES, True)])


def ex3():
    t = {"A": ("Commander les fleurs", 2, []), "B": ("Imprimer les affiches", 1, []), "C": ("Installer le stand", 2, ["A", "B"]), "D": ("Ouvrir la vente", 1, ["C"])}
    deb = date(2027, 6, 7)
    r, fin = plan(t, deb)
    js = [ouvre(deb, i) for i in range(6)]

    def case(k, j):
        on = r[k][0] <= j <= r[k][1]
        c = X("x", "■", "1") if on else {"t": "x", "r": None}
        c["court"] = 2
        return c
    ab = ["lu", "ma", "me", "je", "ve"]
    return EX(1, "Dessiner un diagramme de Gantt", "opale", "La jardinerie prépare une vente spéciale. Tout commence le lundi 7 juin. Tu dessines le planning.", [doc_taches(t)],
        [P("Diagramme de Gantt", "Le diagramme", "Écris x dans chaque jour travaillé. Laisse vides les autres cases.", ["Tâche"] + [f"{ab[j.weekday()]} {j.day}" for j in js], [[k] + [case(k, j) for j in js] for k in t], A_PLACE,
           ["A : lundi 7 et mardi 8. B : lundi 7.", "C attend A et B : la dernière finit le mardi 8, donc C commence le mercredi 9 et finit le jeudi 10.", "D : vendredi 11. Le lundi 14 reste vide."], S_GANTT),
         P("Lire un Gantt", "Lire le planning", "Réponds à partir de ton diagramme.", ["Question", "Réponse"], [["Dernier jour du projet", C(lettres(fin, True), jours(deb, date(2027, 6, 14)), True)], ["Tâche qui a une marge", C("B", ["A", "B", "C", "D"], True)], ["Sa marge, en jours", N(1)], ["Si B a 1 jour de retard, la vente est-elle retardée ?", C("Non", OUI_NON, True)]], A_MARGE,
           ["B finit le lundi 7, C commence le mercredi 9 : le mardi 8 est libre, B a 1 jour de marge.", "1 jour de retard pour 1 jour de marge : la fin ne change pas."], S_GANTT, True)])


T4 = {"A": ("Recevoir le papier", 2, []), "B": ("Préparer les fichiers", 4, []), "C": ("Imprimer les catalogues", 3, ["A", "B"]), "D": ("Relier", 2, ["C"]), "E": ("Livrer le client", 1, ["D"])}


def ex4():
    deb = date(2027, 9, 6)
    r, fin = plan(T4, deb)
    return EX(2, "Construire le planning d'une commande", "graphea", "Un client commande 5 000 catalogues, à livrer au plus tard le vendredi 24 septembre 2027. Le travail commence le lundi 6 septembre.", [doc_taches(T4)],
        [P_dates(T4, deb),
         P("Respecter un délai", "Le délai", "Le délai du client est-il tenu ?", ["Question", "Réponse"], [["Date de livraison prévue", C(lettres(fin, True), jours(date(2027, 9, 13), date(2027, 9, 24)), True)], ["Le délai est-il respecté ?", C("Oui", OUI_NON, True)], ["Tâches qui commencent le premier jour", C("A et B", ["A seulement", "A et B", "A, B et C"], True)], ["Pourquoi C attend-elle B ?", C("B finit après A", ["B finit après A", "B est plus courte", "B n'a pas de tâche antérieure"])]],
           "Compare la date de fin avec la date limite.", [f"Fin : {lettres(fin, True)}, avant le vendredi 24 septembre.", "C a deux tâches antérieures : elle attend la dernière finie, B."], S_GANTT, True)])


def ex5():
    t = {"A": ("Recevoir le cacao", 3, []), "B": ("Recevoir les boîtes", 1, []), "C": ("Fabriquer les chocolats", 4, ["A"]), "D": ("Imprimer les étiquettes", 2, []), "E": ("Mettre en boîte", 2, ["B", "C", "D"]), "F": ("Expédier", 1, ["E"])}
    deb = date(2027, 11, 15)
    r, fin = plan(t, deb)
    return EX(2, "Trouver les tâches critiques", "maelle", "Commande de Noël : la fabrication commence le lundi 15 novembre 2027. La gérante veut savoir quelles tâches surveiller de près.", [doc_taches(t)],
        [P_dates(t, deb), P_marge(t, deb),
         P("Tâche critique", "Le conseil", "Réponds à la gérante.", ["Question", "Réponse"], [["Dernier jour du projet", C(lettres(fin, True), jours(date(2027, 11, 22), ouvre(fin, 2)), True)], ["Quelle livraison surveiller en premier ?", C("Le cacao", ["Le cacao", "Les boîtes", "Les étiquettes"])]], "La plus urgente à surveiller est celle qui n'a aucune marge.", ["Le cacao (A) est critique : un jour de retard décale toute la commande."], S_VOCA)])


def ex6():
    t = {"A": ("Recevoir les cadres", 4, []), "B": ("Recevoir les roues", 2, []), "C": ("Assembler les vélos", 3, ["A", "B"]), "D": ("Contrôler", 1, ["C"]), "E": ("Livrer le club", 1, ["D"])}
    deb = date(2027, 6, 14)
    r, fin = plan(t, deb)
    al = [("Les roues arrivent avec 1 jour de retard.", {"B": 1}), ("Les roues arrivent avec 3 jours de retard.", {"B": 3}), ("Les cadres arrivent avec 1 jour de retard.", {"A": 1}), ("Le contrôle prend 2 jours au lieu de 1.", {"D": 1})]
    fins = [plan(t, deb, x)[1] for _, x in al]
    o = jours(ouvre(fin, -0), ouvre(fin, 4))
    return EX(2, "Quatre imprévus, quel effet ?", "barnier", "Un club de cyclisme attend ses vélos. Le planning démarre le lundi 14 juin 2027. Tu étudies quatre imprévus, un par un, en repartant à chaque fois du planning de départ.", [doc_taches(t)],
        [P("Marge", "Le planning de départ", "Trouve la date de fin et la marge des roues.", ["Question", "Réponse"], [["Livraison du club (E)", C(lettres(fin, True), jours(date(2027, 6, 21), date(2027, 6, 30)), True)], ["Marge des roues (B), en jours", N(r["B"][2])]], A_PLACE + " " + A_MARGE,
           ["Cadres : du 14 au 17 juin. Roues : 14 et 15 juin. Assemblage : du 18 au 22 juin. Contrôle : 23 juin. Livraison : 24 juin.", "Roues finies le mardi 15, assemblage le vendredi 18 : 2 jours libres, le 16 et le 17."], S_GANTT),
         P("Aléa", "L'effet de chaque imprévu", "La livraison change-t-elle ? À quelle date aura-t-elle lieu ?", ["Imprévu", "Livraison retardée ?", "Nouvelle date"], [[n, C("Oui" if f > fin else "Non", OUI_NON, True), C(lettres(f, True), o, True)] for (n, _), f in zip(al, fins)], A_ALEA,
           ["1 jour de retard ≤ 2 jours de marge : rien ne change.", "3 jours de retard pour 2 jours de marge : 3 − 2 = 1 jour de retard à la fin.", "Les cadres et le contrôle sont critiques : 1 jour de retard à la fin."], S_ACTU, True)])


def ex7():
    t = {"A": ("Couper les tissus", 2, []), "B": ("Coudre les costumes", 4, ["A"]), "C": ("Livrer les boutons", 3, []), "D": ("Poser les boutons", 1, ["B", "C"]), "E": ("Livrer le théâtre", 1, ["D"])}
    deb = date(2027, 3, 1)
    r, fin = plan(t, deb)
    ret = {"B": 2}
    r2, fin2 = plan(t, deb, ret)
    return EX(2, "Une absence à l'atelier", "arlequin", "Le théâtre attend ses costumes au plus tard le jeudi 11 mars 2027. Le lundi 1er mars, tu apprends que Sonia, la couturière, sera absente deux jours pendant la couture.",
        [doc_taches(t), txt("Le message de la responsable", "« Sonia est en arrêt maladie les 4 et 5 mars. Omar sait coudre, il peut la remplacer. Mets le planning à jour et diffuse-le. »")],
        [P_dates(t, deb, "Le planning de départ (version 1)"), P_dates(t, deb, "Sans remplacement", ret, ("A", "C"), "La couture dure 2 jours de plus. Recalcule les tâches décalées."),
         P("Actualiser", "La solution", "Réponds.", ["Question", "Réponse"], [["Jours ouvrés de retard sans remplacement", N(2)], ["Le délai serait-il tenu sans remplacement ?", C("Oui" if fin2 <= date(2027, 3, 11) else "Non", OUI_NON, True)], ["Avec Omar, date de livraison", C(lettres(fin, True), jours(date(2027, 3, 8), date(2027, 3, 16)), True)], ["Que faut-il écrire sur le planning partagé ?", C("Sonia : absente, remplacée par Omar", ["Sonia : absente, remplacée par Omar", "Sonia : en arrêt maladie les 4 et 5 mars", "Rien, pour ne pas inquiéter l'équipe"])], ["Quelle mention ajouter avant de diffuser ?", C("Version 2 du 1er mars 2027", ["Version 2 du 1er mars 2027", "Version 1", "Planning définitif"])]],
           A_ALEA + " " + A_DIFF, [f"Sans remplacement, livraison le {lettres(fin2, True)} : le délai du jeudi 11 mars n'est pas tenu.", f"Omar remplace Sonia : la livraison reste le {lettres(fin, True)}.", "Le motif de l'absence ne regarde pas l'équipe."], S_ACTU, True)])


def ex8():
    t = {"A": ("Recevoir la farine", 2, []), "B": ("Recevoir les boîtes en métal", 5, []), "C": ("Cuire les biscuits", 3, ["A"]), "D": ("Contrôler la qualité", 1, ["C"]), "E": ("Mettre en boîte", 2, ["B", "D"]), "F": ("Étiqueter", 1, ["E"]), "G": ("Livrer le grossiste", 1, ["F"])}
    deb = date(2027, 10, 4)
    r, fin = plan(t, deb)
    return EX(3, "Le planning complet d'une commande", "lacombe", "Un grossiste commande 1 200 boîtes de biscuits, à livrer au plus tard le lundi 18 octobre 2027. Début du travail : lundi 4 octobre. Tu construis tout le planning, seul(e).", [doc_taches(t)],
        [P_dates(t, deb), P_marge(t, deb),
         P("Respecter un délai", "La réponse au grossiste", "Complète.", ["Question", "Réponse"], [["Date de livraison", C(lettres(fin, True), jours(date(2027, 10, 11), date(2027, 10, 20)), True)], ["Jours ouvrés d'avance sur la date limite", N(1)], ["Le grossiste avance sa date limite au jeudi 14. Le délai est-il tenu ?", C("Non", OUI_NON, True)]], "Compare la date de fin et la date limite, en jours ouvrés.", [f"Livraison le {lettres(fin, True)} : 1 jour ouvré d'avance sur le lundi 18.", "Avec une limite au jeudi 14, il manque 1 jour."], S_GANTT, True)])


def ex9():
    t = {"A": ("Recevoir les flacons", 3, []), "B": ("Préparer le savon liquide", 2, []), "C": ("Remplir les flacons", 2, ["A", "B"]), "D": ("Imprimer les étiquettes", 1, []), "E": ("Étiqueter et emballer", 2, ["C", "D"]), "F": ("Livrer les hôtels", 1, ["E"])}
    deb = date(2027, 6, 7)
    r, fin = plan(t, deb)
    ret = {"A": 1, "D": 3}
    r2, fin2 = plan(t, deb, ret)
    return EX(3, "Deux imprévus en même temps", "azur", "Un groupe d'hôtels attend 800 flacons au plus tard le jeudi 17 juin 2027. Le lundi 7 juin, deux nouvelles tombent. Tu actualises le planning et tu réponds à une collègue.",
        [doc_taches(t), lst("Les nouvelles du lundi 7 juin", "Verrerie Sud : « Les flacons auront 1 jour de retard. »", "L'imprimante à étiquettes est en panne : l'impression finira avec 3 jours de retard."), lst("Pour l'étape E, étiqueter et emballer", "Ce travail demande 14 heures en tout.", "Durée maximale de travail d'un salarié : 10 heures par jour.")],
        [P_marge(t, deb, "Les marges du planning de départ"), P_dates(t, deb, "Le planning version 2", ret, (), "Applique les deux retards et recalcule toutes les dates."),
         P("Effet des aléas", "L'effet des retards", "Analyse chaque nouvelle.", ["Question", "Réponse"], [["Le retard des flacons change-t-il la date de fin ?", C("Oui", OUI_NON, True)], ["Le retard des étiquettes change-t-il la date de fin ?", C("Non", OUI_NON, True)], ["Nouvelle date de livraison", C(lettres(fin2, True), jours(date(2027, 6, 14), date(2027, 6, 22)), True)], ["Le délai des hôtels est-il tenu ?", C("Oui" if fin2 <= date(2027, 6, 17) else "Non", OUI_NON, True)]], A_ALEA,
           ["Flacons : tâche critique, 1 jour de retard décale la fin de 1 jour.", "Étiquettes : 3 jours de retard, mais 4 jours de marge.", f"Livraison le {lettres(fin2, True)}."], S_ACTU, True),
         P("Durée de travail", "Une collègue propose…", "« Étiqueter et emballer, c'est 14 heures : Lucie peut tout faire en un seul jour. »", ["Question", "Réponse"], [["Est-ce possible ?", C("Non", OUI_NON, True)], ["Pourquoi ?", C("Un salarié ne peut pas travailler 14 h dans la journée", ["Un salarié ne peut pas travailler 14 h dans la journée", "Lucie n'aime pas ce travail", "Les étiquettes ne sont pas une tâche"])], ["À deux, combien d'heures chacun ?", N(7)]], "Durée maximale : 10 heures de travail par jour.", ["14 heures dépassent la durée maximale de 10 heures.", "À deux, 14 ÷ 2 = 7 heures chacun : c'est possible."], S_PIEGES, True)])


def ex10():
    t = {"A": ("Recevoir les pièces", 2, []), "B": ("Démonter les moteurs", 3, []), "C": ("Remonter les moteurs", 3, ["A", "B"]), "D": ("Tester", 1, ["C"]), "E": ("Rendre les véhicules", 1, ["D"])}
    deb = date(2027, 9, 6)
    r, fin = plan(t, deb)
    J = ["Juste", "Faux"]
    return EX(3, "Corriger le planning d'un collègue", "montel", "Le garage révise les camionnettes d'un client. Marius a affiché un planning, mais les mécaniciens ne comprennent plus rien. Le travail commence le lundi 6 septembre 2027.",
        [doc_taches(t), tab("Le planning affiché par Marius", ["Tâche", "Début", "Fin"], [["A", "lundi 6 septembre", "mardi 7 septembre"], ["B", "lundi 6 septembre", "mercredi 8 septembre"], ["C", "mercredi 8 septembre", "vendredi 10 septembre"], ["D", "samedi 11 septembre", "samedi 11 septembre"], ["E", "dimanche 12 septembre", "dimanche 12 septembre"]], True), lst("Les mentions du planning", "« Yanis : opération du dos »", "Pas de date, pas de numéro de version")],
        [choix("Contrôler un planning", "Juste ou faux ?", "Contrôle chaque élément.", ["Élément", "Ton avis"], [("Les dates de A", "Juste"), ("Les dates de B", "Juste"), ("Le début de C, le mercredi 8", "Faux"), ("Le test D, le samedi 11", "Faux"), ("La mention sur Yanis", "Faux"), ("L'absence de version", "Faux")], J, A_PLACE + " " + A_DIFF,
               ["C attend A et B : B finit le mercredi 8, donc C commence le jeudi 9.", "On ne travaille pas le samedi et le dimanche.", "Le motif de l'absence est une donnée de santé."], S_PIEGES, True),
         P_dates(t, deb, "Le planning corrigé"),
         P("Diffuser un planning", "Avant d'afficher", "Complète le planning corrigé.", ["Question", "Réponse"], [["Ce que l'on écrit pour Yanis", C("Yanis : absent", ["Yanis : absent", "Yanis : opération du dos", "Yanis : malade"])], ["Date à laquelle le client récupère ses véhicules", C(lettres(fin, True), jours(date(2027, 9, 10), date(2027, 9, 21)), True)], ["Numéro de la nouvelle version, si l'ancienne est la version 1", N(2)], ["Où diffuser pour que chacun voie la même version ?", C("Dans l'agenda partagé", ["Dans l'agenda partagé", "Dans un carnet personnel", "Dans un message à une seule personne"])]],
           A_DIFF, [f"Fin : {lettres(fin, True)}.", "Date et version : chacun sait quel planning est le bon."], S_ACTU, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
