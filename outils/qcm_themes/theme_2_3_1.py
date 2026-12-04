"""Thème 2.3.1 · Prendre en charge les activités support (D15)."""
import datetime as dt
from commun import Q, distincts, choisir_extras, eur, nombre, D

COMPETENCE = "2.3.1"

S_VOCA = "D15 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D15 · Fiche élève, partie 2 « La méthode en 4 étapes »"
S_EX = "D15 · Fiche élève, partie 3 « L'exemple résolu » · Fiche professeur, corrigé de la question 2"
S_REGLES = "D15 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D15 · Fiche élève, partie 5 « Les pièges à éviter »"
S_PHRASES = "D15 · Fiche professeur, « Les 3 phrases clés »"


def fin_mois(an, mois):
    return dt.date(an + (mois == 12), mois % 12 + 1, 1) - dt.timedelta(days=1)


def moins_mois(d, n):
    """Fin du mois situé n mois avant le mois de la date d (règle du cours : les contrats finissent en fin de mois)."""
    m = d.month - n
    an = d.year
    while m <= 0:
        m += 12
        an -= 1
    return fin_mois(an, m)


def f(d):
    return d.strftime("%d/%m/%Y")


def M(s):
    return D(str(s).replace(" ", ""))


# entreprise, secteur, aujourd'hui,
# copieur (prestataire, échéance, préavis en mois, forfait mensuel, copies N&B/mois, prix N&B, copies couleur/mois, prix couleur),
# logiciel (nom, échéance, préavis, prix mensuel),
# maintenance (équipement, forfait Essentiel, dépannages et pièces de l'an dernier, forfait Sérénité tout compris)
ENTREPRISES = [
    ("Imprimerie Graphéa", "imprimerie", dt.date(2027, 3, 10),
     ("Copilux", dt.date(2027, 6, 30), 3, "120", 3000, "0.008", 400, "0.06"), ("PlanniPro", dt.date(2027, 10, 31), 2, "95"),
     ("les presses", "1 900", "1 450", "3 100")),
    ("Garage Montel", "garage automobile", dt.date(2027, 2, 15),
     ("Bureautix", dt.date(2027, 4, 30), 3, "90", 1500, "0.01", 200, "0.08"), ("AutoGest", dt.date(2027, 9, 30), 2, "149"),
     ("le pont élévateur", "1 200", "650", "1 700")),
    ("Biscuiterie Lacombe", "biscuiterie", dt.date(2027, 5, 3),
     ("Copilux", dt.date(2027, 9, 30), 3, "75", 1000, "0.01", 100, "0.07"), ("FourniCompta", dt.date(2027, 12, 31), 1, "60"),
     ("le four", "2 400", "1 300", "3 300")),
    ("Cycles Barnier", "magasin de cycles", dt.date(2027, 1, 20),
     ("Officea", dt.date(2027, 3, 31), 3, "65", 800, "0.012", 150, "0.09"), ("Vélocaisse", dt.date(2027, 8, 31), 2, "49"),
     ("le banc de réglage", "600", "520", "1 000")),
    ("Savonnerie Azur", "savonnerie artisanale", dt.date(2027, 4, 12),
     ("Bureautix", dt.date(2027, 11, 30), 3, "55", 600, "0.01", 250, "0.08"), ("EtiqueNet", dt.date(2027, 7, 31), 2, "39"),
     ("la mélangeuse", "450", "180", "700")),
    ("Chocolaterie Maëlle", "chocolaterie", dt.date(2027, 6, 7),
     ("Officea", dt.date(2027, 8, 31), 3, "80", 1200, "0.009", 300, "0.07"), ("Cacaocaisse", dt.date(2027, 12, 31), 2, "79"),
     ("les chambres froides", "1 800", "1 100", "2 600")),
    ("Textiles Arlequin", "atelier de couture", dt.date(2027, 2, 2),
     ("Copilux", dt.date(2027, 5, 31), 3, "70", 900, "0.01", 120, "0.08"), ("CoupeCAO", dt.date(2027, 10, 31), 2, "115"),
     ("les machines à coudre", "950", "420", "1 500")),
    ("Papeterie Lumen", "magasin de fournitures", dt.date(2027, 7, 1),
     ("Bureautix", dt.date(2027, 12, 31), 3, "110", 2500, "0.008", 500, "0.06"), ("StockLib", dt.date(2027, 11, 30), 2, "69"),
     ("le système d'alarme", "380", "260", "600")),
    ("Atelier Cuir Marin", "maroquinerie", dt.date(2027, 3, 22),
     ("Officea", dt.date(2027, 5, 31), 3, "60", 500, "0.012", 100, "0.09"), ("CuirGest", dt.date(2027, 9, 30), 1, "45"),
     ("la machine à coudre le cuir", "520", "390", "800")),
    ("Ébénisterie Morvan", "fabricant de meubles", dt.date(2027, 8, 16),
     ("Copilux", dt.date(2027, 10, 31), 3, "85", 1800, "0.009", 200, "0.07"), ("MeublePlan", dt.date(2027, 12, 31), 2, "129"),
     ("la scie à format", "1 400", "1 100", "2 300")),
]


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, auj, (copieur, ech_c, prea_c, forfait, nb, pnb, coul, pcoul), (logi, ech_l, prea_l, mensuel), (equip, ess, depan, sere) = e
        forfait, pnb, pcoul, mensuel, ess, depan, sere = map(M, (forfait, pnb, pcoul, mensuel, ess, depan, sere))
        lim_c = moins_mois(ech_c, prea_c)
        lim_l = moins_mois(ech_l, prea_l)
        cout_c = (forfait + nb * pnb + coul * pcoul) * 12
        cout_l = mensuel * 12
        total_ess = ess + depan
        depasse_c = auj > lim_c
        alerte_l = dt.date(lim_l.year, lim_l.month, 1)
        donnees = [["Aujourd'hui", f(auj)],
                   ["Copieur " + copieur, f"échéance {f(ech_c)} · préavis {prea_c} mois · forfait {eur(forfait)} HT par mois · "
                                          f"{nombre(nb)} copies N&B par mois à {nombre_prix(pnb)} · {nombre(coul)} copies couleur par mois à {nombre_prix(pcoul)}"],
                   ["Logiciel " + logi, f"abonnement {eur(mensuel)} HT par mois · échéance {f(ech_l)} · préavis {prea_l} mois"],
                   ["Maintenance de " + equip, f"contrat Essentiel {eur(ess)} HT par an + {eur(depan)} HT de dépannages et pièces l'an dernier · "
                                               f"offre Sérénité tout compris {eur(sere)} HT par an"],
                   ["Règle de l'entreprise", "Les contrats finissent en fin de mois ; la date limite est la fin du mois, « préavis » mois plus tôt."]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. Tu tiens le tableau de suivi des contrats support "
                    "(copieur, logiciel, maintenance) et l'agenda partagé de l'équipe.")

        q_lim_c = Q("Date limite de résiliation",
                    f"Quelle est la date limite pour résilier le contrat du copieur {copieur} ?",
                    f(lim_c),
                    distincts(f(lim_c), [f(ech_c), f(moins_mois(ech_c, prea_c - 1)), f(moins_mois(ech_c, prea_c + 1)),
                                         f(ech_c - dt.timedelta(days=prea_c * 30))]),
                    f"Date limite = échéance − préavis : {f(ech_c)} − {prea_c} mois = {f(lim_c)}. Piège : confondre l'échéance et la date limite.",
                    S_PHRASES)
        q_lim_l = Q("Date limite de résiliation",
                    f"Quelle est la date limite pour résilier l'abonnement au logiciel {logi} ?",
                    f(lim_l),
                    distincts(f(lim_l), [f(ech_l), f(moins_mois(ech_l, prea_l + 1)), f(moins_mois(ech_l, max(prea_l - 1, 0))),
                                         f(ech_l - dt.timedelta(days=prea_l * 30)), f(moins_mois(ech_l, prea_l + 2))]),
                    f"{f(ech_l)} − {prea_l} mois = {f(lim_l)}.",
                    S_EX)
        reconduit = dt.date(ech_c.year + 1, ech_c.month, ech_c.day) if ech_c.day < 29 else fin_mois(ech_c.year + 1, ech_c.month)
        if depasse_c:
            bonne = f"Non : la date limite ({f(lim_c)}) est dépassée, le contrat est reconduit jusqu'au {f(reconduit)}"
            faux = [f"Oui : il suffit d'envoyer la lettre avant l'échéance du {f(ech_c)}", "Oui : on peut arrêter un contrat quand on veut",
                    f"Non : le contrat s'arrête seul le {f(ech_c)}"]
        else:
            bonne = f"Oui, à condition de résilier au plus tard le {f(lim_c)}, comme le prévoit le contrat"
            faux = [f"Non : la date limite est dépassée, le contrat est reconduit jusqu'au {f(reconduit)}",
                    f"Oui : il suffit d'arrêter de payer après le {f(ech_c)}", "Non : un contrat ne peut jamais être résilié"]
        q_peut = Q("Reconduction tacite",
                   f"Nous sommes le {f(auj)}. {nom} peut-elle encore rendre le copieur à l'échéance du {f(ech_c)} ?",
                   bonne, faux,
                   "Pas de résiliation à temps : le contrat continue (reconduction tacite, comme le prévoit le contrat).", S_PHRASES)
        q_cout_c = Q("Coût annuel",
                     "Quel est le coût annuel HT du copieur (forfait + copies) ?",
                     eur(cout_c),
                     distincts(eur(cout_c), [eur(forfait * 12), eur(forfait + nb * pnb + coul * pcoul), eur(cout_c / 12 * 10),
                                             eur((forfait + nb * pnb) * 12), eur(cout_c * D("1.2"))]),
                     f"({eur(forfait)} + {nombre(nb)} × {nombre_prix(pnb)} + {nombre(coul)} × {nombre_prix(pcoul)}) × 12 = {eur(cout_c)} HT. "
                     "Le coût annuel, c'est tout ce qu'on paie dans l'année, pas seulement le forfait.",
                     S_EX)
        q_cout_l = Q("Coût annuel",
                     f"Quel est le coût annuel HT de l'abonnement {logi} ?",
                     eur(cout_l),
                     distincts(eur(cout_l), [eur(mensuel), eur(mensuel * 10), eur(cout_l * D("1.2")), eur(mensuel * 6)]),
                     f"{eur(mensuel)} × 12 = {eur(cout_l)} HT. Piège fréquent : oublier le × 12.",
                     "D15 · Fiche professeur, corrigé du ticket de sortie et de l'exercice")
        if total_ess > sere:
            conseil = f"Passer à Sérénité : {eur(sere)} contre {eur(total_ess)} pour Essentiel avec les dépannages"
            faux_c = [f"Garder Essentiel : {eur(ess)}, c'est moins cher que {eur(sere)}",
                      f"Garder Essentiel : {eur(total_ess)} contre {eur(sere)}", "Les deux coûtent pareil"]
        else:
            conseil = f"Garder Essentiel : {eur(total_ess)} avec les dépannages, contre {eur(sere)} pour Sérénité"
            faux_c = [f"Passer à Sérénité : {eur(sere)} contre {eur(total_ess)}", f"Passer à Sérénité : le forfait Essentiel ({eur(ess)}) est trop cher",
                      "Les deux coûtent pareil"]
        q_comp = Q("Comparer deux contrats",
                   f"Pour la maintenance de {equip}, quel conseil donnes-tu, d'après les coûts de l'an dernier ?",
                   conseil, faux_c,
                   f"On compare le coût total, pas le prix affiché : Essentiel = {eur(ess)} + {eur(depan)} = {eur(total_ess)} HT ; Sérénité = {eur(sere)} HT. "
                   "Piège : comparer seulement les forfaits.",
                   S_PIEGES)
        q_alerte = Q("Alerte dans l'agenda",
                     f"À quelle date programmes-tu l'alerte pour l'abonnement {logi} ?",
                     f"Le {f(alerte_l)}, avant la date limite du {f(lim_l)}",
                     [f"Le {f(ech_l)}, le jour de l'échéance", f"Le {f(lim_l + dt.timedelta(days=1))}, le lendemain de la date limite",
                      "Pas besoin d'alerte : on s'en souviendra"],
                     "On programme une alerte avant la date limite, dans l'agenda partagé. Dans l'exemple du cours : le 1er du mois de la date limite.",
                     S_EX)

        q_httc = Q("Même base",
                   f"Un devis de maintenance est en TTC, l'autre en HT. Que fais-tu avant de comparer ?",
                   "Je compare sur la même base : HT avec HT",
                   ["Je compare directement les deux montants", "Je prends toujours le moins cher affiché", "J'ajoute la TVA aux deux"],
                   "Piège : comparer un prix HT avec un prix TTC. On compare HT avec HT.", S_PIEGES)
        q_partage = Q("Partager l'information",
                      f"Où {nom} doit-elle garder les dates des contrats ?",
                      "Dans un tableau de suivi partagé et un agenda commun",
                      ["Dans le carnet personnel de l'assistant(e)", "Dans la tête du gérant", "Sur un post-it collé au copieur"],
                      "Piège : garder les dates dans un carnet personnel. Un tableau partagé et un agenda commun : si quelqu'un est absent, l'équipe voit l'alerte.",
                      S_REGLES)
        q_cdd = Q("Contrat à durée déterminée",
                  f"Le contrat de {copieur} est conclu pour une durée déterminée. Peut-on l'arrêter en cours de route ?",
                  "Non : un contrat à durée déterminée s'exécute jusqu'à son terme",
                  ["Oui, quand on veut, sans prévenir", "Oui, si on trouve moins cher", "Oui, en arrêtant de payer"],
                  "Règle : un contrat à durée déterminée s'exécute jusqu'à son terme ; on ne l'arrête pas en cours de route.", S_REGLES)
        q_lettre = Q("Lire le contrat",
                     f"Comment résilier le contrat de {copieur} ?",
                     "Comme le contrat le prévoit, souvent par lettre recommandée, avant la date limite",
                     ["Par un simple appel, le jour de l'échéance", "En arrêtant de payer", "En rendant le copieur sans prévenir"],
                     "Lire le contrat : c'est lui qui fixe l'échéance, le préavis et la forme de la résiliation (souvent une lettre recommandée).",
                     S_REGLES)
        q_support = Q("Activités support",
                      f"Le copieur, le logiciel et la maintenance de {equip} : comment appelle-t-on ces tâches chez {nom} ?",
                      "Des activités support : elles permettent à l'entreprise de bien fonctionner",
                      ["Des activités de production", "Des activités commerciales", "Des activités de loisirs"],
                      "Activités support : matériel, fournitures, locaux, outils numériques. Suivre les contrats, c'est ne jamais payer pour rien et ne jamais rater une date limite.",
                      S_VOCA)
        q_preavis = Q("Préavis",
                      f"Que veut dire « préavis de {prea_c} mois » dans le contrat de {copieur} ?",
                      "Le délai pour prévenir le prestataire avant l'échéance, si on veut arrêter",
                      ["La durée totale du contrat", "Le délai de livraison du copieur", "Le délai pour payer la facture"],
                      "Préavis : délai pour prévenir le prestataire avant l'échéance. Date limite = échéance − préavis.", S_VOCA)
        pool = [q_httc, q_partage, q_cdd, q_lettre, q_support, q_preavis]
        extras = choisir_extras(pool, i, 3)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_lim_c, q_lim_l, q_peut, q_cout_c, q_cout_l, q_comp, q_alerte] + extras})
    return sortie


def nombre_prix(p):
    s = f"{p:f}".rstrip("0").replace(".", ",")
    return s + " €"
