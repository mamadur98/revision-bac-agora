"""Dossier 16 · Actualiser et diffuser l'information interne : 10 exercices à compléter.
Méthodes et règles : cours D16. Le CERPEG n'a pas d'atelier sur ce thème : la forme (document à compléter,
corrigé case par case) est la même que pour le Dossier 1. Entreprises, personnes et dates inventées."""
from datetime import date
from commun import N, C, X, P, OUI_NON

COMPETENCE = "2.3.2"
S_VOCA = "D16 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D16 · Fiche élève, partie 2 « La méthode en 4 questions »"
S_EX = "D16 · Fiche élève, partie 3 « L'exemple résolu : une note de service »"
S_REGLES = "D16 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D16 · Fiche élève, partie 5 « Les pièges à éviter »"
S_SUPPORTS = "D16 · Dossier élève, Doc 3 « Les supports » · Fiche professeur, corrigé de l'exercice individuel"
S_INFOS = "D16 · Fiche professeur, corrigé du cours, partie 1 (Q1 à Q3)"
S_NOTE = "D16 · Fiche professeur, corrigé du cours, partie 2 (Q4 à Q6)"
S_JEU = "D16 · Fiche professeur, corrigé du jeu « La cellule communication »"

NS, NI = "Note de service", "Note d'information"
VF = ["Vrai", "Faux"]
A_NOTE = "Une note de service donne une consigne à appliquer. Une note d'information informe, sans consigne."
A_NOM = "Nom d'un fichier : AAAA-MM-JJ_type-numéro_objet.pdf, avec NS pour une note de service et NI pour une note d'information."
A_PERSO = "Une donnée personnelle (santé, adresse, téléphone personnel) ne va qu'à ceux qui en ont besoin. Pour une absence, on dit l'absence et le remplacement, pas la raison."

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
for (a, m, j), nom in {(2027, 10, 11): "lundi", (2027, 10, 13): "mercredi", (2027, 3, 5): "vendredi", (2027, 3, 15): "lundi", (2027, 6, 25): "vendredi", (2027, 6, 10): "jeudi",
                       (2027, 6, 1): "mardi", (2027, 11, 2): "mardi", (2027, 11, 8): "lundi", (2027, 5, 25): "mardi", (2027, 9, 6): "lundi"}.items():
    assert JOURS[date(a, m, j).weekday()] == nom, (a, m, j)


def ex1():
    T = [NS, NI]
    m = [("À partir de lundi, le port des lunettes de protection est obligatoire devant la scie.", NS), ("L'entreprise a signé un nouveau contrat de maintenance pour les machines.", NI),
         ("Chaque vendredi, de 16 h à 16 h 30, chaque poste range ses outils et ses chutes de bois.", NS), ("Le nouveau catalogue de meubles est arrivé. Il est présenté à l'accueil.", NI),
         ("Tout changement de RIB d'un fournisseur doit être vérifié par un appel téléphonique.", NS), ("Le site de vente a reçu 1 000 visites ce mois-ci.", NI),
         ("La formation à la nouvelle scie est obligatoire pour tous les opérateurs.", NS), ("Une nouvelle collègue, Sarah, rejoint le bureau le 3 mai.", NI)]
    return dict(niveau=1, titre="Note de service ou note d'information ?", entreprise="Ébénisterie Morvan", secteur="fabricant de meubles",
        contexte="Tu es assistant(e) à l'Ébénisterie Morvan. La direction t'envoie huit messages à diffuser. Avant de rédiger, tu dois choisir le bon type d'écrit pour chacun.", documents=[],
        parties=[P("Note de service et note d'information", "Le bon type d'écrit", "Choisis le type de note pour chaque message.", ["Message", "Type d'écrit"], [[t, C(r, T, True)] for t, r in m],
                   A_NOTE + " Demande-toi : est-ce que quelqu'un doit faire quelque chose ?",
                   ["Lunettes, rangement, RIB, formation : quelqu'un doit appliquer une consigne, donc note de service.", "Contrat, catalogue, visites du site, arrivée d'une collègue : on informe seulement, donc note d'information."], S_REGLES, True),
                 P("Caractéristiques d'une note de service", "Vrai ou faux ?", "Vérifie que tu connais les règles d'une note de service.", ["Affirmation", "Réponse"],
                   [["Elle donne une consigne à appliquer.", C("Vrai", VF, True)], ["Elle n'a pas besoin de date.", C("Faux", VF, True)], ["Elle est numérotée.", C("Vrai", VF, True)],
                    ["Elle est signée par la direction.", C("Vrai", VF, True)], ["On peut y écrire le motif d'un arrêt maladie.", C("Faux", VF, True)]],
                   "Une note de service donne une consigne ; elle est datée, numérotée et signée par la direction.",
                   ["Sans date, personne ne sait quand la consigne commence ni quelle note est la plus récente.", "Le motif d'un arrêt maladie est une donnée de santé : on ne le diffuse pas."], S_REGLES)])


def ex2():
    S = ["Affichage", "Messagerie", "Dossier partagé", "Agenda partagé", "Réunion", "Visioconférence"]
    sit = [("Prévenir Zoé, seule au bureau, que le site de vente sera en maintenance samedi. Il faut garder une trace écrite.", "Messagerie"),
           ("Faire le point chaque mois, de vive voix, avec le comptable qui travaille à 40 km.", "Visioconférence"),
           ("Mettre la liste des prix à disposition du bureau, avec une seule version toujours à jour.", "Dossier partagé"),
           ("Faire apparaître l'inventaire du vendredi 25 juin dans le planning de chacun.", "Agenda partagé"),
           ("Rappeler, dans la réserve des pneus, de ne pas empiler les pneus au-delà de 1,50 m.", "Affichage"),
           ("Présenter la nouvelle organisation à toute l'équipe et répondre aux questions.", "Réunion")]
    n4 = ["1", "2", "3", "4"]
    return dict(niveau=1, titre="Choisir le bon support", entreprise="Cycles Barnier", secteur="magasin de cycles",
        contexte="Tu es assistant(e) chez Cycles Barnier. Six informations doivent partir aujourd'hui, et chacune a un support qui lui convient mieux que les autres.",
        documents=[dict(titre="Les supports de Cycles Barnier", colonnes=["Support", "À savoir"], empile=True,
                        lignes=[["Affichage", "Vu sur place, par ceux qui n'ont pas d'ordinateur"], ["Messagerie", "Message court ; laisse une trace écrite"], ["Dossier partagé", "Documents à consulter, une seule version à jour"],
                                ["Agenda partagé", "Dates, rendez-vous, invitations, alertes"], ["Réunion", "Toute l'équipe ; information orale et questions"], ["Visioconférence", "Échanger à distance"]])],
        parties=[P("Choisir le support", "Le support de chaque information", "Choisis le support le mieux adapté. Chaque support sert une seule fois.", ["Information", "Support"], [[t, C(r, S)] for t, r in sit],
                   "Demande-toi : qui doit voir l'information ? où sont ces personnes ? faut-il une date, une trace écrite ou un échange ?",
                   ["Zoé : message court, une seule destinataire, trace écrite.", "Comptable : échange à distance.", "Prix : une seule version à jour, consultable par tous ceux qui en ont besoin.",
                    "Inventaire : la date apparaît dans le planning de chacun.", "Pneus : la consigne doit être vue sur place.", "Organisation : toute l'équipe est là et peut poser ses questions."], S_SUPPORTS, True),
                 P("La méthode en 4 questions", "La méthode", "Remets dans l'ordre les 4 questions à te poser avant de diffuser une information.", ["Question", "Ordre"],
                   [["Comment les destinataires la verront-ils ?", C("3", n4, True)], ["Qui a besoin de l'information ?", C("1", n4, True)], ["Où la classer, avec quel nom et quels droits d'accès ?", C("4", n4, True)],
                    ["Quand ? Est-ce urgent ?", C("2", n4, True)]], "Qui ? Quand ? Comment ? Où la classer ?",
                   ["En une phrase : la bonne information, aux bonnes personnes, sur le bon support, au bon moment."], S_METH)])


def ex3():
    docs = [("Note de service", "12", "28 octobre 2027", "2027-10-28", "NS", "charlotte-obligatoire"), ("Note d'information", "05", "3 mars 2027", "2027-03-03", "NI", "fournisseur-farine"),
            ("Note de service", "13", "15 novembre 2027", "2027-11-15", "NS", "rangement-fournil"), ("Note d'information", "06", "7 avril 2027", "2027-04-07", "NI", "horaires-ete")]
    V = ["Nom correct", "Date mal écrite", "Type et numéro oubliés", "Nom trop vague"]
    return dict(niveau=1, titre="Nommer les fichiers", entreprise="Biscuiterie Lacombe", secteur="biscuiterie",
        contexte="Tu es assistant(e) à la Biscuiterie Lacombe. Dans le dossier partagé, personne ne retrouve les notes, car chacun les nomme à sa façon. Tu appliques la règle de nommage.",
        documents=[dict(titre="La règle de nommage", texte=["AAAA-MM-JJ_type-numéro_objet.pdf", "Exemple : 2027-04-19_NS-04_formation-laser.pdf (NS = note de service, NI = note d'information)."]),
                   dict(titre="Les notes à classer", colonnes=["Type", "N°", "Date", "Objet à utiliser"], lignes=[[a, b, c, f] for a, b, c, d, e, f in docs])],
        parties=[P("Nommer un fichier", "Les morceaux du nom", "Écris la date au format demandé (année, mois, jour séparés par des tirets) et choisis le code du type.", ["Note", "Date", "Code"],
                   [[f"{a} n° {b}", X(d), C(e, ["NS", "NI"], True)] for a, b, c, d, e, f in docs], "AAAA-MM-JJ : l'année sur 4 chiffres, puis le mois et le jour sur 2 chiffres. Le 3 mars s'écrit 03-03.",
                   ["Avec la date au début et dans cet ordre, les fichiers se rangent tout seuls du plus ancien au plus récent."], S_EX),
                 P("Nommer un fichier", "Le nom complet", "Écris le nom complet de chaque fichier, sans espace, avec .pdf à la fin.", ["Note", "Nom du fichier"],
                   [[f"{a} n° {b}", X(f"{d}_{e}-{b}_{f}.pdf")] for a, b, c, d, e, f in docs[:3]], A_NOM + " Le trait bas « _ » sépare les trois parties.",
                   [f"{a} n° {b} : {d}_{e}-{b}_{f}.pdf" for a, b, c, d, e, f in docs[:3]], S_EX, True),
                 P("Reconnaître un nom clair", "Les noms des collègues", "Que penses-tu de chaque nom de fichier ?", ["Nom du fichier", "Ton avis"],
                   [["note.docx", C(V[3], V)], ["2027-09-06_NS-10_gants.pdf", C(V[0], V)], ["06-09-2027_NS-10_gants.pdf", C(V[1], V)], ["2027-09-06_gants.pdf", C(V[2], V)]], A_NOM,
                   ["note.docx ne dit ni la date, ni le type, ni l'objet : c'est un piège du cours.", "06-09-2027 commence par le jour : la date doit commencer par l'année."], S_PIEGES, True)])


def ex4():
    G = [("Formation obligatoire des mécaniciens au nouveau pont élévateur.", "Oui", "Non", "Non"), ("Nouvelle procédure du bureau pour vérifier les RIB des fournisseurs.", "Non", "Oui", "Non"),
         ("Convocation à la réunion des associés du jeudi 10 juin.", "Non", "Non", "Oui"), ("Vérification des extincteurs dans l'atelier et dans le bureau, mardi 25 mai de 14 h à 16 h.", "Oui", "Oui", "Non"),
         ("Mise à jour du tableau de suivi des contrats, utilisé pour contrôler les factures.", "Non", "Oui", "Non"), ("Absence de Malik, mécanicien. Nicolas le remplace à l'atelier.", "Oui", "Non", "Non")]
    A, B, D, E = ("Affichage à l'atelier et annonce à la réunion", "Courriel au bureau et document dans le dossier partagé", "Affichage à l'atelier, réunion et courriel au bureau", "Courriel d'invitation et agenda partagé")
    sup = [A, B, E, D, B, A]
    return dict(niveau=2, titre="Qui doit savoir, et comment ?", entreprise="Garage Montel", secteur="garage automobile",
        contexte="Tu es assistant(e) au Garage Montel. Jusqu'ici, tous les messages partaient par courriel à tout le monde. Résultat : plus personne ne les lit. Tu choisis maintenant les destinataires et le support de chaque information.",
        documents=[dict(titre="Les équipes", colonnes=["Équipe", "À savoir"], empile=True, lignes=[["Atelier (8 mécaniciens)", "Pas d'ordinateur ; réunion chaque lundi matin"], ["Bureau (3 personnes)", "Comptabilité et accueil ; messagerie et dossier partagé"],
                        ["Associés (2 personnes)", "Ne travaillent pas sur place ; messagerie et agenda partagé"]])],
        parties=[P("Destinataires", "Les destinataires", "Pour chaque information, quelles équipes en ont besoin pour leur travail ?", ["Information", "Atelier", "Bureau", "Associés"], [[t, C(a, OUI_NON, True), C(b, OUI_NON, True), C(c, OUI_NON, True)] for t, a, b, c in G],
                   "Destinataires : les personnes qui ont besoin de l'information, et seulement elles.",
                   ["Trop de messages, et on ne lit plus rien : chacun ne reçoit que ce qui le concerne.", "La vérification des extincteurs concerne les deux équipes présentes sur place.", "L'absence de Malik concerne l'atelier, où il travaille et où Nicolas le remplace."], S_INFOS, True),
                 P("Choisir le support", "Les supports", "Choisis maintenant la façon de diffuser chaque information.", ["Information", "Diffusion"],
                   [[t, C(s, [A, B, D, E])] for t, s in zip(["Formation au pont élévateur", "Procédure RIB", "Réunion des associés", "Vérification des extincteurs", "Tableau des contrats", "Absence de Malik"], sup)],
                   "L'atelier n'a pas d'ordinateur : il faut afficher et annoncer à la réunion. La messagerie ne touche que ceux qui ont un ordinateur.",
                   ["Procédure RIB : elle reste au bureau. On ne l'affiche pas dans l'atelier, où passent des visiteurs.", "Extincteurs : deux équipes, donc deux façons de prévenir. Un courriel seul ne suffit pas.", "Réunion des associés : la date doit être bloquée dans leur agenda."], S_JEU, True)])


def ex5():
    n = [str(i) for i in range(1, 8)]
    b = [("Cette formation obligatoire a lieu le mercredi 13 octobre 2027, de 14 h à 16 h, au laboratoire.", "5"), ("MAËLLE · NOTE DE SERVICE n° 2027-09 · Le 1er octobre 2027", "1"), ("La direction", "7"),
         ("Objet : formation obligatoire à la nouvelle tempéreuse", "3"), ("Pour toute question, adressez-vous à Inès, cheffe chocolatière.", "6"),
         ("De : la direction · À : l'équipe du laboratoire · Copie : Mme Haddad", "2"), ("La nouvelle tempéreuse arrive le lundi 11 octobre 2027. Personne ne pourra l'utiliser sans avoir suivi la formation.", "4")]
    R = ["L'équipe du laboratoire", "Une formation obligatoire à la tempéreuse", "Le mercredi 13 octobre, de 14 h à 16 h", "Au laboratoire", "Inès, cheffe chocolatière", "Le lundi 11 octobre", "Mme Haddad"]
    return dict(niveau=2, titre="La note de service en désordre", entreprise="Chocolaterie Maëlle", secteur="chocolaterie",
        contexte="Tu es assistant(e) à la Chocolaterie Maëlle. En copiant une note de service, un collègue a mélangé tous les morceaux. Tu la reconstruis, puis tu vérifies qu'elle est complète.", documents=[],
        parties=[P("Rédiger une note de service", "L'ordre de la note", "Remets les 7 morceaux dans l'ordre, du haut vers le bas de la note.", ["Morceau", "Place"], [[t, C(r, n, True)] for t, r in b],
                   "En-tête (entreprise, type, numéro, date), puis De / À / Copie, l'objet, le message, la personne à contacter et la signature.",
                   ["Dans le message, on présente d'abord la machine, puis « cette formation » : la phrase renvoie à la précédente.", "La signature de la direction termine toujours la note."], S_EX, True),
                 P("Vérifier une note", "Les questions à vérifier", "Retrouve dans la note la réponse à chaque question. Deux réponses de la liste ne servent pas.", ["Question", "Réponse"],
                   [["À qui s'adresse la note ?", C(R[0], R)], ["Quoi ?", C(R[1], R)], ["Quand a lieu la formation ?", C(R[2], R)], ["Où ?", C(R[3], R)], ["À qui poser une question ?", C(R[4], R)]],
                   "Pour écrire : qui ? quoi ? quand ? où ? comment ? à qui s'adresser ?", ["Le 11 octobre est l'arrivée de la machine, pas la formation.", "Mme Haddad reçoit seulement une copie."], S_METH, True),
                 P("Classer une note", "Le classement", "La note est diffusée. Tu la classes dans l'espace partagé « Maëlle-Commun ».", ["Élément", "Ton choix"],
                   [["Dossier", C("Laboratoire › Notes de service › 2027", ["Laboratoire › Notes de service › 2027", "Bureau › Contrats", "Mes documents (sur mon ordinateur)"])],
                    ["Nom du fichier", C("2027-10-01_NS-09_formation-tempereuse.pdf", ["2027-10-01_NS-09_formation-tempereuse.pdf", "2027-10-13_NS-09_formation-tempereuse.pdf", "2027-10-01_NI-09_formation-tempereuse.pdf", "note tempéreuse.docx"])],
                    ["Qui peut lire ?", C("Tout le personnel", ["Tout le personnel", "Seulement la direction", "Les clients et le personnel"])],
                    ["Qui peut modifier ?", C("La direction et l'assistant(e)", ["La direction et l'assistant(e)", "Tout le personnel", "Personne"])]],
                   A_NOM + " La date du nom est celle de la note.", ["Date de la note : 1er octobre. Le 13 octobre est la date de la formation.", "Tout le personnel peut lire, mais seules la direction et l'assistant(e) peuvent modifier."], S_NOTE, True)])


def ex6():
    return dict(niveau=2, titre="Compléter une note de service", entreprise="Imprimerie Graphéa", secteur="imprimerie",
        contexte="Tu es assistant(e) à l'Imprimerie Graphéa. Mme Nguyen, la directrice, t'envoie un courriel : tu dois en tirer une note de service complète, la diffuser et la classer.",
        documents=[dict(titre="Courriel de Mme Nguyen", texte=["Bonjour,", "Deux opérateurs se sont plaints du bruit, et Chloé est en arrêt à cause de ses oreilles. À partir du lundi 15 mars 2027, le port des bouchons d'oreilles devient obligatoire dans l'atelier d'impression. Les boîtes seront posées à l'entrée de l'atelier.",
                        "C'est notre note de service n° 3 de l'année. Datez-la d'aujourd'hui, vendredi 5 mars 2027, et mettez-moi en copie. Pour les questions, l'équipe s'adresse à Lucas, chef d'atelier.", "Merci. Mme Nguyen"]),
                   dict(titre="À savoir", liste=["Les 11 salariés de l'atelier n'ont pas d'ordinateur. Réunion d'équipe chaque lundi matin.", "Règle de nommage : AAAA-MM-JJ_type-numéro_objet.pdf (numéro sur 2 chiffres).", "Pour cette note, l'objet du nom de fichier est « bouchons-oreilles »."])],
        parties=[P("Rédiger une note de service", "L'en-tête", "Complète le haut de la note.", ["Élément", "Ta réponse"],
                   [["Type d'écrit", C(NS, [NS, NI, "Compte rendu"])], ["Numéro : 2027-…", X("03", "3", "2027-03")], ["Date de la note", C("5 mars 2027", ["5 mars 2027", "15 mars 2027", "8 mars 2027"])],
                    ["De", C("La direction", ["La direction", "Lucas", "L'atelier d'impression"])], ["À", C("Les salariés de l'atelier d'impression", ["Les salariés de l'atelier d'impression", "Tout le personnel et les clients", "Chloé"])],
                    ["Copie", C("Mme Nguyen", ["Mme Nguyen", "Chloé", "Personne"])],
                    ["Objet", C("Port obligatoire des bouchons d'oreilles", ["Port obligatoire des bouchons d'oreilles", "Problème de bruit", "Arrêt de Chloé", "Atelier"])]],
                   "Une note de service est datée, numérotée et signée par la direction. L'objet dit la consigne en quelques mots.",
                   ["La consigne est obligatoire : c'est une note de service.", "La date de la note (5 mars) n'est pas la date où la consigne commence (15 mars)."], S_EX, True),
                 P("Rédiger une note de service", "Le message", "Choisis ce que tu écris dans le corps de la note.", ["Élément", "Ta réponse"],
                   [["Consigne", C("Le port des bouchons d'oreilles est obligatoire", ["Le port des bouchons d'oreilles est obligatoire", "Le port des bouchons d'oreilles est conseillé", "Les opérateurs se plaignent du bruit"])],
                    ["À partir de quand ?", C("Le lundi 15 mars 2027", ["Le lundi 15 mars 2027", "Le vendredi 5 mars 2027", "Dès que possible"])],
                    ["Où ?", C("Dans l'atelier d'impression", ["Dans l'atelier d'impression", "Au bureau", "Dans toute l'entreprise"])],
                    ["Où trouver les bouchons ?", C("À l'entrée de l'atelier", ["À l'entrée de l'atelier", "Au bureau de Mme Nguyen", "Chez Lucas"])],
                    ["À qui s'adresser ?", C("À Lucas, chef d'atelier", ["À Lucas, chef d'atelier", "À Chloé", "À Mme Nguyen"])],
                    ["Que dis-tu de l'arrêt de Chloé ?", C("Rien : c'est une donnée de santé", ["Rien : c'est une donnée de santé", "Qu'elle est en arrêt à cause du bruit", "Qu'elle est en arrêt, sans donner son nom de famille"])]],
                   "Pour écrire : qui ? quoi ? quand ? où ? comment ? à qui s'adresser ? Ne garde du courriel que ce qui est utile aux salariés.",
                   ["Le motif de l'arrêt de Chloé est une donnée de santé, et il ne sert à rien pour appliquer la consigne : on ne l'écrit pas."], S_NOTE, True),
                 P("Diffuser et classer", "La diffusion et le classement", "Termine le travail.", ["Élément", "Ta réponse"],
                   [["Diffusion", C("Affichage à l'atelier et annonce à la réunion du lundi", ["Affichage à l'atelier et annonce à la réunion du lundi", "Courriel aux 11 salariés de l'atelier", "Dossier partagé seulement"])],
                    ["Nom du fichier", X("2027-03-05_NS-03_bouchons-oreilles.pdf")], ["Qui peut lire ?", C("Tout le personnel", ["Tout le personnel", "Mme Nguyen seulement"])]],
                   "L'atelier n'a pas d'ordinateur : pense à la façon dont les salariés verront la note. " + A_NOM,
                   ["Piège : envoyer un courriel à des salariés sans ordinateur.", "Nom : date de la note (2027-03-05), type et numéro (NS-03), objet (bouchons-oreilles)."], S_NOTE, True)])


def ex7():
    D = ["On peut l'afficher", "À protéger (accès réservé)"]
    d = [("Les prénoms et les dates du planning d'astreinte", 0), ("Le téléphone portable personnel d'un salarié", 1), ("L'adresse d'un salarié", 1), ("Le numéro du téléphone d'astreinte de l'entreprise", 0),
         ("Le motif d'un arrêt maladie", 1), ("L'absence d'un collègue et le nom de son remplaçant", 0), ("Les documents confidentiels de la réunion des associés", 1), ("L'heure de la réunion d'équipe", 0)]
    K = ["Donnée de santé", "Autre donnée personnelle", "Pas une donnée personnelle"]
    return dict(niveau=2, titre="Afficher ou protéger ?", entreprise="Textiles Arlequin", secteur="atelier de couture",
        contexte="Tu es assistant(e) chez Textiles Arlequin. Le panneau de l'atelier est visible par les clients qui visitent. Avant d'y afficher quoi que ce soit, tu vérifies ce qui doit rester protégé.", documents=[],
        parties=[P("Données personnelles", "Ce qui va au panneau", "Pour chaque élément, décide s'il peut être affiché.", ["Élément", "Décision"], [[t, C(D[i], D, True)] for t, i in d], A_PERSO,
                   ["Portables personnels et adresses : la direction les garde dans un dossier à accès réservé.", "Le téléphone d'astreinte appartient à l'entreprise : on peut l'afficher.", "Les documents des associés ne sont pas des données personnelles, mais ils sont confidentiels."], S_JEU, True),
                 P("Données personnelles", "Le type de donnée", "Classe chaque donnée.", ["Donnée", "Type"],
                   [["L'opération du genou d'un salarié", C(K[0], K)], ["Le portable personnel d'Emma", C(K[1], K)], ["Les horaires d'ouverture de la boutique", C(K[2], K)], ["L'adresse de Jade", C(K[1], K)], ["L'allergie d'un salarié", C(K[0], K)]],
                   "Donnée personnelle : toute information sur une personne. La santé est une donnée sensible.", ["Une donnée de santé est aussi une donnée personnelle, mais elle est encore plus protégée : c'est une donnée sensible."], S_VOCA, True),
                 P("Réécrire un message", "Le bon message", "Choisis la version que tu peux diffuser à l'atelier.", ["Situation", "Message"],
                   [["Emma est absente 3 semaines pour un examen médical. Jade la remplace.", C("Emma est absente 3 semaines ; Jade la remplace.", ["Emma est absente 3 semaines ; Jade la remplace.", "Emma est absente 3 semaines pour un examen médical ; Jade la remplace.", "Emma a un problème de santé."])],
                    ["En juillet, un salarié répond aux alarmes de l'atelier.", C("En cas d'alarme, appelez le téléphone d'astreinte. Planning ci-dessous (prénoms et dates).", ["En cas d'alarme, appelez le téléphone d'astreinte. Planning ci-dessous (prénoms et dates).", "En cas d'alarme, appelez le salarié chez lui. Portables et adresses ci-dessous.", "En cas d'alarme, débrouillez-vous."])]],
                   A_PERSO, ["Dans les deux cas, le message reste utile sans la donnée personnelle."], S_INFOS, True)])


def ex8():
    F = ["Atelier › Notes de service › 2027", "Atelier › Notes d'information › 2027", "Bureau › Contrats", "Bureau › Procédures", "Direction › Associés"]
    L = ["Tout le personnel", "Le bureau", "Les associés et la direction"]
    f = [("Note de service n° 6 du 30 août 2027 : port des gants", F[0], L[0]), ("Note d'information n° 4 du 14 juin 2027 : nouvelle mutuelle", F[1], L[0]), ("Contrat d'entretien des locaux", F[2], L[1]),
         ("Procédure de vérification des RIB", F[3], L[1]), ("Comptes à approuver par les associés", F[4], L[2]), ("Note de service n° 7 du 6 septembre 2027 : rangement des bidons", F[0], L[0])]
    return dict(niveau=3, titre="Ranger l'espace partagé", entreprise="Savonnerie Azur", secteur="savonnerie artisanale",
        contexte="Tu es assistant(e) à la Savonnerie Azur. Six documents traînent sur les bureaux des ordinateurs. La direction veut que tout soit rangé dans « Azur-Commun », bien nommé, avec les bons droits d'accès.",
        documents=[dict(titre="Les dossiers d'« Azur-Commun »", liste=F), dict(titre="Règles de la maison", liste=["Nom des notes : AAAA-MM-JJ_type-numéro_objet.pdf, numéro sur 2 chiffres.", "Les notes affichées à l'atelier peuvent être lues par tout le personnel.",
                        "Contrats et procédures : lecture pour le bureau.", "Les documents des associés sont confidentiels."])],
        parties=[P("Classer et donner des droits", "Le classement et les droits", "Pour chaque document, choisis le dossier et les personnes qui peuvent le lire.", ["Document", "Dossier", "Qui peut lire ?"], [[t, C(d, F, True), C(l, L, True)] for t, d, l in f],
                   "Classer : ranger au bon endroit, avec un nom clair. Droits d'accès : qui peut lire, qui peut modifier un dossier.",
                   ["Une procédure RIB est une consigne de sécurité pour le bureau : elle ne circule pas ailleurs.", "Comptes des associés : dossier à accès réservé."], S_NOTE, True),
                 P("Nommer un fichier", "Les noms de fichiers", "Écris le nom complet des trois notes. Utilise les objets « gants », « mutuelle » et « rangement-bidons ».", ["Note", "Nom du fichier"],
                   [["Note de service n° 6", X("2027-08-30_NS-06_gants.pdf")], ["Note d'information n° 4", X("2027-06-14_NI-04_mutuelle.pdf")], ["Note de service n° 7", X("2027-09-06_NS-07_rangement-bidons.pdf")]], A_NOM,
                   ["2027-08-30_NS-06_gants.pdf", "2027-06-14_NI-04_mutuelle.pdf", "2027-09-06_NS-07_rangement-bidons.pdf"], S_EX, True),
                 P("Une seule version à jour", "Les réponses aux collègues", "Tes collègues contestent ton rangement. Leurs phrases sont-elles vraies ou fausses ?", ["Phrase", "Réponse"],
                   [["« Chacun peut garder sa copie, c'est plus sûr. »", C("Faux", VF, True)], ["« Avec une seule version dans le dossier partagé, personne ne travaille sur un document périmé. »", C("Vrai", VF, True)],
                    ["« La sauvegarde de nuit évite de perdre les fichiers. »", C("Vrai", VF, True)], ["« Les droits d'accès servent seulement à gagner de la place. »", C("Faux", VF, True)]],
                   "Un seul endroit pour la version à jour : le dossier partagé, avec des droits d'accès.", ["Avec une copie par personne, on ne sait plus laquelle est à jour.", "Les droits d'accès protègent le document : ils disent qui peut lire et qui peut modifier."], S_REGLES, True)])


def ex9():
    DE = ["La cuisine", "Le bureau", "Les associés", "Tout le monde"]
    TY = [NS, NI, "Annonce orale", "Courriel court", "Convocation"]
    SU = ["Affichage en cuisine et annonce au briefing", "Annonce au briefing seulement", "Messagerie et dossier partagé", "Messagerie et agenda partagé", "Courriel à tout le personnel"]
    return dict(niveau=3, titre="Les informations de la semaine", entreprise="Restaurant Le Pressoir", secteur="restaurant",
        contexte="Tu es assistant(e) au restaurant Le Pressoir. Nous sommes le lundi 24 mai 2027. La gérante te laisse cinq informations et te demande de tout organiser : destinataires, type de message, support, confidentialité.",
        documents=[dict(titre="Les informations à diffuser", liste=["I1. À partir du mardi 1er juin, la cuisine doit afficher les allergènes de chaque plat du jour. C'est obligatoire.", "I2. Le bureau doit consulter le tableau de suivi des contrats, qui vient d'être mis à jour.",
                        "I3. Les associés se réunissent le jeudi 10 juin à 18 h pour approuver les comptes.", "I4. Lina, cuisinière, est absente jusqu'au 18 juin à cause d'une fracture. Marc la remplace.", "I5. L'entretien de la hotte change de prestataire. En cas de panne, la cuisine prévient Marc comme d'habitude."]),
                   dict(titre="À savoir", liste=["Cuisine : 6 personnes, sans ordinateur. Briefing chaque jour à 11 h.", "Bureau : 2 personnes, avec messagerie, agenda partagé et dossier partagé.", "Associés : 3 personnes, à distance, avec messagerie et agenda partagé."])],
        parties=[P("Organiser la diffusion", "Le plan de diffusion", "Complète le plan. Pour I4, le message est seulement oral, au briefing.", ["Information", "Destinataires", "Type de message", "Support"],
                   [["I1. Allergènes", C(DE[0], DE, True), C(NS, TY, True), C(SU[0], SU)], ["I2. Tableau des contrats", C(DE[1], DE, True), C(TY[3], TY, True), C(SU[2], SU)], ["I3. Réunion des associés", C(DE[2], DE, True), C(TY[4], TY, True), C(SU[3], SU)],
                    ["I4. Absence de Lina", C(DE[0], DE, True), C(TY[2], TY, True), C(SU[1], SU)], ["I5. Entretien de la hotte", C(DE[0], DE, True), C(NI, TY, True), C(SU[0], SU)]],
                   "Les 4 questions : qui ? quand ? comment les destinataires la verront ? où la classer ? " + A_NOTE,
                   ["I1 : une consigne obligatoire pour des salariés sans ordinateur, donc une note de service affichée et annoncée.", "I2 : un document de travail à consulter. Un court courriel prévient qu'il est à jour.",
                    "I3 : une date à bloquer, donc une convocation et une invitation dans l'agenda.", "I5 : on informe, personne ne change sa façon de faire. C'est une note d'information."], S_INFOS, True),
                 P("Données personnelles", "La donnée à protéger", "Une des informations contient une donnée qu'il ne faut pas diffuser.", ["Question", "Réponse"],
                   [["Quelle information ?", C("I4", ["I1", "I2", "I3", "I4", "I5"], True)], ["Quelle donnée ?", C("La fracture de Lina", ["La fracture de Lina", "Le prénom de Marc", "La date du 18 juin"])],
                    ["Que dis-tu au briefing ?", C("Lina est absente jusqu'au 18 juin ; Marc la remplace.", ["Lina est absente jusqu'au 18 juin ; Marc la remplace.", "Lina a une fracture ; Marc la remplace jusqu'au 18 juin.", "Je ne peux rien dire du tout."])]],
                   A_PERSO, ["Le motif médical est une donnée de santé. L'équipe a seulement besoin de savoir qui est absent et qui remplace."], S_INFOS, True),
                 P("Nommer un fichier", "Les fichiers à classer", "Les deux notes sont datées du 24 mai 2027. Écris leurs noms avec les objets « allergenes » et « entretien-hotte ». Ce sont la note de service n° 2 et la note d'information n° 3.",
                   ["Note", "Nom du fichier"], [["I1. Allergènes", X("2027-05-24_NS-02_allergenes.pdf")], ["I5. Entretien de la hotte", X("2027-05-24_NI-03_entretien-hotte.pdf")]], A_NOM,
                   ["I1 : 2027-05-24_NS-02_allergenes.pdf", "I5 : 2027-05-24_NI-03_entretien-hotte.pdf"], S_EX, True),
                 P("Pourquoi pas un courriel à tous ?", "Ta réponse à la gérante", "La gérante demande : « Pourquoi ne pas tout envoyer par courriel à tout le monde ? » Quelles raisons sont valables ?", ["Raison", "Valable ?"],
                   [["La cuisine n'a pas d'ordinateur : elle ne lirait pas le courriel.", C("Oui", OUI_NON, True)], ["Un courriel ne laisse aucune trace écrite.", C("Non", OUI_NON, True)], ["Certaines informations sont confidentielles.", C("Oui", OUI_NON, True)],
                    ["Trop de messages : on ne lit plus rien.", C("Oui", OUI_NON, True)], ["Un courriel ne peut pas partir à plusieurs personnes.", C("Non", OUI_NON, True)]],
                   "Chacun ne doit recevoir que ce qui le concerne.", ["La messagerie laisse bien une trace écrite, et un courriel peut avoir plusieurs destinataires : ces deux raisons sont fausses."], S_INFOS, True)])


def ex10():
    V = ["Correct", "À corriger", "Manquant"]
    el = [("Type d'écrit", 1), ("Numéro", 0), ("Date de la note", 2), ("Destinataires", 1), ("Objet", 1), ("Date de début de la consigne", 2), ("Lieu", 0), ("Personne à contacter", 2), ("Phrase sur Rayan", 1), ("Signature", 0)]
    return dict(niveau=3, titre="Corriger la note d'un collègue", entreprise="Atelier Cuir Marin", secteur="maroquinerie",
        contexte="Tu es assistant(e) à l'Atelier Cuir Marin. Un collègue a préparé une note en vitesse. Avant de la faire signer, la direction te demande de la contrôler, de la corriger, puis de la diffuser et de la classer.",
        documents=[dict(titre="Le brouillon du collègue", texte=["ATELIER CUIR MARIN · NOTE D'INFORMATION n° 2027-10", "De : la direction · À : tout le personnel et les clients", "Objet : gants",
                        "Rayan s'est ouvert la main et il a été opéré jeudi. L'utilisation des cutters avec le gant de protection est donc obligatoire à l'atelier. Merci à tous.", "La direction"]),
                   dict(titre="Les consignes de la direction", texte=["« La note part aujourd'hui, mardi 2 novembre 2027. La règle s'applique à partir du lundi 8 novembre 2027, pour les 5 salariés de l'atelier. En cas de question, ils voient Manon, cheffe d'atelier. »"]),
                   dict(titre="À savoir", liste=["L'atelier n'a pas d'ordinateur. Réunion chaque lundi.", "Le collègue a enregistré son brouillon sous le nom « note.docx », sur son bureau."])],
        parties=[P("Vérifier une note", "Le contrôle du brouillon", "Pour chaque élément du brouillon, dis s'il est correct, à corriger ou manquant.", ["Élément", "Ton contrôle"], [[t, C(V[i], V, True)] for t, i in el],
                   "Vérifie le type d'écrit, le numéro, la date, puis : qui ? quoi ? quand ? où ? à qui s'adresser ? Et aucune donnée personnelle.",
                   ["Type : une consigne obligatoire demande une note de service.", "Destinataires : les clients ne sont pas concernés.", "Objet : « gants » est trop vague.", "Phrase sur Rayan : sa blessure et son opération sont des données de santé, à supprimer.",
                    "Il manque la date de la note, la date de début et la personne à contacter."], S_PIEGES),
                 P("Rédiger une note de service", "La version corrigée", "Choisis les éléments de la bonne version.", ["Élément", "Version corrigée"],
                   [["Type d'écrit", C(NS, [NS, NI, "Compte rendu"])], ["Date de la note", C("2 novembre 2027", ["2 novembre 2027", "8 novembre 2027", "10 novembre 2027"])], ["À", C("Les salariés de l'atelier", ["Les salariés de l'atelier", "Tout le personnel et les clients", "Rayan"])],
                    ["Objet", C("Gant de protection obligatoire avec les cutters", ["Gant de protection obligatoire avec les cutters", "Accident de Rayan", "Gants", "Information importante"])], ["À partir du", C("Lundi 8 novembre 2027", ["Lundi 8 novembre 2027", "Mardi 2 novembre 2027", "Jeudi prochain"])],
                    ["Contact", C("Manon, cheffe d'atelier", ["Manon, cheffe d'atelier", "Rayan", "Les clients"])], ["Phrase sur Rayan", C("Je la supprime", ["Je la supprime", "Je remplace « opéré » par « soigné »", "Je la laisse : elle explique la règle"])]],
                   "Une note de service donne une consigne ; elle est datée, numérotée et signée par la direction.",
                   ["La règle se comprend sans parler de Rayan. Même adoucie, la phrase parlerait encore de sa santé."], S_NOTE, True),
                 P("Diffuser et classer", "La diffusion et le classement", "Termine le travail avec l'objet « gants-cutters » pour le nom du fichier.", ["Élément", "Ta réponse"],
                   [["Diffusion", C("Affichage à l'atelier et annonce à la réunion", ["Affichage à l'atelier et annonce à la réunion", "Courriel aux 5 salariés de l'atelier", "Affichage dans la vitrine de la boutique"])], ["Nom du fichier", X("2027-11-02_NS-10_gants-cutters.pdf")],
                    ["Dossier", C("CuirMarin-Commun › Atelier › Notes de service › 2027", ["CuirMarin-Commun › Atelier › Notes de service › 2027", "Le bureau de l'ordinateur du collègue", "CuirMarin-Commun › Bureau › Contrats"])],
                    ["Qui peut lire ?", C("Tout le personnel", ["Tout le personnel", "Le collègue seulement", "Tout le personnel et les clients"])], ["Qui peut modifier ?", C("La direction et l'assistant(e)", ["La direction et l'assistant(e)", "Tout le personnel", "Manon seulement"])]],
                   A_NOM + " Range la note au bon endroit, avec les bons droits d'accès.", ["Nom : date de la note (2027-11-02), note de service n° 10 (NS-10), objet (gants-cutters).", "La note est rangée dans le dossier partagé, sauvegardé : on la retrouvera facilement."], S_NOTE, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
