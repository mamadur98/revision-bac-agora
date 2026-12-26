"""Thème 2.1.3 · Actualiser les bases de données internes nécessaires à l'activité de production (D4)."""
from commun import Q, distincts, choisir_extras

COMPETENCE = "2.1.3"

S_VOCA = "D4 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_ANOM = "D4 · Fiche élève, partie 3 « Les 4 anomalies à chercher » · Fiche professeur, corrigé de l'exercice"
S_METH = "D4 · Fiche élève, partie 4 « Mettre à jour sans se tromper »"
S_RGPD = "D4 · Fiche élève, partie 5 « Les règles de sécurité et le RGPD »"
S_JEU = "D4 · Fiche professeur, corrigé du jeu écrit (les 4 messages)"

# entreprise, secteur, responsable, 5 fournisseurs (raison sociale, CP, ville, contact, délai),
# index du doublon (copie de), index du champ vide, index de l'erreur de format, type de format,
# nouveau délai (fournisseur index, ancien, nouveau, date), date du jour
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", "Mme Collin",
     [("Bois du Jura", "39000", "Lons-le-Saunier", "M. Perrin", 6), ("Vernis Durand", "69007", "Lyon", "Mme Sow", 4),
      ("Quincaillerie Ardent", "42000", "Saint-Étienne", "M. Léger", 3), ("Colles & Co", "38000", "Grenoble", "Mme Roy", 5)],
     0, 2, 3, "cp", (1, 4, 5, "1er mars"), "12 février"),
    ("Biscuiterie Lacombe", "biscuiterie", "M. Aubert",
     [("Farines Beauce", "28000", "Chartres", "Mme Petit", 3), ("Sucre de l'Aisne", "02100", "Saint-Quentin", "M. Girard", 4),
      ("Emballages Dorval", "59000", "Lille", "Mme Henry", 5), ("Beurrerie Normande", "14000", "Caen", "M. Leroy", 2)],
     1, 3, 2, "courriel", (0, 3, 4, "1er avril"), "15 mars"),
    ("Textiles Arlequin", "atelier de couture", "Mme Benoît",
     [("Tissus Lyonnais", "69002", "Lyon", "M. Faure", 7), ("Fils & Boutons", "75011", "Paris", "Mme Klein", 4),
      ("Mercerie Rhône", "26000", "Valence", "M. Morel", 5), ("Teintures du Sud", "30000", "Nîmes", "Mme Blanc", 6)],
     2, 0, 1, "cp", (3, 6, 8, "1er février"), "20 janvier"),
    ("Céramiques Volane", "atelier de poterie", "M. Rivière",
     [("Argiles de Provence", "13090", "Aix-en-Provence", "Mme Garcia", 5), ("Émaux Bertin", "87000", "Limoges", "M. Bertin", 6),
      ("Cartons Sud-Ouest", "33000", "Bordeaux", "Mme Martin", 3), ("Fours Pro", "67000", "Strasbourg", "M. Weber", 10)],
     3, 1, 0, "courriel", (2, 3, 2, "1er mai"), "18 avril"),
    ("Garage Montel", "garage automobile", "M. Montel",
     [("Autopièces Rhône", "69100", "Villeurbanne", "M. Duval", 2), ("Pneus Ouest", "35000", "Rennes", "Mme Caron", 3),
      ("Huiles Moteur Plus", "76600", "Le Havre", "M. Lucas", 4), ("Outils Garnier", "63000", "Clermont-Ferrand", "Mme Garnier", 5)],
     0, 3, 1, "cp", (1, 3, 4, "1er juin"), "22 mai"),
    ("Savonnerie Azur", "savonnerie artisanale", "Mme Ferrand",
     [("Huiles du Midi", "84000", "Avignon", "M. Roux", 4), ("Senteurs de Grasse", "06130", "Grasse", "Mme Lopez", 5),
      ("Étiquettes Express", "44000", "Nantes", "M. Simon", 3), ("Boîtes Kraft", "31000", "Toulouse", "Mme André", 6)],
     1, 2, 3, "courriel", (0, 4, 6, "1er septembre"), "25 août"),
    ("Cycles Barnier", "magasin de cycles", "Mme Okafor",
     [("Pédalux", "74000", "Annecy", "M. Fontaine", 5), ("Chaînes Vélopro", "25000", "Besançon", "Mme Gauthier", 4),
      ("Casques Sécurité", "57000", "Metz", "M. Muller", 7), ("Pneus Rando", "86000", "Poitiers", "Mme Chevalier", 3)],
     2, 1, 0, "cp", (3, 3, 5, "1er octobre"), "18 septembre"),
    ("Restaurant Le Pressoir", "restaurant", "M. Lambert",
     [("Primeurs du Val", "37000", "Tours", "Mme Dupuis", 1), ("Vaisselle Pro", "92100", "Boulogne-Billancourt", "M. Robin", 5),
      ("Boucherie Centrale", "45000", "Orléans", "Mme Lemoine", 2), ("Vins de Loire", "49000", "Angers", "M. Picard", 4)],
     3, 0, 2, "courriel", (1, 5, 7, "1er novembre"), "20 octobre"),
    ("Papeterie Lumen", "magasin de fournitures", "M. Benali",
     [("Papiers du Centre", "18000", "Bourges", "Mme Noël", 4), ("Stylos Riviera", "06000", "Nice", "M. Marchand", 6),
      ("Classeurs Atlas", "51100", "Reims", "Mme Fabre", 3), ("Encres Bleues", "80000", "Amiens", "M. Gaillard", 5)],
     0, 1, 2, "cp", (2, 3, 4, "1er décembre"), "17 novembre"),
    ("Chocolaterie Maëlle", "chocolaterie", "Mme Haddad",
     [("Cacao Import", "13002", "Marseille", "M. Barbier", 8), ("Cartonnages Rémy", "72000", "Le Mans", "Mme Renard", 4),
      ("Rubans & Cie", "59100", "Roubaix", "M. Arnaud", 7), ("Sucres Fins", "60000", "Beauvais", "Mme Brun", 3)],
     1, 3, 0, "courriel", (0, 8, 10, "1er janvier"), "10 décembre"),
]


def slug(nom):
    t = nom.lower()
    for a, b in (("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("ô", "o"), ("ç", "c"), ("'", ""), ("&", "et"), (" ", "-")):
        t = t.replace(a, b)
    return t


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, resp, fourn, i_dbl, i_vide, i_fmt, type_fmt, (i_maj, anc, nouv, date_effet), date_jour = e
        lignes = []
        for k, (rs, cp, ville, contact, delai) in enumerate(fourn):
            code = f"F00{k + 1}"
            tel = f"01 99 00 {12 + 11 * k + i:02d} {34 + 7 * k:02d}"
            courriel = f"contact@{slug(rs)}-exemple.fr"
            lignes.append({"code": code, "rs": rs, "cp": cp, "ville": ville, "tel": tel, "courriel": courriel,
                           "contact": contact, "delai": delai})
        # anomalies
        vide = lignes[i_vide]
        vide["tel"] = ""
        fmt = lignes[i_fmt]
        if type_fmt == "cp":
            bon_cp = fmt["cp"]
            fmt["cp"] = fmt["cp"][:-1] if fmt["cp"][-1] == "0" else fmt["cp"][:4]
            desc_fmt = f"Code postal à 4 chiffres ({fmt['cp']})"
        else:
            bon_cp = None
            fmt["courriel"] = fmt["courriel"].replace("@", ".")
            desc_fmt = f"Courriel sans @ ({fmt['courriel']})"
        orig = lignes[i_dbl]
        dbl = dict(orig)
        dbl["code"] = "F005"
        dbl["rs"] = orig["rs"].upper().replace("&", "ET")
        lignes.append(dbl)

        def ligne_txt(l):
            return (f"{l['code']} · {l['rs']} · {l['cp']} {l['ville']} · tél. {l['tel'] or '(vide)'} · "
                    f"{l['courriel']} · contact {l['contact']} · délai {l['delai']} j")

        donnees = [["Fichier fournisseurs", [ligne_txt(l) for l in lignes]],
                   ["Champs obligatoires", "Raison sociale, téléphone"]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. Le {date_jour}, {resp} te demande de mettre à jour le fichier "
                    f"fournisseurs du PGI : repérer les anomalies et traiter les messages reçus.")
        codes = [l["code"] for l in lignes]

        q_dbl = Q("Doublon",
                  "Quels deux codes correspondent au même fournisseur (un doublon) ?",
                  f"{orig['code']} et F005",
                  distincts(f"{orig['code']} et F005", [f"{a} et {b}" for a, b in
                                                         (("F001", "F002"), ("F002", "F003"), ("F003", "F004"), ("F001", "F004"), ("F002", "F005"), ("F004", "F005"))]),
                  f"{orig['code']} et F005 ont le même téléphone et le même courriel : c'est le même fournisseur enregistré deux fois.",
                  S_ANOM)
        q_garder = Q("Doublon",
                     f"Que fais-tu du doublon F005 ?",
                     f"Je garde {orig['code']} et j'archive F005 (inactif, historique gardé)",
                     [f"Je supprime définitivement {orig['code']} et F005 pour repartir de zéro",
                      "Je laisse les deux lignes : les deux codes peuvent servir",
                      f"J'efface {orig['code']} et je garde F005, la ligne la plus récente"],
                     "On n'efface pas un fournisseur qui a un historique de factures : on l'archive (inactif, sans effacer).",
                     S_ANOM)
        q_vide = Q("Champ vide",
                   "Quel fournisseur a un champ obligatoire vide ?",
                   f"{vide['code']} : le téléphone n'est pas rempli",
                   distincts(f"{vide['code']} : le téléphone n'est pas rempli",
                             [f"{c} : le téléphone n'est pas rempli" for c in codes[:4] if c != vide["code"]] + ["Aucun : tout est rempli"]),
                   "Un champ obligatoire (raison sociale, téléphone) ne peut pas rester vide : il faut demander l'information au fournisseur.",
                   S_ANOM)
        bonne_fmt = f"{fmt['code']} : {desc_fmt[0].lower() + desc_fmt[1:]}"
        q_fmt = Q("Erreur de format",
                  "Quelle erreur de format trouves-tu dans le fichier ?",
                  bonne_fmt,
                  distincts(bonne_fmt, [f"{l['code']} : délai de livraison trop long ({l['delai']} jours)" for l in lignes[:4]
                                        if l["code"] != fmt["code"]][:1]
                            + [f"{lignes[(i_fmt + 1) % 4]['code']} : contact sans prénom ({lignes[(i_fmt + 1) % 4]['contact']})",
                               "Aucune : toutes les données ont la bonne forme", "F005 : code postal à 6 chiffres"]),
                  "Erreur de format : la donnée n'a pas la bonne forme (code postal à 4 chiffres, courriel sans @). "
                  "On corrige après vérification auprès du fournisseur.",
                  S_ANOM)

        maj = lignes[i_maj]
        jl = f"{date_jour} · {maj['code']} · Délai · {anc} → {nouv} · courrier signé de {maj['contact']}"
        q_journal = Q("Journal des mises à jour",
                      f"{maj['rs']} ({maj['code']}) envoie un courrier signé : son délai de livraison passe de {anc} à {nouv} jours à partir du {date_effet}. "
                      "Quelle ligne écris-tu dans le journal des mises à jour ?",
                      jl,
                      [f"{date_jour} · {maj['code']} · Délai · {nouv} jours · courrier signé de {maj['contact']}",
                       f"{date_jour} · {maj['rs']} · Délai modifié · {anc} → {nouv} jours",
                       f"{date_jour} · {maj['code']} · Délai · {nouv} → {anc} · courrier signé de {maj['contact']}"],
                      "Une ligne de journal : date, code, champ, ancienne valeur, nouvelle valeur, source.",
                      S_METH)
        rib = lignes[next(k % 4 for k in range(i_maj + 2, i_maj + 6) if k % 4 != i_vide)]
        q_rib = Q("Fraude au changement de RIB",
                  f"Un courriel signé « {rib['rs']} » arrive d'une adresse en « .co » au lieu de « .fr ». Il demande de payer d'urgence une facture "
                  "sur un nouveau compte bancaire et précise de ne pas appeler. Que fais-tu ?",
                  f"Je ne modifie rien ; j'appelle le numéro déjà enregistré et je préviens {resp}",
                  ["Je modifie le RIB tout de suite pour ne pas retarder le paiement de la facture",
                   "Je réponds au courriel pour demander une confirmation écrite du nouveau RIB",
                   "J'appelle le numéro indiqué dans le courriel pour vérifier la demande"],
                  "Signes de fraude : urgence, adresse d'expéditeur bizarre, interdiction d'appeler. Le réflexe : appeler au numéro qu'on a déjà, "
                  "bloquer le paiement et prévenir sa responsable.",
                  S_JEU)

        # pool
        vocab = [
            ("Enregistrement", f"Chez {nom}, dans la table « Fournisseurs », comment appelle-t-on la ligne {lignes[1]['code']} ?",
             "Un enregistrement", ["Un champ", "Une table", "Un identifiant unique"],
             "Enregistrement : une ligne de la table. Champ : une colonne. Identifiant : le code unique."),
            ("Champ", f"Chez {nom}, dans le fichier fournisseurs, comment appelle-t-on la colonne « Téléphone » ?",
             "Un champ", ["Un enregistrement", "Un doublon", "Un identifiant"],
             "Champ : une colonne de la table, un type d'information (téléphone, courriel, délai)."),
            ("Identifiant", f"Chez {nom}, à quoi sert le code {lignes[2]['code']} ?",
             "L'identifiant : un code unique qui distingue chaque fournisseur",
             ["Le numéro de téléphone abrégé du fournisseur dans le PGI", "Le numéro de la dernière facture reçue de ce fournisseur",
              "Le délai de livraison du fournisseur, en jours"],
             "Identifiant : code unique ; il évite de confondre deux fournisseurs et de créer des doublons."),
        ]
        v = vocab[i % 3]
        q_vocab = Q(v[0], v[1], v[2], v[3], v[4], S_VOCA)
        q_code = Q("Rechercher par code",
                   f"Avant de modifier la fiche de {lignes[3]['rs']}, comment la cherches-tu dans le PGI ?",
                   f"Par son code ({lignes[3]['code']}), pour ne pas créer de doublon",
                   ["Par son nom, c'est plus rapide et plus facile à retenir", "Je crée une nouvelle fiche à jour, c'est plus simple",
                    f"Par le nom du contact ({lignes[3]['contact']}), qu'on connaît bien"],
                   "Je cherche l'enregistrement par son code, pas par son nom, pour ne pas créer de doublon.", S_METH)
        q_source = Q("Source fiable",
                     f"Un message demande de changer l'adresse de {lignes[0]['rs']}. Avant de modifier, que vérifies-tu ?",
                     "Qu'elle vient d'une source fiable : courrier signé, contact déjà connu",
                     ["Que le message est poli et contient une formule de politesse",
                      "Que le message est arrivé avant midi, pour le traiter le jour même",
                      "Rien : on modifie dès qu'on reçoit un message du fournisseur"],
                     "Étape 1 de la méthode : vérifier que l'information vient d'une source fiable.", S_METH)
        q_rgpd = Q("Données personnelles",
                   f"Le nom et le téléphone de {lignes[1]['contact']}, contact chez {lignes[1]['rs']}, sont-ils des données personnelles ?",
                   "Oui : on ne garde que les données nécessaires, exactes et à jour",
                   ["Non : ce sont des données de l'entreprise, on peut tout garder",
                    "Oui : il faut donc les publier sur le site pour que les clients les trouvent",
                    "Non : seul le RIB du fournisseur est une donnée personnelle à protéger"],
                   "Les noms, téléphones et courriels des contacts sont des données personnelles, protégées par le RGPD.", S_RGPD)
        q_mdp = Q("Sécurité de la base",
                  f"Un collègue absent te demande ton mot de passe du PGI pour modifier une fiche à ta place. Que réponds-tu ?",
                  "Non : on ne partage jamais son mot de passe, même avec un collègue",
                  ["Oui, si c'est un collègue de confiance qui connaît bien le PGI",
                   "Oui, mais seulement pour la journée, et je le change demain",
                   "Je l'écris sur un post-it collé à l'écran pour qu'il le retrouve"],
                  "Règles de sécurité : seules les personnes autorisées modifient la base ; on ne partage pas son mot de passe ; la base est sauvegardée.",
                  S_RGPD)
        q_archiver = Q("Archiver",
                       f"{lignes[2]['rs']} ne travaille plus avec {nom}, mais il a des factures dans le PGI. Que fais-tu de sa fiche ?",
                       "Je l'archive : elle devient inactive et l'historique est gardé",
                       ["Je l'efface définitivement pour alléger le fichier fournisseurs",
                        "Je change son nom en « ancien fournisseur » et je la garde active",
                        "Je la laisse active, au cas où il reviendrait travailler avec nous"],
                       "On n'efface pas un fournisseur qui a un historique de factures : on l'archive.", S_RGPD)
        q_perime = Q("Donnée périmée",
                     f"Le délai de livraison de {lignes[0]['rs']} dans le fichier date d'il y a deux ans et a changé depuis. Quelle anomalie est-ce ?",
                     "Une donnée périmée",
                     ["Un doublon", "Un champ vide", "Une erreur de format"],
                     "Donnée périmée : l'information a changé chez le partenaire. Risque : une commande trop tardive si le délai est faux.",
                     S_ANOM)

        pool = [q_vocab, q_code, q_source, q_rgpd, q_mdp, q_archiver, q_perime]
        extras = choisir_extras(pool, i, 4)
        questions = [q_dbl, q_garder, q_vide, q_fmt, q_journal, q_rib] + extras
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees, "questions": questions})
    return sortie
