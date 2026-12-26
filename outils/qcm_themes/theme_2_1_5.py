"""Thème 2.1.5 · Mettre à disposition des plannings d'activité actualisés (D6)."""
import datetime as dt
from commun import Q, distincts, choisir_extras

COMPETENCE = "2.1.5"

S_VOCA = "D6 · Fiche élève, partie 1 « Le vocabulaire »"
S_GANTT = "D6 · Fiche élève, partie 2 « Construire un diagramme de Gantt »"
S_ACTU = "D6 · Fiche élève, partie 3 « Actualiser et diffuser le planning »"
S_PIEGES = "D6 · Fiche élève, partie 4 « Les pièges à éviter »"
S_PHRASES = "D6 · Fiche professeur, « Les 3 phrases clés »"

FERIES_2027 = {dt.date(2027, 1, 1), dt.date(2027, 3, 29), dt.date(2027, 5, 1), dt.date(2027, 5, 8), dt.date(2027, 5, 6),
               dt.date(2027, 5, 17), dt.date(2027, 7, 14), dt.date(2027, 8, 15), dt.date(2027, 11, 1), dt.date(2027, 11, 11),
               dt.date(2027, 12, 25)}
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


def fr(d):
    j = "1er" if d.day == 1 else str(d.day)
    return f"{JOURS[d.weekday()]} {j} {MOIS[d.month - 1]}"


def jours_ouvres(debut, n):
    """Liste des n jours ouvrés à partir de debut (inclus)."""
    res, d = [], debut
    while len(res) < n:
        if d.weekday() < 5 and d not in FERIES_2027:
            res.append(d)
        d += dt.timedelta(days=1)
    return res


# Structure (celle du cours) : A et B sans antériorité ; C après A ; D après B et C ; E après D ; F après E ; G après F.
# entreprise, secteur, commande (client, quantité, produit), noms des tâches A à G, durées A à G,
# date de début (lundi), décalage de la date limite par rapport à la fin (0 = pile, 1 = un jour d'avance, -1 = en retard),
# salarié absent (prénom), responsable
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", ("l'hôtel Belvédère", 40, "tables de chevet"),
     ["Livraison du bois", "Livraison du vernis", "Découpe des pièces", "Vernissage et séchage", "Assemblage", "Contrôle qualité", "Livraison au client"],
     [3, 2, 2, 2, 1, 1, 1], dt.date(2027, 3, 1), 0, "Hugo", "Mme Collin"),
    ("Biscuiterie Lacombe", "biscuiterie", ("l'épicerie Au Bon Panier", 2000, "sachets de sablés"),
     ["Livraison de la farine", "Livraison des sachets", "Pétrissage et façonnage", "Cuisson et refroidissement", "Mise en sachets", "Contrôle qualité", "Livraison au client"],
     [2, 4, 1, 2, 1, 1, 1], dt.date(2027, 6, 7), 1, "Léa", "M. Aubert"),
    ("Textiles Arlequin", "atelier de couture", ("le club de judo de Valence", 120, "sacs de sport"),
     ["Livraison du tissu", "Livraison des fermetures", "Découpe du tissu", "Couture", "Finitions", "Contrôle qualité", "Livraison au client"],
     [3, 3, 2, 3, 1, 1, 1], dt.date(2027, 9, 6), 0, "Samir", "Mme Benoît"),
    ("Céramiques Volane", "atelier de poterie", ("le restaurant Le Pressoir", 300, "assiettes"),
     ["Livraison de l'argile", "Livraison des émaux", "Façonnage", "Émaillage et cuisson", "Refroidissement", "Contrôle qualité", "Livraison au client"],
     [2, 2, 3, 2, 1, 1, 1], dt.date(2027, 10, 4), -1, "Jade", "M. Rivière"),
    ("Menuiserie Vasseur", "menuiserie", ("la mairie de Saint-Omer", 25, "bancs publics"),
     ["Livraison du chêne", "Livraison de la lasure", "Rabotage des planches", "Lasure et séchage", "Montage", "Contrôle qualité", "Livraison au client"],
     [4, 2, 2, 2, 2, 1, 1], dt.date(2027, 2, 1), 1, "Nicolas", "Mme Vasseur"),
    ("Savonnerie Azur", "savonnerie artisanale", ("la boutique Les Senteurs", 800, "savons"),
     ["Livraison des huiles", "Livraison des boîtes", "Préparation de la pâte", "Moulage et séchage", "Découpe", "Contrôle qualité", "Livraison au client"],
     [2, 5, 1, 3, 1, 1, 1], dt.date(2027, 1, 11), 0, "Clara", "Mme Ferrand"),
    ("Cycles Barnier", "atelier de vélos", ("l'office de tourisme d'Annecy", 30, "vélos de location"),
     ["Livraison des cadres", "Livraison des roues", "Préparation des cadres", "Montage des roues", "Réglages", "Contrôle qualité", "Livraison au client"],
     [3, 1, 2, 2, 1, 1, 1], dt.date(2027, 6, 14), 0, "Yanis", "Mme Okafor"),
    ("Chocolaterie Maëlle", "chocolaterie", ("le comité d'entreprise Solveo", 500, "ballotins"),
     ["Livraison du cacao", "Livraison des ballotins", "Tempérage", "Moulage et refroidissement", "Mise en ballotins", "Contrôle qualité", "Livraison au client"],
     [2, 3, 2, 2, 1, 1, 1], dt.date(2027, 12, 6), 1, "Inès", "Mme Haddad"),
    ("Imprimerie Graphéa", "imprimerie", ("le festival Rock'n Loire", 5000, "affiches"),
     ["Livraison du papier", "Livraison des encres", "Préparation des fichiers", "Impression et séchage", "Massicotage", "Contrôle qualité", "Livraison au client"],
     [3, 2, 1, 2, 1, 1, 1], dt.date(2027, 9, 13), -1, "Lucas", "Mme Nguyen"),
    ("Atelier Cuir Marin", "maroquinerie", ("l'hôtel Les Mouettes", 60, "porte-clés en cuir"),
     ["Livraison du cuir", "Livraison des anneaux", "Découpe du cuir", "Teinture et séchage", "Assemblage", "Contrôle qualité", "Livraison au client"],
     [2, 6, 2, 2, 1, 1, 1], dt.date(2027, 10, 11), 0, "Manon", "Mme Roche"),
]

ANT = {"A": [], "B": [], "C": ["A"], "D": ["B", "C"], "E": ["D"], "F": ["E"], "G": ["F"]}
LETTRES = "ABCDEFG"


def planifier(durees, debut):
    """Renvoie pour chaque tâche (indice du 1er jour ouvré, indice du dernier) et la liste des jours ouvrés."""
    total = sum(durees) + 10
    jours = jours_ouvres(debut, total)
    deb, fin = {}, {}
    for k, l in enumerate(LETTRES):
        d0 = max([fin[a] + 1 for a in ANT[l]] or [0])
        deb[l], fin[l] = d0, d0 + durees[k] - 1
    return deb, fin, jours


def marges(durees, debut):
    deb, fin, _ = planifier(durees, debut)
    fin_projet = fin["G"]
    succ = {l: [m for m in LETTRES if l in ANT[m]] for l in LETTRES}
    tard = {}
    for l in reversed(LETTRES):
        tard[l] = min([deb[m] - 1 for m in succ[l]] or [fin_projet])
    return {l: tard[l] - fin[l] for l in LETTRES}


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, (client, qte, produit), taches, durees, debut, avance, absent, resp = e
        absent_e = "absente" if absent in ("Léa", "Jade", "Clara", "Inès", "Manon") else "absent"
        assert debut.weekday() == 0
        deb, fin, jours = planifier(durees, debut)
        for d in jours[:fin["G"] + 4]:
            assert d not in FERIES_2027
        m = marges(durees, debut)
        date_fin = jours[fin["G"]]
        limite = jours[fin["G"] + avance] if avance >= 0 else jours[fin["G"] - 1]
        tenu = date_fin <= limite
        critiques = [l for l in LETTRES if m[l] == 0]
        non_crit = [l for l in LETTRES if m[l] > 0]
        assert len(non_crit) >= 1, nom
        lignes = [f"{l} · {taches[k]} · {durees[k]} j · après {', '.join(ANT[l]) or '—'}" for k, l in enumerate(LETTRES)]
        donnees = [["Commande", f"{qte} {produit} pour {client}"],
                   ["Début", fr(debut)],
                   ["Date limite de livraison", fr(limite)],
                   ["Tâches (durée en jours ouvrés, tâches antérieures)", lignes]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. {client[0].upper() + client[1:]} commande {qte} {produit}. "
                    f"{resp} te demande de construire le planning en jours ouvrés (du lundi au vendredi), puis de l'actualiser.")

        # 1. début de D
        bon_d = fr(jours[deb["D"]])
        q_debut_d = Q("Tâches antérieures",
                      f"La tâche D ({taches[3].lower()}) attend B et C. Quel jour commence-t-elle ?",
                      bon_d,
                      distincts(bon_d, [fr(jours[fin["B"] + 1]), fr(jours[fin["C"] + 1]), fr(jours[deb["D"] + 1]),
                                        fr(jours[deb["D"] - 1]), fr(debut + dt.timedelta(days=deb["D"])), fr(jours[deb["D"] + 2]), fr(jours[deb["D"] - 2])]),
                      f"Une tâche commence quand toutes ses tâches antérieures sont finies : B finit le {fr(jours[fin['B']])}, "
                      f"C le {fr(jours[fin['C']])}. D commence le {bon_d}, après la dernière finie.",
                      S_GANTT)
        # 2. date de fin
        bon_fin = fr(date_fin)
        calendaire = debut + dt.timedelta(days=fin["G"])
        q_fin = Q("Date de fin",
                  "Construis le diagramme de Gantt. Quel jour la commande est-elle livrée (fin de G) ?",
                  bon_fin,
                  distincts(bon_fin, [fr(calendaire), fr(jours[fin["G"] - 1]), fr(jours[fin["G"] + 1]),
                                      fr(jours[sum(durees) - 1]), fr(jours[fin["G"] + 2])]),
                  f"En plaçant chaque tâche après ses tâches antérieures et en sautant les week-ends, G finit le {bon_fin}. "
                  "Piège : compter le samedi et le dimanche.",
                  S_GANTT)
        # 3. délai tenu
        if tenu:
            bonne = (f"Oui : livraison le {bon_fin}, " +
                     ("pile à la date limite" if date_fin == limite else f"avant la date limite du {fr(limite)}"))
            faux = [f"Non : livraison le {fr(jours[fin['G'] + max(avance, 0) + 1])}, après la date limite du {fr(limite)}",
                    "Impossible à savoir : le planning ne compte pas les week-ends", "Oui, mais seulement si on travaille le samedi"]
        else:
            bonne = f"Non : livraison le {bon_fin}, après la date limite du {fr(limite)}"
            faux = [f"Oui : livraison avant le {fr(limite)}", "Oui, de justesse, car le samedi compte",
                    "Impossible à savoir sans les week-ends"]
        q_tenu = Q("Délai", f"Le délai demandé par {client} est-il tenu ?", bonne, faux,
                   "On compare la date de fin du Gantt avec la date limite du client.", S_GANTT)
        # 4. marge d'une tâche non critique
        nc = non_crit[0]
        k_nc = LETTRES.index(nc)
        q_marge = Q("Marge",
                    f"Combien de jours de marge a la tâche {nc} ({taches[k_nc].lower()}) ?",
                    f"{m[nc]} jour{'s' if m[nc] > 1 else ''}",
                    distincts(f"{m[nc]} jour{'s' if m[nc] > 1 else ''}", [f"{x} jour{'s' if x > 1 else ''}" for x in
                                                                         (0, m[nc] + 1, m[nc] - 1, m[nc] + 2, durees[k_nc]) if x >= 0]),
                    f"{nc} finit le {fr(jours[fin[nc]])} ; la tâche suivante ne commence que le {fr(jours[fin[nc] + m[nc] + 1])}. "
                    f"Il y a {m[nc]} jour(s) ouvré(s) de marge : ce retard ne change pas la date de fin.",
                    S_GANTT)
        # 5. tâches critiques
        bon_crit = ", ".join(critiques)
        autres = [", ".join(LETTRES), ", ".join(non_crit + ["E", "F", "G"]), "Aucune : toutes ont une marge",
                  ", ".join(c for c in critiques if c not in "AB"), ", ".join(sorted(set(critiques) ^ {"A", "B"}))]
        q_crit = Q("Tâches critiques",
                   "Quelles sont les tâches critiques (sans marge) ?",
                   bon_crit,
                   distincts(bon_crit, autres),
                   f"Une tâche critique n'a aucun jour de marge : son retard retarde toute la commande. Ici : {bon_crit}.",
                   S_VOCA)
        # 6. aléa sur la tâche non critique
        retard = m[nc] if i % 2 == 0 else m[nc] + 1
        d2 = list(durees)
        d2[k_nc] += retard
        _, fin2, jours2 = planifier(d2, debut)
        nouvelle_fin = jours2[fin2["G"]]
        if retard <= m[nc]:
            bonne = f"Non : {retard} jour{'s' if retard > 1 else ''} de retard ≤ {m[nc]} jour{'s' if m[nc] > 1 else ''} de marge, la fin reste le {bon_fin}"
        else:
            bonne = f"Oui : le retard dépasse la marge d'un jour, la fin passe au {fr(nouvelle_fin)}"
        faux_alea = distincts(bonne, [
            f"Oui : tout retard retarde la commande, la fin passe au {fr(jours[fin['G'] + retard])}",
            f"Non : {retard} jour{'s' if retard > 1 else ''} de retard ≤ {m[nc]} jour{'s' if m[nc] > 1 else ''} de marge, la fin reste le {bon_fin}",
            f"Oui : le retard dépasse la marge d'un jour, la fin passe au {fr(jours[fin['G'] + 1])}",
            f"Non : seule la tâche G compte",
        ])
        q_alea = Q("Aléa et marge",
                   f"Aléa : la tâche {nc} ({taches[k_nc].lower()}) prend {retard} jour{'s' if retard > 1 else ''} de retard. La date de fin change-t-elle ?",
                   bonne, faux_alea,
                   "Si le retard est plus petit ou égal à la marge, la date de fin ne change pas. Sinon, on décale les tâches suivantes en jours ouvrés.",
                   S_PHRASES)
        # 7. absence sur une tâche critique : la tâche dure 2 jours de plus
        tc = "C" if m["C"] == 0 else "D"
        k_tc = LETTRES.index(tc)
        d3 = list(durees)
        d3[k_tc] += 2
        _, fin3, jours3 = planifier(d3, debut)
        fin_abs = jours3[fin3["G"]]
        jabs = [jours[deb[tc]], jours[deb[tc] + 1]]
        q_abs = Q("Actualiser le planning",
                  f"{absent}, qui fait la tâche {tc} ({taches[k_tc].lower()}), est {absent_e} le {fr(jabs[0])} et le {fr(jabs[1])} : "
                  f"la tâche dure 2 jours de plus. Sans solution, quand la commande est-elle livrée ?",
                  fr(fin_abs),
                  distincts(fr(fin_abs), [bon_fin, fr(date_fin + dt.timedelta(days=2)), fr(jours[fin["G"] + 1]), fr(jours[fin["G"] + 3])]),
                  f"{tc} est critique (aucune marge) : 2 jours de retard décalent toutes les tâches suivantes de 2 jours ouvrés. "
                  f"Fin : {fr(fin_abs)} au lieu du {bon_fin}.",
                  S_ACTU)
        # pool
        q_rgpd = Q("Diffuser le planning",
                   f"{absent} est en arrêt maladie. Qu'écris-tu sur le planning partagé avec toute l'équipe ?",
                   f"« {absent} : {absent_e} », sans le motif",
                   [f"« {absent} : arrêt maladie »", f"« {absent} : malade, retour incertain »", "Rien : on efface son nom"],
                   "Un arrêt maladie est une donnée de santé, protégée par le RGPD : on écrit « absent » ou « absente », jamais le motif.",
                   S_PIEGES)
        q_version = Q("Diffuser le planning",
                      f"{resp} veut diffuser le planning actualisé. Que doit-il comporter ?",
                      "Une date et un numéro de version (« Version 2 du " + fr(debut).split(" ", 1)[1] + " »)",
                      ["Seulement le nom de l'entreprise et celui de la personne qui l'a préparé", "La liste des absences avec leurs motifs",
                       "Rien de plus : tout le monde sait que c'est le dernier planning envoyé"],
                      "Un planning diffusé a une date et une version : chacun sait quelle version est la bonne. "
                      "On le diffuse aux personnes concernées, dans l'agenda ou l'espace partagé.",
                      S_ACTU)
        q_10h = Q("Solution légale",
                  f"Pour rattraper un retard, un collègue propose de faire travailler {absent} 12 heures par jour. Qu'en penses-tu ?",
                  "Impossible : 10 heures par jour au maximum",
                  ["Possible, si le salarié est d'accord et mieux payé", "Possible, mais seulement le samedi",
                   "Possible : la loi ne fixe pas de durée maximale"],
                  "La solution proposée doit être possible et légale : 10 heures de travail par jour au maximum. "
                  "Exemple du cours : un autre salarié remplace l'absent.",
                  S_PIEGES)
        # tâche de 3 jours qui commence un jeudi
        jeudi = debut + dt.timedelta(days=3)
        fin_j = jours_ouvres(jeudi, 3)[-1]
        q_ouvre = Q("Jours ouvrés",
                    f"Une tâche de 3 jours ouvrés commence le {fr(jeudi)}. Quel jour finit-elle ?",
                    fr(fin_j),
                    distincts(fr(fin_j), [fr(jeudi + dt.timedelta(days=2)), fr(jeudi + dt.timedelta(days=3)), fr(fin_j + dt.timedelta(days=1))]),
                    "Jour ouvré : du lundi au vendredi. Jeudi, vendredi, puis on saute le week-end : la tâche finit le lundi.",
                    S_PIEGES)
        q_ant = Q("Tâche antérieure",
                  f"Pourquoi la tâche C ({taches[2].lower()}) ne peut-elle pas commencer le {fr(debut)} ?",
                  f"Il faut d'abord finir A ({taches[0].lower()}), sa tâche antérieure",
                  ["Le lundi n'est pas un jour ouvré : elle commence le mardi", "C est une tâche critique : elle commence toujours en dernier",
                   "C'est une erreur : elle peut commencer le premier jour, avec A et B"],
                  "Tâche antérieure : tâche à finir avant qu'une autre commence. On place au jour 1 seulement les tâches sans tâche antérieure.",
                  S_GANTT)
        q_gantt = Q("Diagramme de Gantt",
                    "Comment se présente un diagramme de Gantt ?",
                    "Les tâches en lignes, les jours en colonnes, une barre par tâche",
                    ["Les jours en lignes et les salariés en colonnes, sans barre", "Un graphique en secteurs, avec une part pour le coût de chaque tâche",
                     "Une liste des tâches classées par ordre alphabétique"],
                    "Diagramme de Gantt : tableau avec les tâches en lignes, les jours en colonnes et une barre par tâche.",
                    S_VOCA)
        q_agenda = Q("Agenda partagé",
                     "Pourquoi mettre le planning dans l'agenda partagé ?",
                     "Pour que chacun voie le même planning à jour",
                     ["Pour que seul le responsable puisse le consulter", "Pour ne plus avoir à l'actualiser", "Pour remplacer le diagramme de Gantt"],
                     "Agenda partagé : outil en ligne, chacun voit le même planning à jour.", S_VOCA)
        pool = [q_rgpd, q_version, q_10h, q_ouvre, q_ant, q_gantt, q_agenda]
        extras = choisir_extras(pool, i, 3)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_debut_d, q_fin, q_tenu, q_marge, q_crit, q_alea, q_abs] + extras})
    return sortie
