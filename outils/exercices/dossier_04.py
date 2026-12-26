"""Dossier 4 · Actualiser les bases de données internes : 10 exercices à compléter.
Règles : cours D4. Entreprises, personnes et coordonnées inventées."""
from commun import *

COMPETENCE = "2.1.3"
S_VOCA = "D4 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_ANOM = "D4 · Fiche élève, partie 3 « Les 4 anomalies à chercher » · Fiche professeur, corrigé de l'exercice"
S_METH = "D4 · Fiche élève, partie 4 « Mettre à jour sans se tromper »"
S_RGPD = "D4 · Fiche élève, partie 5 « Les règles de sécurité et le RGPD »"
S_JEU = "D4 · Fiche professeur, corrigé du jeu écrit (les 4 messages)"
AN = ["Doublon", "Champ vide", "Erreur de format", "Donnée périmée"]
AN0 = ["Aucune"] + AN
DEC = ["Je modifie", "Je crée", "J'archive", "Je ne touche à rien, je vérifie"]
A_ANOM = "4 anomalies : doublon (deux lignes pour le même élément), champ vide, erreur de format (code postal sans 5 chiffres, courriel sans @), donnée périmée (l'information a changé)."
A_JOUR = "Dans le journal : date, code, champ modifié, ancienne valeur, nouvelle valeur, source."
A_DOUTE = "Source fiable : courrier signé ou coordonnées déjà connues. Un doute (RIB, urgence, adresse inconnue) : on ne modifie rien, on appelle au numéro déjà connu et on prévient la responsable."
COL = ["Code", "Raison sociale", "Code postal", "Téléphone", "Courriel", "Contact", "Délai (j)"]


def ex1():
    t = [["F01", "Papiers du Nord", "59000", "01 99 00 11 01", "contact@papiersnord-exemple.fr", "Mme Delmas", "4"], ["F02", "Encres & Cie", "33000", "01 99 00 11 02", "ventes@encres-exemple.fr", "M. Costa", "6"], ["F03", "Bureau Plus", "44000", "01 99 00 11 03", "pro@bureauplus-exemple.fr", "Mme Roy", "3"]]
    return EX(1, "Lire une table", "lumen", "Tu découvres le fichier fournisseurs du PGI. Avant de le modifier, tu apprends à le lire.", [tab("La table « Fournisseurs »", COL, t, True)],
        [choix("Vocabulaire de la base", "Le bon mot", "Qu'est-ce que c'est dans la base ?", ["Élément", "Terme"], [("Toute la ligne d'Encres & Cie", "Un enregistrement"), ("La colonne « Téléphone »", "Un champ"), ("Le code F03", "Un identifiant"), ("L'ensemble du tableau « Fournisseurs »", "Une table")],
               ["Un enregistrement", "Un champ", "Un identifiant", "Une table"], "Une ligne est un enregistrement, une colonne est un champ, le code unique est l'identifiant.", ["La table regroupe des informations du même type : ici, les fournisseurs."], S_VOCA),
         P("Lire une table", "Trouver une information", "Lis la table et réponds.", ["Question", "Réponse"], [["Combien d'enregistrements la table contient-elle ?", N(3)], ["Combien de champs chaque fournisseur a-t-il ?", N(7)], ["Quel est le code du fournisseur de Bordeaux (33000) ?", X("F02")], ["Quel fournisseur (code) livre le plus vite ?", X("F03")], ["Quel est le délai de Papiers du Nord, en jours ?", N(4)]],
           "Compte les lignes, puis les colonnes, sans la ligne des titres.", ["3 lignes et 7 colonnes : code, raison sociale, code postal, téléphone, courriel, contact, délai.", "Bureau Plus (F03) livre en 3 jours."], S_VOCA, True),
         vf("Identifiant", [("Deux fournisseurs peuvent avoir le même code.", 0), ("On cherche un fournisseur par son code pour ne pas créer de doublon.", 1), ("Un champ obligatoire peut rester vide.", 0), ("Le nom et le téléphone d'un contact sont des données personnelles.", 1)],
            "Le code est unique. Un champ obligatoire est toujours rempli.", ["Deux noms peuvent se ressembler, deux codes jamais.", "Les coordonnées d'une personne sont protégées par le RGPD."], S_METH)])


def ex2():
    t = [["S01", "Verrerie Sud", "13000", "01 99 00 22 01", "contact@verreriesud-exemple.fr", "M. Blanc", "5"], ["S02", "Huiles de Provence", "8400", "01 99 00 22 02", "ventes@huiles-exemple.fr", "Mme Faure", "7"], ["S03", "Cartons Fins", "69003", "01 99 00 22 03", "cartons.fins-exemple.fr", "M. Petit", "4"],
         ["S04", "Verreries du Sud", "13000", "01 99 00 22 01", "contact@verreriesud-exemple.fr", "M. Blanc", "5"], ["S05", "Parfums Réunis", "06130", "01 99 00 22 05", "pro@parfums-exemple.fr", "", "10"], ["S06", "Étiquettes Express", "31000", "01 99 00 22 06", "devis@etiquettes-exemple.fr", "Mme Lopez", "2"]]
    return EX(1, "Repérer les anomalies", "azur", "Une commande est partie à une mauvaise adresse. La gérante te demande de chercher les erreurs du fichier fournisseurs.", [tab("Le fichier fournisseurs", COL, t, True)],
        [choix("Anomalies", "Ligne par ligne", "Quelle anomalie vois-tu sur chaque ligne ?", ["Code", "Anomalie"], [("S02", "Erreur de format"), ("S03", "Erreur de format"), ("S04", "Doublon"), ("S05", "Champ vide"), ("S06", "Aucune")], ["Aucune"] + AN[:3], A_ANOM,
               ["S02 : code postal à 4 chiffres.", "S03 : courriel sans @.", "S04 : même téléphone et même courriel que S01.", "S05 : pas de contact."], S_ANOM, True),
         choix("Corriger une anomalie", "La correction", "Que faut-il faire pour chaque ligne ?", ["Code", "Correction"], [("S02", "Vérifier et compléter le code postal"), ("S03", "Vérifier et corriger le courriel"), ("S04", "Garder S01 et archiver S04"), ("S05", "Demander le nom de l'interlocuteur")],
               ["Vérifier et compléter le code postal", "Vérifier et corriger le courriel", "Garder S01 et archiver S04", "Demander le nom de l'interlocuteur"], "On vérifie toujours auprès du fournisseur. On archive un doublon, on ne l'efface pas.",
               ["On ne devine pas une donnée : on la demande au fournisseur.", "Archiver garde l'historique des factures."], S_ANOM)])


def ex3():
    ch = ["Raison sociale", "Code postal", "Téléphone", "Courriel", "Contact", "Délai"]
    so = ["Courrier signé", "Courriel de l'adresse connue", "Appel d'un inconnu"]
    return EX(1, "Tenir le journal des mises à jour", "barnier", "Trois fournisseurs t'ont écrit. Les sources sont fiables : tu modifies la base et tu notes chaque changement.",
        [tab("Extrait du fichier", ["Code", "Raison sociale", "Code postal", "Contact", "Délai (j)"], [["F11", "Casque & Co", "38000", "M. Roussel", "6"], ["F12", "Pneus Vallée", "63000", "Mme Morin", "5"], ["F13", "Selles Artisan", "25000", "M. Henry", "9"]], True),
         lst("Les messages reçus", "12 avril · courrier signé de Casque & Co : « Notre délai de livraison passe à 8 jours. »", "14 avril · courriel de l'adresse connue de Pneus Vallée : « Votre contact est maintenant M. Garcia. »", "15 avril · courrier signé de Selles Artisan : « Nous déménageons. Notre code postal est 25200. »")],
        [P("Journal des mises à jour", "Le journal", "Complète une ligne par message.", ["Date", "Code", "Champ modifié", "Ancienne valeur", "Nouvelle valeur", "Source"],
           [["12 avril", X("F11"), C("Délai", ch), N(6), N(8), C(so[0], so)], ["14 avril", X("F12"), C("Contact", ch), X("Mme Morin", "Morin"), X("M. Garcia", "Garcia"), C(so[1], so)], ["15 avril", X("F13"), C("Code postal", ch), X("25000"), X("25200"), C(so[0], so)]], A_JOUR,
           ["F11 · Délai · 6 → 8 · courrier signé.", "F12 · Contact · Mme Morin → M. Garcia · courriel de l'adresse connue.", "F13 · Code postal · 25000 → 25200 · courrier signé."], S_METH, True),
         vf("Journal des mises à jour", [("On garde l'ancienne valeur dans le journal.", 1), ("On note la source de l'information.", 1), ("Le journal ne sert que pour les créations.", 0)], "Le journal garde une trace de chaque changement.",
            ["L'ancienne valeur permet de retrouver l'historique et de corriger une erreur."], S_METH)])


def ex4():
    m = [("Courrier signé de Batteries Est : « Notre délai passe de 4 à 6 jours. »", "Fiable", DEC[0]), ("Courriel d'une adresse inconnue : « URGENT, nouveau RIB, inutile d'appeler. »", "Douteuse", DEC[3]),
         ("Courriel de l'adresse connue de Huiles Moteur : « Votre contact est Mme Lin. »", "Fiable", DEC[0]), ("Courrier signé de Filtres Pro, rencontré au salon : « Voici nos coordonnées complètes. » Il n'est pas dans la base.", "Fiable", DEC[1]),
         ("Un appel anonyme : « Pneus Express a changé d'adresse. »", "Douteuse", DEC[3]), ("Courrier signé de Freins Services : « Nous fermons définitivement. » Il a 14 factures dans la base.", "Fiable", DEC[2])]
    return EX(2, "Fiable ou douteux ?", "montel", "Six messages attendent dans ta corbeille. Avant de toucher au fichier fournisseurs, tu juges la source, puis tu décides.", [],
        [choix("Vérifier la source", "Source et décision", "Pour chaque message, choisis.", ["Message", "Source", "Décision"], m, [["Fiable", "Douteuse"], DEC], A_DOUTE,
               ["Adresse inconnue, urgence, interdiction d'appeler : ce sont les signes d'une fraude.", "Un appel anonyme n'est pas une source : on rappelle Pneus Express au numéro de la base.", "Freins Services a un historique : on l'archive, on ne l'efface pas."], S_JEU, True),
         choix("Conséquences", "Les risques d'un fichier faux", "Associe chaque erreur à sa conséquence.", ["Erreur dans la base", "Conséquence"], [("Mauvais code postal", "Commande envoyée à la mauvaise adresse"), ("Faux RIB", "Paiement sur un mauvais compte"), ("Délai trop court", "Commande passée trop tard")],
               ["Commande envoyée à la mauvaise adresse", "Paiement sur un mauvais compte", "Commande passée trop tard"], "Demande-toi à quoi sert chaque champ.", ["Le PGI sert à commander et à payer : si le fichier est faux, tout le reste est faux."], "D4 · Fiche professeur, corrigé des questions 1 à 5")])


def ex5():
    t = [["C01", "Cacao des Îles", "76600", "01 99 00 33 01", "export@cacao-exemple.fr", "M. Diallo", "12"], ["C02", "Sucre & Miel", "59", "01 99 00 33 02", "contact@sucre-exemple.fr", "Mme Kern", "5"], ["C03", "Noisettes du Lot", "46000", "01 99 00 33 03", "ventes@noisettes-exemple.fr", "", "7"], ["C04", "Cacao des Iles SARL", "76600", "01 99 00 33 01", "export@cacao-exemple.fr", "Diallo", "12"], ["C05", "Rubans Dorés", "42000", "01 99 00 33 05", "rubans(at)dores-exemple.fr", "M. Sall", "3"]]
    ch = ["Code postal", "Téléphone", "Courriel", "Contact", "Toute la ligne"]
    return EX(2, "Nettoyer le fichier fournisseurs", "maelle", "Avant Pâques, la chocolaterie passe ses grosses commandes. Tu nettoies le fichier, puis tu saisis les réponses des fournisseurs.",
        [tab("Le fichier avant nettoyage", COL, t, True), lst("Les réponses obtenues par téléphone, au numéro déjà connu", "Sucre & Miel : « Notre code postal est 59200. »", "Noisettes du Lot : « Votre contact est Mme Vidal. »", "Rubans Dorés : « Notre courriel est rubans@dores-exemple.fr. »")],
        [P("Anomalies", "Les anomalies", "Pour chaque code, indique le champ touché et l'anomalie.", ["Code", "Champ", "Anomalie"], [["C02", C("Code postal", ch, True), C(AN[2], AN)], ["C03", C("Contact", ch, True), C(AN[1], AN)], ["C04", C("Toute la ligne", ch, True), C(AN[0], AN)], ["C05", C("Courriel", ch, True), C(AN[2], AN)]], A_ANOM,
           ["C04 a le même téléphone et le même courriel que C01 : c'est le même fournisseur.", "Un courriel contient toujours @."], S_ANOM),
         P("Mettre à jour", "Les nouvelles valeurs", "Écris la valeur à saisir dans la base.", ["Code", "Nouvelle valeur"], [["C02 · code postal", X("59200", "59 200")], ["C03 · contact", X("Mme Vidal", "Vidal")], ["C05 · courriel", X("rubans@dores-exemple.fr")]], "Recopie sans faute, puis relis : format, orthographe, chiffres.",
           ["59200, Mme Vidal, rubans@dores-exemple.fr."], S_METH),
         P("Archiver", "Le doublon", "Que fais-tu de C01 et C04 ?", ["Question", "Réponse"], [["Code à garder", X("C01")], ["Code à archiver", X("C04")], ["Pourquoi archiver au lieu d'effacer ?", C("Pour garder l'historique des factures", ["Pour garder l'historique des factures", "Parce qu'effacer est plus long", "Pour pouvoir commander deux fois"])], ["Nombre de fournisseurs actifs après le nettoyage", N(4)]],
           "Archiver, c'est rendre inactif sans effacer.", ["C04 peut avoir des commandes et des factures attachées.", "5 lignes − 1 doublon archivé = 4 fournisseurs actifs."], S_RGPD, True)])


def ex6():
    return EX(2, "Un drôle de changement de RIB", "morvan", "Un courriel vient d'arriver au sujet d'une facture de 4 200 €. Ta responsable, Mme Perrin, est en réunion : à toi de réagir correctement.",
        [chp("La fiche de la base", ["Code", "F07 · Bois des Vosges"], ["Contact", "M. Klein"], ["Téléphone", "01 99 00 44 07"], ["Courriel", "compta@boisvosges-exemple.fr"]),
         txt("Le courriel reçu", "De : compta@bois-vosges-exemple.co", "URGENT. Nous avons changé de banque. Merci de payer notre facture de 4 200 € aujourd'hui sur le nouveau RIB ci-joint. Ne nous appelez pas, notre standard est en panne.", "M. Klein")],
        [choix("Fraude au RIB", "Les indices", "Ce détail doit-il t'alerter ?", ["Détail", "Alerte ?"], [("L'adresse finit par « .co » au lieu de « .fr »", "Oui"), ("Le message parle d'une facture", "Non"), ("On demande de payer aujourd'hui, en urgence", "Oui"), ("On interdit d'appeler", "Oui"), ("Le message est signé du nom du contact", "Non"), ("On demande de payer sur un nouveau compte", "Oui")], OUI_NON,
               "Signes d'une fraude : adresse différente, urgence, changement de banque, interdiction d'appeler.", ["Parler d'une facture ou connaître un nom n'a rien d'anormal, mais cela ne prouve rien non plus."], S_JEU, True),
         choix("Contre-appel", "Les bons réflexes", "Que fais-tu ?", ["Action", "Je le fais ?"], [("Modifier le RIB dans la base", "Non"), ("Appeler le 01 99 00 44 07", "Oui"), ("Répondre au courriel pour demander confirmation", "Non"), ("Appeler le numéro indiqué dans le courriel, s'il y en a un", "Non"), ("Bloquer le paiement en attendant", "Oui"), ("Prévenir Mme Perrin", "Oui")], OUI_NON, A_DOUTE,
               ["On appelle toujours au numéro déjà enregistré, jamais à celui du message.", "Répondre au courriel, c'est écrire au fraudeur."], S_JEU, True),
         P("Rendre compte", "Le message à Mme Perrin", "Complète ton message.", ["Phrase", "Mot manquant"], [["J'ai reçu une demande de changement de … pour Bois des Vosges.", C("RIB", ["RIB", "téléphone", "délai"])], ["L'expéditeur n'a pas la même … que dans notre fichier.", C("adresse", ["adresse", "signature", "facture"])], ["Je n'ai rien … dans la base.", C("modifié", ["modifié", "vérifié", "sauvegardé"])], ["Je propose d'… le paiement jusqu'à la vérification.", C("arrêter", ["arrêter", "avancer", "augmenter"])]],
           "Dis ce que tu as reçu, ce qui t'alerte, ce que tu as fait et ce que tu proposes.", ["Une note claire : le fait, l'indice, la décision, la proposition."], S_JEU, True)])


def ex7():
    return EX(2, "Mettre à jour le fichier articles", "sport", "Le catalogue du fournisseur Gourdes Alpines change au 1er mai. Son courrier est signé : tu mets à jour la table « Articles ».",
        [tab("La table « Articles » avant la mise à jour", ["Code", "Désignation", "Prix d'achat HT", "Délai (j)", "État"], [["A101", "Gourde 50 cl", E(6.5), "5", "Actif"], ["A102", "Gourde 75 cl", E(7.8), "5", "Actif"], ["A103", "Gourde souple", E(4.2), "5", "Actif"]], True),
         lst("Le courrier signé de Gourdes Alpines (22 avril)", "La gourde 50 cl passe à 6,90 € HT.", "La gourde souple n'est plus fabriquée.", "Nouveau : gourde isotherme 1 L, à 12,40 € HT.", "Notre délai passe à 7 jours pour tous nos articles.")],
        [P("Créer, modifier, archiver", "L'action", "Quelle action pour chaque article ?", ["Article", "Action"], [["Gourde 50 cl", C("Modifier", ["Créer", "Modifier", "Archiver"], True)], ["Gourde 75 cl", C("Modifier", ["Créer", "Modifier", "Archiver"], True)], ["Gourde souple", C("Archiver", ["Créer", "Modifier", "Archiver"], True)], ["Gourde isotherme 1 L", C("Créer", ["Créer", "Modifier", "Archiver"], True)]],
           "Mise à jour = créer, modifier ou archiver un enregistrement.", ["La 75 cl ne change pas de prix, mais son délai change : il faut la modifier.", "La gourde souple a un historique d'achats : on l'archive."], S_VOCA),
         P("Mettre à jour", "La table au 1er mai", "Complète la table à jour.", ["Code", "Désignation", "Prix d'achat HT", "Délai (j)", "État"],
           [["A101", "Gourde 50 cl", L(6.9), N(7), C("Actif", ["Actif", "Archivé"], True)], ["A102", "Gourde 75 cl", L(7.8), N(7), C("Actif", ["Actif", "Archivé"], True)], ["A103", "Gourde souple", "4,20 €", "5", C("Archivé", ["Actif", "Archivé"], True)], [X("A104"), "Gourde isotherme 1 L", L(12.4), N(7), C("Actif", ["Actif", "Archivé"], True)]],
           "Relis le courrier phrase par phrase. Le nouvel article prend le code suivant.", ["A101 : 6,90 € et 7 jours. A102 : prix inchangé, 7 jours.", "A104 : code unique, à la suite de A103."], S_METH, True)])


def ex8():
    ch = ["Délai", "Contact", "Code postal", "Courriel", "Création"]
    return EX(3, "Les messages de la semaine", "lacombe", "La responsable, Mme Oriol, te transmet les messages reçus cette semaine. Tu décides, tu tiens le journal et tu lui rends compte.",
        [tab("Le fichier fournisseurs", ["Code", "Raison sociale", "Code postal", "Téléphone", "Courriel", "Contact", "Délai (j)"], [["B01", "Farines de Beauce", "28000", "01 99 00 55 01", "contact@farines-exemple.fr", "M. Leroy", "3"], ["B02", "Œufs Plein Air", "72000", "01 99 00 55 02", "ventes@oeufs-exemple.fr", "Mme Tran", "2"], ["B03", "Métal Déco", "25000", "01 99 00 55 03", "pro@metaldeco-exemple.fr", "M. Aubert", "10"]], True),
         lst("Les messages", "1 · 7 juin · courrier signé de Farines de Beauce : « Notre délai passe à 5 jours. »", "2 · 8 juin · courriel de compta@metal-deco-exemple.com : « Nouveau RIB, à utiliser dès ce soir. N'appelez pas. »", "3 · 9 juin · courriel de ventes@oeufs-exemple.fr : « Votre contact est maintenant M. Nori. »", "4 · 10 juin · courrier signé de Beurre des Prés, nouveau fournisseur : 14000 Caen, 01 99 00 55 04, contact@beurre-exemple.fr, Mme Hamel, 4 jours.")],
        [choix("Traiter un message", "La décision", "Que fais-tu de chaque message ?", ["Message", "Décision"], [("1 · Farines de Beauce", DEC[0]), ("2 · « Métal Déco »", DEC[3]), ("3 · Œufs Plein Air", DEC[0]), ("4 · Beurre des Prés", DEC[1])], DEC, A_DOUTE,
               ["Message 2 : l'adresse n'est pas celle du fichier, il y a urgence et on interdit d'appeler."], S_JEU, True),
         P("Journal des mises à jour", "Le journal", "Complète les lignes du journal.", ["Date", "Code", "Champ", "Ancienne valeur", "Nouvelle valeur"], [["7 juin", X("B01"), C("Délai", ch, True), N(3), N(5)], ["9 juin", X("B02"), C("Contact", ch, True), X("Mme Tran", "Tran"), X("M. Nori", "Nori")], ["10 juin", X("B04"), C("Création", ch, True), "(aucune)", X("Beurre des Prés")]], A_JOUR,
           ["Une ligne par changement, et rien pour le message 2 : la base n'a pas bougé.", "Le nouveau fournisseur prend le code B04, à la suite de B03."], S_METH, True),
         P("Rendre compte", "La note à Mme Oriol", "Complète la note.", ["Question", "Réponse"], [["Combien de fournisseurs ont été modifiés ?", N(2)], ["Combien de fournisseurs ont été créés ?", N(1)], ["Quel message est douteux ? (numéro)", N(2)], ["Quel numéro appeler pour vérifier ?", C("01 99 00 55 03", ["01 99 00 55 01", "01 99 00 55 02", "01 99 00 55 03", "01 99 00 55 04"], True)], ["Combien de fournisseurs la base contient-elle maintenant ?", N(4)]],
           "On vérifie au numéro déjà enregistré dans la base.", ["Modifiés : B01 et B02. Créé : B04. 3 + 1 = 4 fournisseurs.", "Métal Déco (B03) : 01 99 00 55 03."], S_JEU, True)])


def ex9():
    return EX(3, "Remettre un fichier en état", "arlequin", "Le fichier fournisseurs n'a pas été relu depuis deux ans. On te donne trois sources fiables pour le remettre en état.",
        [tab("Le fichier actuel", ["Code", "Raison sociale", "Code postal", "Courriel", "Délai (j)"], [["T01", "Tissus Lyonnais", "69001", "contact@tissus-exemple.fr", "4"], ["T02", "Boutons Rétro", "7500", "ventes@boutons-exemple.fr", "6"], ["T03", "Fils de Lin", "80000", "lin.fils-exemple.fr", "5"], ["T04", "Tissus Lyonais", "69001", "contact@tissus-exemple.fr", "4"], ["T05", "Laines du Causse", "12100", "pro@laines-exemple.fr", "8"]], True),
         lst("Les sources", "Courrier signé de Tissus Lyonnais, 3 mai : « Délai : 6 jours. »", "Courriel de l'adresse connue de Boutons Rétro, 4 mai : « Code postal : 75011. »", "Appel de ta part à Fils de Lin, au numéro du fichier, 5 mai : « Courriel : lin@fils-exemple.fr. »")],
        [choix("Anomalies", "Le diagnostic", "Quelle est l'anomalie de chaque ligne ?", ["Code", "Anomalie"], [("T01 · délai", AN[3]), ("T02 · code postal", AN[2]), ("T03 · courriel", AN[2]), ("T04 · toute la ligne", AN[0]), ("T05", "Aucune")], AN0, A_ANOM,
               ["T01 : le délai a changé chez le fournisseur, l'ancien est périmé.", "T04 : même courriel et même code postal que T01, le nom est mal écrit."], S_ANOM, True),
         P("Mettre à jour", "Le fichier à jour", "Complète le fichier après tes corrections.", ["Code", "Raison sociale", "Code postal", "Courriel", "Délai (j)", "État"],
           [["T01", "Tissus Lyonnais", "69001", "contact@tissus-exemple.fr", N(6), C("Actif", ["Actif", "Archivé"], True)], ["T02", "Boutons Rétro", X("75011", "75 011"), "ventes@boutons-exemple.fr", "6", C("Actif", ["Actif", "Archivé"], True)], ["T03", "Fils de Lin", "80000", X("lin@fils-exemple.fr"), "5", C("Actif", ["Actif", "Archivé"], True)], ["T04", "Tissus Lyonais", "69001", "contact@tissus-exemple.fr", "4", C("Archivé", ["Actif", "Archivé"], True)], ["T05", "Laines du Causse", "12100", "pro@laines-exemple.fr", N(8), C("Actif", ["Actif", "Archivé"], True)]],
           "Ne change que ce qu'une source fiable confirme.", ["T04 est archivé, pas effacé : il peut avoir des factures.", "T05 : aucune source, aucune anomalie, donc aucun changement."], S_METH, True),
         P("Journal des mises à jour", "Une ligne du journal", "Complète la ligne du 4 mai.", ["Rubrique", "Valeur"], [["Code", X("T02")], ["Champ modifié", C("Code postal", ["Code postal", "Courriel", "Délai", "Contact"])], ["Ancienne valeur", X("7500")], ["Nouvelle valeur", X("75011", "75 011")], ["Source", C("Courriel de l'adresse connue", ["Courriel de l'adresse connue", "Courrier signé", "Appel téléphonique"])]], A_JOUR, ["4 mai · T02 · Code postal · 7500 → 75011 · courriel de l'adresse connue."], S_METH),
         vf("Sécurité et RGPD", [("Le mot de passe du PGI se partage avec un collègue absent.", 0), ("Seules les personnes autorisées modifient la base.", 1), ("On ne garde que les données personnelles nécessaires, exactes et à jour.", 1), ("La base est sauvegardée régulièrement.", 1)], "Accès limité, mot de passe secret, sauvegarde, données utiles seulement.", ["On ne partage jamais son mot de passe : on saurait que « quelqu'un » a modifié, mais pas qui."], S_RGPD)])


def ex10():
    J = ["Conforme", "Source douteuse", "Ancienne valeur oubliée", "Suppression interdite", "Mauvais champ"]
    return EX(3, "Contrôler le journal d'un collègue", "graphea", "Avant de valider le mois, tu contrôles le journal des mises à jour tenu par Sofiane, intérimaire. Certaines lignes ne respectent pas les règles.",
        [tab("Le journal de Sofiane", ["Ligne", "Code", "Champ", "Ancienne valeur", "Nouvelle valeur", "Source"], [["1", "P03", "Délai", "5", "7", "Courrier signé"], ["2", "P08", "RIB", "RIB du fichier", "Nouveau RIB", "Courriel urgent, adresse inconnue"], ["3", "P05", "Contact", "", "Mme Sy", "Courriel de l'adresse connue"], ["4", "P11", "Toute la ligne", "Encres Mercier", "Effacé (22 factures)", "Doublon de P02"], ["5", "P06", "Contact", "Mme Ali", "33700", "Courrier signé : nouveau code postal"], ["6", "P09", "Courriel", "info@reliure-exemple.fr", "pro@reliure-exemple.fr", "Courrier signé"]], True),
         txt("Note", "P05 avait un contact dans la base avant la modification : M. Weber.")],
        [choix("Contrôler le journal", "Le contrôle", "Juge chaque ligne.", ["Ligne", "Ton avis"], [("1 · P03", J[0]), ("2 · P08", J[1]), ("3 · P05", J[2]), ("4 · P11", J[3]), ("5 · P06", J[4]), ("6 · P09", J[0])], J, A_JOUR + " On n'efface pas un fournisseur qui a des factures.",
               ["Ligne 2 : un changement de RIB se vérifie par téléphone, au numéro connu.", "Ligne 3 : l'ancienne valeur (M. Weber) manque.", "Ligne 4 : on archive un doublon qui a des factures.", "Ligne 5 : 33700 est un code postal, pas un contact."], S_METH, True),
         P("Corriger", "Les corrections", "Que fais-tu pour réparer ?", ["Ligne", "Correction"], [["2", C("Remettre l'ancien RIB et appeler le fournisseur", ["Remettre l'ancien RIB et appeler le fournisseur", "Restaurer la ligne et l'archiver", "Remettre Mme Ali et saisir le code postal au bon endroit", "Écrire M. Weber dans l'ancienne valeur"])],
                                                                                              ["3", C("Écrire M. Weber dans l'ancienne valeur", ["Remettre l'ancien RIB et appeler le fournisseur", "Restaurer la ligne et l'archiver", "Remettre Mme Ali et saisir le code postal au bon endroit", "Écrire M. Weber dans l'ancienne valeur"])],
                                                                                              ["4", C("Restaurer la ligne et l'archiver", ["Remettre l'ancien RIB et appeler le fournisseur", "Restaurer la ligne et l'archiver", "Remettre Mme Ali et saisir le code postal au bon endroit", "Écrire M. Weber dans l'ancienne valeur"])],
                                                                                              ["5", C("Remettre Mme Ali et saisir le code postal au bon endroit", ["Remettre l'ancien RIB et appeler le fournisseur", "Restaurer la ligne et l'archiver", "Remettre Mme Ali et saisir le code postal au bon endroit", "Écrire M. Weber dans l'ancienne valeur"])]],
           "Le journal et la sauvegarde servent à cela : retrouver l'ancienne valeur.", ["C'est grâce à l'ancienne valeur notée dans le journal que l'on peut réparer la ligne 5."], S_RGPD, True),
         P("Règles", "Deux règles pour le service", "Complète les règles à afficher.", ["Règle", "Mot manquant"], [["Une modification = une source … et une ligne de journal.", C("fiable", ["fiable", "rapide", "écrite à la main"])], ["Aucun changement de RIB sans …", C("contre-appel", ["contre-appel", "courriel", "mot de passe"])], ["Avant de créer, chercher par … pour éviter un doublon.", C("code", ["code", "prix", "date"])]],
           "Reprends la méthode : source, code, journal.", ["Ces règles gardent le fichier fiable."], S_JEU, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
