"""Thème 2.1.4 · Prendre en compte les contraintes réglementaires liées à l'activité de production (D5)."""
from commun import Q, distincts, choisir_extras

COMPETENCE = "2.1.4"

S_VOCA = "D5 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_DOM = "D5 · Fiche élève, partie 3 « Les trois domaines de contraintes »"
S_ETIQ = "D5 · Fiche élève, partie 4 « Vérifier une étiquette de jouet » · Fiche professeur, corrigé de l'exercice"
S_PIEGES = "D5 · Fiche élève, partie 5 « Les pièges à éviter »"
S_JEU = "D5 · Fiche professeur, réponses attendues du jeu oral"
S_PROF = "D5 · Fiche professeur, « Ce que je dis » et corrigé des questions 1 à 5"

AVERT = "« Attention. Ne convient pas aux enfants de moins de 36 mois. Petits éléments. Risque d'étouffement. »"

# entreprise, ville (CP), jouet, référence, salariés, risque atelier (risque, EPI), produit dangereux,
# élément manquant de l'étiquette, question du client, responsable
ENTREPRISES = [
    ("Bois Malin", "38000 Grenoble", "puzzle ferme", "PZ-12", 8, ("la poussière de ponçage", "un masque"), "les vernis",
     "ce", "ce", "Mme Arnaud"),
    ("Petits Artisans du Jura", "39100 Dole", "train à tirer", "TT-07", 14, ("le bruit de la scie", "un casque antibruit"), "les peintures",
     "avertissement", "essais", "M. Girod"),
    ("Toupies & Cie", "49100 Angers", "toupie à lanceur", "TL-03", 5, ("les projections de copeaux", "des lunettes de protection"), "les colles",
     "adresse", "lot", "Mme Pasquier"),
    ("Atelier Pinocchia", "06300 Nice", "marionnette en bois", "MB-21", 22, ("la poussière de ponçage", "un masque"), "les vernis",
     "lot", "recyclage", "M. Rinaldi"),
    ("Cubes en Fête", "59000 Lille", "jeu de cubes", "JC-30", 11, ("le bruit des machines", "un casque antibruit"), "les peintures",
     "ce", "salaries", "Mme Lefort"),
    ("Ludo Nature", "64100 Bayonne", "xylophone", "XY-08", 3, ("les projections de copeaux", "des lunettes de protection"), "les vernis",
     "avertissement", "ce", "M. Etcheverry"),
    ("Les Jouets de Margot", "35000 Rennes", "maison de poupée", "MP-15", 17, ("la poussière de ponçage", "un masque"), "les colles",
     "adresse", "essais", "Mme Le Gall"),
    ("Joujoux du Vercors", "26100 Romans-sur-Isère", "boulier", "BO-10", 9, ("le bruit de la scie", "un casque antibruit"), "les peintures",
     "lot", "lot", "M. Charvet"),
    ("Kaléidobois", "21000 Dijon", "jeu d'encastrement", "JE-04", 26, ("les projections de copeaux", "des lunettes de protection"), "les vernis",
     "ce", "recyclage", "Mme Bourgeois"),
    ("Mille Billes", "87000 Limoges", "circuit à billes", "CB-25", 12, ("la poussière de ponçage", "un masque"), "les colles",
     "avertissement", "salaries", "M. Dumont"),
]

MANQUES = {
    "ce": "Le marquage CE, obligatoire sur chaque jouet",
    "avertissement": "L'avertissement (il n'y a que « Dès 3 ans »)",
    "adresse": "L'adresse du fabricant (il n'y a que son nom)",
    "lot": "Le numéro de lot, pour retrouver les jouets",
}
CLIENT = {
    "ce": ("Votre jouet porte-t-il le marquage CE ?", "La déclaration CE de conformité signée par le fabricant"),
    "essais": ("Votre jouet a-t-il été testé ?", "Le rapport d'essais EN 71 du laboratoire"),
    "lot": ("Que se passe-t-il si un lot est défectueux ?", "Le numéro de lot sur chaque emballage et le registre des lots vendus"),
    "recyclage": ("Que faites-vous pour le recyclage de vos jouets ?", "L'attestation d'adhésion à l'éco-organisme de la filière REP jouets"),
    "salaries": ("Vos salariés travaillent-ils en sécurité ?", "Le DUERP à jour (EPI fournis, FDS disponibles)"),
}


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, ville, jouet, ref, nb_sal, (risque, epi), produit, manque, question_client, resp = e
        lot = f"L27{i + 1:02d}-{ref.replace('-', '')}"
        parties = [f"« {jouet[0].upper() + jouet[1:]} – {ref} »", "Dès 3 ans"]
        if manque != "avertissement":
            parties.append(AVERT)
        parties.append(f"{nom} SAS" if manque == "adresse" else f"{nom} SAS, 4 rue des Ateliers, {ville}")
        if manque != "lot":
            parties.append(f"Lot {lot}")
        if manque != "ce":
            parties.append("CE")
        donnees = [["Jouet", f"{jouet} {ref}, pour enfants de 3 ans et plus"],
                   ["Projet d'étiquette", " · ".join(parties)],
                   ["Salariés", str(nb_sal)],
                   ["À l'atelier", f"Risque : {risque} · on utilise {produit}"]]
        contexte = (f"Tu es assistant(e) chez {nom}, fabricant de jouets en bois ({ville}). {resp} te demande de vérifier que "
                    f"l'entreprise respecte ses obligations avant de lancer la production du {jouet} {ref}.")

        bonne = MANQUES[manque]
        q_etiq = Q("Étiquette du jouet",
                   "Vérifie le projet d'étiquette. Que manque-t-il ?",
                   bonne,
                   [v for k, v in MANQUES.items() if k != manque][:3],
                   "Sur l'étiquette : le marquage CE, les avertissements en français, le nom et l'adresse du fabricant, le numéro de lot.",
                   S_ETIQ)
        q_decision = Q("Étiquette du jouet",
                       "Il manque un élément sur l'étiquette. Que fais-tu ?",
                       f"Je ne valide pas et je préviens {resp} : la production attend",
                       ["Je valide : l'élément manquant pourra être ajouté plus tard, à la livraison",
                        "Je valide si le jouet est beau, solide et qu'il a passé les essais",
                        "J'ajoute moi-même l'élément au feutre sur l'étiquette et je valide"],
                       "Il manque quelque chose : je ne valide pas l'étiquette et je préviens ma responsable. "
                       "Tant que l'étiquette ne respecte pas la réglementation, la production ne démarre pas.",
                       S_ETIQ)
        if nb_sal >= 11:
            q_duerp = Q("DUERP",
                        f"{nom} a {nb_sal} salariés. Quand faut-il mettre à jour le DUERP ?",
                        "Au moins une fois par an, et à chaque changement important",
                        ["Seulement à la création de l'entreprise, puis plus jamais", "Tous les dix ans, ou quand un salarié le demande",
                         "Jamais : il n'est pas obligatoire dans cette entreprise"],
                        "Le DUERP est obligatoire dès le premier salarié ; à partir de 11 salariés, il est mis à jour au moins chaque année.",
                        S_PROF)
        else:
            q_duerp = Q("DUERP",
                        f"{nom} n'a que {nb_sal} salariés. Le DUERP est-il obligatoire ?",
                        "Oui : il est obligatoire dès le premier salarié",
                        ["Non : seulement à partir de 50 salariés", "Non : seulement à partir de 11 salariés",
                         "Non : seulement si l'entreprise vend à l'étranger"],
                        "DUERP : document unique d'évaluation des risques professionnels, obligatoire dès le premier salarié "
                        "(mise à jour au moins annuelle à partir de 11 salariés).",
                        S_VOCA)
        tous_epi = ["Un masque", "Un casque antibruit", "Des lunettes de protection", "Une FDS"]
        bon_epi = epi[0].upper() + epi[1:]
        q_epi = Q("EPI",
                  f"À l'atelier de {nom}, le risque principal du poste est {risque}. Quel équipement de protection individuelle (EPI) faut-il fournir ?",
                  bon_epi,
                  distincts(bon_epi, tous_epi + ["Un extincteur"]),
                  "EPI : équipements de protection individuelle (lunettes, casque antibruit, masque), fournis par l'employeur.",
                  S_DOM)
        qc, preuve = CLIENT[question_client]
        autres_preuves = [p for k, (_, p) in CLIENT.items() if k != question_client]
        q_client = Q("Prouver une obligation",
                     f"Un distributeur demande à {nom} : « {qc} » Quelle preuve lui envoies-tu ?",
                     preuve,
                     autres_preuves[(i % 2):(i % 2) + 3],
                     "Une obligation respectée, c'est une obligation qu'on peut prouver : on cite le bon document.",
                     S_JEU)

        q_ce = Q("Marquage CE",
                 f"Qui appose le marquage CE sur le {jouet} de {nom} ?",
                 f"Le fabricant, {nom}, sous sa responsabilité",
                 ["L'État, après un contrôle du jouet par ses services", f"Le distributeur qui vend le {jouet} en magasin",
                  "Le laboratoire d'essais, après les tests EN 71"],
                 "Piège : le marquage CE n'est pas donné par l'État. Le fabricant l'appose et atteste que le jouet respecte les exigences de sécurité européennes.",
                 S_PIEGES)
        q_lot = Q("Traçabilité",
                  f"À quoi sert le numéro de lot {lot} sur l'emballage ?",
                  "À retrouver un lot et ses acheteurs, pour un rappel ciblé",
                  ["À indiquer le prix de vente conseillé du jouet en magasin", "À prouver que le jouet a bien le marquage CE européen",
                   "À calculer le montant de l'éco-contribution à payer"],
                  "Traçabilité : retrouver d'où vient un produit et à qui il a été vendu, pour rappeler un lot sans tout retirer.",
                  S_PROF)
        q_fds = Q("FDS",
                  f"À l'atelier de {nom}, on utilise {produit}. Quel document doit être disponible pour les salariés ?",
                  "La fiche de données de sécurité (FDS) de chaque produit",
                  ["La déclaration CE de conformité signée par le fabricant", "Le numéro de lot de chaque produit utilisé à l'atelier",
                   "L'attestation d'adhésion à l'éco-organisme de la filière"],
                  "FDS : fiche de données de sécurité d'un produit dangereux (vernis, peintures, colles). Elle se range dans le classeur des FDS.",
                  S_DOM)
        domaines = [("L'éco-contribution", "L'environnement"), ("Le DUERP", "Les salariés"), ("Le marquage CE", "Le produit"),
                    ("Les EPI", "Les salariés"), ("Le numéro de lot", "Le produit"), ("L'adhésion à l'éco-organisme", "L'environnement")]
        elt, dom = domaines[i % len(domaines)]
        q_dom = Q("Les trois domaines",
                  f"Chez {nom}, dans quel domaine de contraintes se range « {elt[0].lower() + elt[1:]} » ?",
                  dom,
                  [d for d in ("Le produit", "Les salariés", "L'environnement", "La comptabilité") if d != dom][:3],
                  "Les contraintes touchent trois domaines : le produit, les salariés et l'environnement.",
                  S_DOM)
        q_rep = Q("Filière REP",
                  f"Pourquoi {nom} verse-t-il une éco-contribution ?",
                  "Pour financer le recyclage de ses jouets (filière REP)",
                  ["Pour obtenir le marquage CE sur ses jouets en bois", "Pour payer les essais EN 71 faits par le laboratoire",
                   "Pour assurer ses salariés contre les accidents du travail"],
                  "Filière REP : le fabricant finance le recyclage de ses produits. Il adhère à l'éco-organisme, déclare ses quantités et paie l'éco-contribution.",
                  S_VOCA)
        q_age = Q("Avertissement",
                  f"Un collègue dit : « Sur le {jouet}, “Dès 3 ans” suffit. » A-t-il raison ?",
                  "Non : c'est un conseil d'âge, pas l'avertissement obligatoire",
                  ["Oui : « Dès 3 ans » et l'avertissement veulent dire la même chose",
                   "Oui : l'avertissement est facultatif sur les jouets en bois",
                   "Non : il faut écrire « Dès 5 ans » pour être plus prudent"],
                  "Piège : confondre « Dès 3 ans » (conseil d'âge) et l'avertissement obligatoire « Ne convient pas aux enfants de moins de 36 mois ».",
                  S_PIEGES)
        normes = [("la mécanique", "EN 71-1"), ("l'inflammabilité", "EN 71-2"), ("les substances chimiques", "EN 71-3")]
        nm, code_n = normes[i % 3]
        q_en71 = Q("Norme EN 71",
                   f"Le laboratoire teste {nm} du {jouet}. Quelle partie de la norme EN 71 correspond ?",
                   code_n,
                   [c for _, c in normes if c != code_n] + ["EN 71-9"],
                   "Normes EN 71 : mécanique (71-1), inflammabilité (71-2), substances chimiques (71-3).",
                   S_VOCA)
        q_2030 = Q("Évolution de la réglementation",
                   f"{resp} pense que la réglementation des jouets ne changera plus. Que lui réponds-tu ?",
                   "Un nouveau règlement européen s'appliquera au 1er août 2030",
                   ["C'est vrai : les règles sur les jouets sont fixées pour toujours",
                    "Le marquage CE sera supprimé en 2027 et remplacé par un logo",
                    "Les jouets en bois ne sont pas concernés par les règlements"],
                   "Piège : penser que la réglementation ne change pas. Nouveau règlement européen au 1er août 2030 : passeport numérique du produit.",
                   S_PIEGES)
        q_preuve = Q("Garder les preuves",
                     f"{nom} respecte toutes ses obligations, mais n'a gardé aucun document. Quel est le problème ?",
                     "Sans document, elle ne peut pas prouver qu'elle respecte la règle",
                     ["Aucun : seul compte le respect des règles, pas les papiers",
                      "Aucun : les documents ne servent qu'au comptable de l'entreprise",
                      "Aucun : il suffit de l'affirmer au téléphone en cas de contrôle"],
                     "Piège : oublier de garder les preuves (rapport d'essais, déclaration signée, DUERP daté, attestation d'adhésion).",
                     S_PIEGES)

        pool = [q_ce, q_lot, q_fds, q_dom, q_rep, q_age, q_en71, q_2030, q_preuve]
        extras = choisir_extras(pool, i, 5)
        sortie.append({"entreprise": nom, "secteur": "fabricant de jouets en bois", "contexte": contexte, "donnees": donnees,
                       "questions": [q_etiq, q_decision, q_duerp, q_epi, q_client] + extras})
    return sortie
