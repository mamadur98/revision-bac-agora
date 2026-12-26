"""Dossier 5 · Prendre en compte les contraintes réglementaires : 10 exercices à compléter.
Règles : cours D5. Fabricants de jouets, chiffres et numéros inventés."""
from commun import *

COMPETENCE = "2.1.4"
S_VOCA = "D5 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_DOM = "D5 · Fiche élève, partie 3 « Les trois domaines de contraintes »"
S_ETIQ = "D5 · Fiche élève, partie 4 « Vérifier une étiquette de jouet » · Fiche professeur, corrigé de l'exercice"
S_PIEGES = "D5 · Fiche élève, partie 5 « Les pièges à éviter »"
S_JEU = "D5 · Fiche professeur, réponses attendues du jeu oral"
S_PROF = "D5 · Fiche professeur, « Ce que je dis » et corrigé des questions 1 à 5"
S_SUIVI = "D5 · Dossier élève, tableau de suivi des obligations · Fiche professeur, corrigé des questions 4 et 5"
DOM = ["Le produit", "Les salariés", "L'environnement"]
AVERT = "Attention. Ne convient pas aux enfants de moins de 36 mois. Petits éléments. Risque d'étouffement."
A_DOM = "Le produit : CE, essais EN 71, avertissements, adresse, lot. Les salariés : DUERP, EPI, FDS. L'environnement : éco-organisme, quantités, éco-contribution."
A_ETIQ = "Sur l'étiquette : marquage CE, avertissements en français avec le danger précis, nom et adresse du fabricant, numéro de lot ou de type."
A_DUERP = "Le DUERP est obligatoire dès le premier salarié. À partir de 11 salariés, il est mis à jour au moins chaque année."


def J(nom):
    return (nom, "fabricant de jouets en bois", "chez " + nom)


def ex1():
    return EX(1, "Ranger les obligations", J("Toupies & Cie"), "L'entreprise prépare un classeur « Réglementation » avec trois intercalaires. Tu ranges chaque obligation au bon endroit.", [],
        [choix("Les trois domaines", "Le bon intercalaire", "Dans quel domaine ranges-tu chaque obligation ?", ["Obligation", "Domaine"], [("Le marquage CE", DOM[0]), ("Le DUERP", DOM[1]), ("L'éco-contribution", DOM[2]), ("Les avertissements en français", DOM[0]), ("Les lunettes et casques antibruit (EPI)", DOM[1]), ("Le numéro de lot", DOM[0]), ("Les fiches de données de sécurité des colles", DOM[1]), ("L'adhésion à l'éco-organisme", DOM[2])], DOM, A_DOM,
               ["Produit : ce qui rend le jouet sûr et identifiable.", "Salariés : ce qui protège les personnes à l'atelier.", "Environnement : ce qui finance le recyclage."], S_DOM, True),
         vf("Les pièges", [("Le marquage CE est donné par l'État.", 0), ("« Dès 3 ans » remplace l'avertissement obligatoire.", 0), ("Le fabricant appose le marquage CE sous sa responsabilité.", 1), ("Sans document, on ne peut pas prouver qu'on respecte la règle.", 1)], "Relis les pièges du cours : qui appose le CE ? À quoi sert « Dès 3 ans » ?",
            ["Le CE est apposé par le fabricant, qui engage sa responsabilité.", "« Dès 3 ans » est un simple conseil d'âge."], S_PIEGES)])


def ex2():
    pv = ["Rapport d'essais du laboratoire", "Registre des EPI", "Attestation d'adhésion à l'éco-organisme", "Classeur des FDS", "Modèle d'étiquette", "DUERP daté"]
    return EX(1, "À chaque obligation, sa preuve", J("Bois Malin"), "Un distributeur veut visiter l'atelier. Mme Arnaud te demande de préparer les preuves : une obligation respectée, c'est une obligation qu'on peut prouver.", [],
        [choix("Prouver une obligation", "Les preuves", "Quel document prouve que l'obligation est respectée ? Chaque document sert une fois.", ["Obligation", "Preuve"], [("Le jouet est testé selon les normes EN 71", pv[0]), ("Les salariés ont des masques et des casques", pv[1]), ("L'entreprise participe au recyclage des jouets", pv[2]), ("Les dangers des vernis sont expliqués", pv[3]), ("Les avertissements sont en français", pv[4]), ("Les risques de l'atelier sont évalués", pv[5])], pv,
               "Cherche le document qui contient l'information demandée.", ["Le DUERP évalue les risques ; le registre des EPI montre ce qui a été distribué.", "La FDS décrit un produit dangereux, comme un vernis."], S_DOM),
         choix("Normes EN 71", "Les trois essais", "Que vérifie chaque norme ?", ["Norme", "Ce qu'elle vérifie"], [("EN 71-1", "La résistance mécanique"), ("EN 71-2", "L'inflammabilité"), ("EN 71-3", "Les substances chimiques")], ["La résistance mécanique", "L'inflammabilité", "Les substances chimiques"], "71-1 : mécanique. 71-2 : inflammabilité. 71-3 : substances chimiques.", ["Un jouet ne doit ni casser dangereusement, ni s'enflammer, ni contenir de substances toxiques."], S_VOCA)])


def ex3():
    T = ["Marquage CE", "DUERP", "EPI", "FDS", "Traçabilité", "Filière REP", "Éco-contribution"]
    return EX(1, "Les mots de la réglementation", J("Cubes en Fête"), "Tu rejoins le service administratif. Mme Lefort te donne la liste des sigles utilisés chaque jour.", [],
        [choix("Vocabulaire", "Les définitions", "Choisis le terme qui correspond. Chaque terme sert une seule fois.", ["Définition", "Terme"], [("Le fabricant atteste que le jouet respecte les exigences de sécurité européennes", T[0]), ("Document qui évalue les risques professionnels", T[1]), ("Lunettes, casque antibruit, masque", T[2]), ("Fiche qui décrit un produit dangereux", T[3]), ("Retrouver d'où vient un produit et à qui il a été vendu", T[4]), ("Le fabricant finance le recyclage de ses produits", T[5]), ("Somme versée pour chaque produit mis sur le marché", T[6])], T,
               "REP : responsabilité élargie du producteur. FDS : fiche de données de sécurité. EPI : équipement de protection individuelle.", ["La filière REP est l'organisation ; l'éco-contribution est la somme payée."], S_VOCA),
         P("DUERP", "Les seuils", "Complète les deux règles du DUERP.", ["Règle", "Nombre de salariés"], [["Le DUERP est obligatoire à partir de… salarié(s)", N(1)], ["La mise à jour au moins annuelle commence à… salariés", N(11)]], A_DUERP, ["Dès le premier salarié, il faut un DUERP.", "À partir de 11 salariés, on le met à jour au moins une fois par an."], S_DOM)])


def ex4():
    E_ = ["Correct", "Incomplet", "Absent"]
    return EX(2, "Contrôler une étiquette", J("Petits Artisans du Jura"), "L'atelier propose l'étiquette du train à tirer TT-07. M. Girod veut ton avis avant l'impression de 2 000 étiquettes.",
        [lst("Le projet d'étiquette", "Train à tirer en bois TT-07", "Dès 3 ans", "Attention. Petits éléments.", "Petits Artisans du Jura SAS", "Fabriqué en France", "Lot L2704-TT07")],
        [choix("Étiquette du jouet", "Le contrôle", "Compare l'étiquette avec les obligations.", ["Élément obligatoire", "Sur le projet"], [("Marquage CE", E_[2]), ("Avertissement en français, avec le danger précis", E_[1]), ("Nom et adresse du fabricant", E_[1]), ("Numéro de lot", E_[0])], E_, A_ETIQ,
               ["Il n'y a pas « CE » sur le projet.", "L'avertissement ne parle ni des moins de 36 mois, ni du risque d'étouffement.", "Le nom est là, mais pas l'adresse."], S_ETIQ, True),
         P("Étiquette du jouet", "Les corrections", "Que faut-il écrire ?", ["Élément", "À écrire"], [["Marquage", C("CE, visible, lisible et indélébile", ["CE, visible, lisible et indélébile", "Garanti par l'État", "EN 71 accepté"])], ["Avertissement", C(AVERT, [AVERT, "Dès 3 ans. Attention aux petits éléments de ce jouet en bois.", "Warning. Not suitable for children under 36 months. Small parts."])], ["Fabricant", C("Petits Artisans du Jura SAS, 4 rue des Ateliers, 39100 Dole", ["Petits Artisans du Jura SAS, 4 rue des Ateliers, 39100 Dole", "Petits Artisans du Jura SAS, France", "Fabriqué avec soin dans le Jura"])]],
           A_ETIQ, ["L'avertissement est en français : une version anglaise seule ne suffit pas.", "L'adresse doit permettre d'écrire au fabricant."], S_ETIQ, True),
         P("Décider", "La décision", "Que réponds-tu à M. Girod ?", ["Question", "Réponse"], [["Peut-on imprimer les étiquettes ?", C("Non", OUI_NON, True)], ["État à écrire dans le tableau de suivi", C("À corriger", ["Fait", "À corriger", "Sans objet"], True)], ["La production peut-elle démarrer ?", C("Non", OUI_NON, True)]], "Il manque quelque chose : on ne valide pas et on prévient le responsable.", ["Tant que l'étiquette n'est pas conforme, la production ne démarre pas."], S_SUIVI)])


def ex5():
    v = [("Xylophone XY-08", 1200, .1), ("Boîte à musique BM-02", 800, .15), ("Petit tambour PT-05", 500, .08)]
    return EX(2, "Déclarer les jouets vendus", J("Ludo Nature"), "Chaque année, l'entreprise déclare à l'éco-organisme les jouets mis sur le marché et paie l'éco-contribution. M. Etcheverry te confie la déclaration.",
        [tab("Les jouets de l'année", ["Jouet", "Fabriqués", "Encore en stock", "Éco-contribution par jouet"], [[n, I(q + s), I(s), E(p)] for (n, q, p), s in zip(v, (300, 150, 100))]), txt("À savoir", "On déclare les jouets mis sur le marché, c'est-à-dire vendus. Les tarifs sont inventés pour l'exercice.")],
        [P("Filière REP", "Les quantités à déclarer", "Combien de jouets ont été vendus ?", ["Jouet", "Quantité à déclarer"], [[n, N(q, f"q{i}")] for i, (n, q, p) in enumerate(v)], "Vendus = fabriqués − encore en stock.", [f"{n} : {I(q+s)} − {s} = {I(q)}." for (n, q, p), s in zip(v, (300, 150, 100))], S_DOM),
         P("Éco-contribution", "Le montant à payer", "Calcule l'éco-contribution de chaque jouet, puis le total.", ["Jouet", "Montant (€)"], [[n, L(q * p, f"m{i}", **{f"q{i}": p})] for i, (n, q, p) in enumerate(v)] + [["Total", L(sum(q * p for _, q, p in v), m0=1, m1=1, m2=1)]], "Éco-contribution = quantité vendue × montant par jouet.",
           [f"{n} : {I(q)} × {M(p)} = {M(q*p)} €." for n, q, p in v] + [" + ".join(M(q * p) for _, q, p in v) + f" = {M(sum(q*p for _, q, p in v))} €."], S_VOCA),
         P("Suivi", "Le tableau de suivi", "Complète la ligne « Filière REP jouets ».", ["Rubrique", "Réponse"], [["Domaine", C(DOM[2], DOM, True)], ["Preuve à garder", C("Attestation d'adhésion et déclarations", ["Attestation d'adhésion et déclarations", "Rapport d'essais EN 71", "DUERP daté"])], ["L'éco-contribution finance…", C("Le recyclage des jouets", ["Le recyclage des jouets", "Les essais du laboratoire", "Les équipements des salariés"])]], A_DOM, ["Le fabricant garde l'attestation et les déclarations pour prouver qu'il respecte la règle."], S_DOM, True)])


def ex6():
    ET = ["Fait", "À faire", "À corriger"]
    return EX(2, "Tenir le tableau de suivi", J("Les Jouets de Margot"), "Mme Le Gall veut un tableau de suivi à jour avant de lancer la maison de poupée MP-15. L'entreprise a 17 salariés. Nous sommes le 3 mars 2027.",
        [lst("Ce que tu trouves dans les dossiers", "Rapport d'essais EN 71 du 12 février : conforme.", "Déclaration CE de conformité : prête, mais pas encore signée.", "Projet d'étiquette : il manque le numéro de lot.", "DUERP daté du 20 janvier 2027.", "Registre des EPI et classeur des FDS complets.", "Éco-organisme : attestation reçue, déclaration des quantités pas encore envoyée.")],
        [choix("Tableau de suivi", "L'état de chaque obligation", "Choisis l'état à écrire.", ["Obligation", "État"], [("Essais EN 71", ET[0]), ("Déclaration CE signée", ET[1]), ("Étiquette", ET[2]), ("Mise à jour du DUERP pour 2027", ET[0]), ("EPI et FDS", ET[0]), ("Déclaration des quantités (REP)", ET[1])], ET,
               "Fait : la preuve existe et elle est complète. À faire : l'action n'est pas encore faite. À corriger : le document existe, mais il a une erreur.", ["Une déclaration non signée ne prouve rien : elle reste à faire.", "L'étiquette existe, mais il manque le numéro de lot : à corriger."], S_SUIVI, True),
         P("Échéances", "Les échéances", "Complète.", ["Question", "Réponse"], [["Prochaine mise à jour du DUERP, au plus tard en janvier…", X("2028")], ["Pourquoi chaque année ?", C("L'entreprise a au moins 11 salariés", ["L'entreprise a au moins 11 salariés", "L'entreprise fabrique des jouets", "L'entreprise a moins de 50 salariés"])], ["Quand l'étiquette doit-elle être validée ?", C("Avant la production", ["Avant la production", "Après la première vente", "Une fois par an"])], ["Quand la déclaration CE doit-elle être signée ?", C("Avant la vente", ["Avant la vente", "Après la première vente", "Une fois par an"])]],
           A_DUERP, ["17 salariés : mise à jour au moins annuelle, donc avant fin janvier 2028."], S_SUIVI, True),
         P("Décider", "Le lancement", "Peut-on lancer la production aujourd'hui ?", ["Question", "Réponse"], [["Lancer la production ?", C("Non", OUI_NON, True)], ["Combien de lignes ne sont pas « Fait » ?", N(3)]], "La production ne démarre pas tant que l'étiquette n'est pas conforme.", ["Trois lignes : déclaration CE, étiquette, déclaration des quantités."], S_SUIVI)])


def ex7():
    e = [("Kaléidobois", 26, date(2027, 1, 18)), ("Atelier Sapin", 1, date(2026, 5, 4)), ("Rabot & Fils", 11, date(2026, 9, 14)), ("Tourneurs Réunis", 7, date(2026, 11, 23))]
    return EX(2, "Le DUERP de quatre ateliers", J("Kaléidobois"), "Kaléidobois travaille avec trois ateliers partenaires. Mme Bourgeois te demande de vérifier où chacun en est avec son DUERP. Aucun n'a changé ses conditions de travail.",
        [tab("Les ateliers", ["Atelier", "Salariés", "Dernier DUERP"], [[n, s, jj(d)] for n, s, d in e])],
        [P("DUERP", "Les obligations", "Complète pour chaque atelier.", ["Atelier", "DUERP obligatoire ?", "Mise à jour chaque année obligatoire ?"], [[n, C("Oui", OUI_NON, True), C("Oui" if s >= 11 else "Non", OUI_NON, True)] for n, s, d in e], A_DUERP,
           ["Tous ont au moins un salarié : le DUERP est obligatoire partout.", "26 et 11 salariés : mise à jour au moins annuelle. 11 compte déjà.", "Avec 1 ou 7 salariés, on le met à jour à chaque changement important."], S_DOM, True),
         P("DUERP", "La prochaine échéance", "Pour les ateliers à mise à jour annuelle, donne la date limite (jj/mm/aaaa).", ["Atelier", "Date limite"], [[n, DT(d.replace(year=d.year + 1))] for n, s, d in e if s >= 11], "Date du dernier DUERP + 1 an.", ["Kaléidobois : 18/01/2027 + 1 an = 18/01/2028.", "Rabot & Fils : 14/09/2026 + 1 an = 14/09/2027."], S_SUIVI),
         choix("EPI", "Le bon équipement", "Quel EPI pour chaque risque écrit dans le DUERP ?", ["Risque", "EPI"], [("La poussière de ponçage", "Un masque"), ("Le bruit de la scie", "Un casque antibruit"), ("Les projections de copeaux", "Des lunettes de protection")], ["Un masque", "Un casque antibruit", "Des lunettes de protection"], "Pense à la partie du corps à protéger.", ["L'employeur évalue les risques dans le DUERP, puis fournit les EPI."], S_PROF)])


def ex8():
    r = [("La Ronde des Jeux", "4 mars", "L2703-CB25", 40), ("Ludimarché", "9 mars", "L2704-CB25", 120), ("Au Petit Train", "11 mars", "L2703-CB25", 25), ("Jeux du Port", "16 mars", "L2705-CB25", 60), ("Ludimarché", "18 mars", "L2703-CB25", 75), ("Bille en Tête", "23 mars", "L2704-CB25", 30)]
    k = [x for x in r if "2703" in x[2]]
    tot, tous = sum(x[3] for x in k), sum(x[3] for x in r)
    return EX(3, "Rappeler un lot défectueux", J("Mille Billes"), "Une pièce du circuit à billes CB-25 se détache. L'atelier est formel : seul le lot L2703-CB25 est touché. M. Dumont te demande d'organiser le rappel.",
        [tab("Registre des lots vendus (mars 2027)", ["Client", "Date", "Numéro de lot", "Quantité"], r, True), chp("À l'entrepôt", ["Lot L2703-CB25 encore en stock", "60 circuits"])],
        [P("Traçabilité", "Les clients à prévenir", "Faut-il contacter ce client ? Si oui, combien de circuits doit-il renvoyer ? Sinon, écris 0.", ["Client", "À contacter ?", "Circuits à renvoyer"],
           [[c, C("Oui" if q else "Non", OUI_NON, True), N(q)] for c, q in (("La Ronde des Jeux", 40), ("Ludimarché", 75), ("Au Petit Train", 25), ("Jeux du Port", 0), ("Bille en Tête", 0))], "Cherche le numéro de lot L2703-CB25 dans le registre, ligne par ligne.",
           ["Ludimarché a reçu deux lots : seuls les 75 circuits du lot L2703 sont concernés, pas les 120 du lot L2704."], S_PROF, True),
         P("Traçabilité", "Le bilan du rappel", "Calcule.", ["Question", "Nombre"], [["Circuits à récupérer chez les clients", N(tot, "t")], ["Circuits à bloquer à l'entrepôt", N(60)], ["Total du lot défectueux", L(tot + 60, t=1, cste=60)], ["Circuits vendus qui restent en vente sans danger", N(tous - tot)]], "Additionne seulement les lignes du bon lot.",
           [f"40 + 25 + 75 = {tot} circuits chez les clients.", f"{tot} + 60 = {tot+60} circuits dans le lot.", f"120 + 60 + 30 = {tous-tot} circuits d'autres lots restent en vente."], S_PROF),
         P("Rappel ciblé", "Le courriel aux clients", "Complète le courriel.", ["Phrase", "À compléter"], [["Objet : rappel du lot…", X("L2703-CB25")], ["Une pièce peut se détacher : il y a un risque d'…", C("étouffement", ["étouffement", "inondation", "retard"])], ["Merci d'… la vente de ce lot dès aujourd'hui.", C("arrêter", ["arrêter", "accélérer", "annoncer"])], ["Les autres lots ne sont pas…", C("concernés", ["concernés", "vendus", "testés"])]], "Un rappel donne le lot, le danger et ce que le client doit faire.",
           ["Grâce au numéro de lot, on rappelle les jouets concernés sans tout retirer."], S_PROF, True)])


def ex9():
    pv = ["Déclaration CE de conformité du 02/02/2027", "Rapport d'essais LAB-27-044", "Modèle d'étiquette", "Registre des lots", "Attestation d'adhésion à l'éco-organisme", "DUERP du 25/01/2027"]
    q = [("Votre marionnette porte-t-elle le marquage CE ?", "Oui, nous l'avons apposé", pv[0]), ("L'avez-vous fait tester ?", "Oui, elle est conforme aux normes EN 71", pv[1]), ("Quels avertissements y a-t-il sur l'emballage ?", "Moins de 36 mois, petits éléments, étouffement", pv[2]),
         ("Si un lot est défectueux, comment le retrouvez-vous ?", "Chaque emballage a un numéro de lot", pv[3]), ("Participez-vous au recyclage ?", "Oui, par la filière REP jouets", pv[4]), ("Vos salariés travaillent-ils en sécurité ?", "Oui, risques évalués et EPI fournis", pv[5])]
    return EX(3, "Convaincre un distributeur", J("Atelier Pinocchia"), "Ludimarché veut vendre la marionnette MB-21, mais il exige des preuves. M. Rinaldi te confie la réponse aux six questions de l'acheteur.",
        [tab("Le dossier de conformité", ["Document", "Ce qu'il dit"], [[pv[0], "Signée par le gérant, M. Rinaldi"], [pv[1], "Conforme aux normes EN 71-1, 71-2 et 71-3"], [pv[2], "CE, avertissements en français, nom et adresse, numéro de lot"], [pv[3], "Clients et quantités de chaque lot"], [pv[4], "Adhésion à la filière REP jouets"], [pv[5], "22 salariés ; EPI fournis ; FDS à l'atelier"]], True)],
        [choix("Répondre à un client", "Les réponses", "Choisis la réponse, puis la preuve à citer.", ["Question de l'acheteur", "Ta réponse", "Ta preuve"], q, [[x[1] for x in q], pv], "Réponds en deux temps : la réponse, puis la preuve.", ["Chaque question correspond à un document du dossier.", "Une réponse sans preuve ne suffit pas : une obligation respectée est une obligation qu'on peut prouver."], S_JEU),
         choix("Marquage CE", "Les questions pièges", "L'acheteur insiste. Que réponds-tu ?", ["Remarque de l'acheteur", "Ta réponse"], [("« C'est bien l'État qui vous a donné le CE ? »", "Non, c'est le fabricant qui l'appose, sous sa responsabilité"), ("« Vous écrivez “Dès 3 ans”, cela suffit, non ? »", "Non, c'est un conseil d'âge : l'avertissement reste obligatoire"), ("« Le DUERP, vous le referez dans cinq ans ? »", "Non, au moins chaque année, car nous avons plus de 11 salariés")],
               ["Non, c'est le fabricant qui l'appose, sous sa responsabilité", "Non, c'est un conseil d'âge : l'avertissement reste obligatoire", "Non, au moins chaque année, car nous avons plus de 11 salariés"], "Relis les pièges du cours.", ["22 salariés : la mise à jour du DUERP est au moins annuelle."], S_PIEGES),
         choix("Pièces jointes", "Le courriel de suivi", "Quelles pièces joins-tu pour prouver la conformité du jouet lui-même ?", ["Pièce", "À joindre ?"], [("Déclaration CE de conformité", "Oui"), ("Rapport d'essais", "Oui"), ("Modèle d'étiquette", "Oui"), ("Liste des téléphones personnels des salariés", "Non"), ("Relevé de banque de l'entreprise", "Non")], OUI_NON, "Joins ce qui prouve, et rien d'autre.", ["Les téléphones des salariés sont des données personnelles, et le relevé de banque n'a aucun rapport."], S_JEU, True)])


def ex10():
    ok = "Conforme"
    O = [ok, "Marquage CE absent", "Avertissement incomplet", "Adresse absente", "Numéro de lot absent"]
    return EX(3, "Quatre étiquettes avant la production", J("Joujoux du Vercors"), "Quatre jouets partent en production lundi. M. Charvet te demande de valider ou de bloquer chaque étiquette. Une seule est conforme.",
        [lst("Étiquette 1 · boulier BO-10", "CE", AVERT, "Joujoux du Vercors SAS, 4 rue des Ateliers, 26100 Romans-sur-Isère", "Dès 3 ans"), lst("Étiquette 2 · quilles QU-02", "CE", AVERT, "Joujoux du Vercors SAS, 4 rue des Ateliers, 26100 Romans-sur-Isère", "Lot L2711-QU02"),
         lst("Étiquette 3 · camion CA-14", "CE", "Dès 3 ans. Attention.", "Joujoux du Vercors SAS, 4 rue des Ateliers, 26100 Romans-sur-Isère", "Lot L2711-CA14"), lst("Étiquette 4 · dominos DO-06", AVERT, "Joujoux du Vercors SAS, 4 rue des Ateliers, 26100 Romans-sur-Isère", "Lot L2711-DO06")],
        [P("Étiquette du jouet", "Le verdict", "Trouve le problème de chaque étiquette, puis décide.", ["Étiquette", "Résultat du contrôle", "Décision"], [[t, C(r, O, True), C("Valider" if r == ok else "Bloquer", ["Valider", "Bloquer"], True)] for t, r in (("1 · boulier", O[4]), ("2 · quilles", ok), ("3 · camion", O[2]), ("4 · dominos", O[1]))], A_ETIQ,
           ["Boulier : pas de numéro de lot, donc pas de traçabilité.", "Camion : le danger précis et les moins de 36 mois manquent.", "Dominos : pas de marquage CE."], S_ETIQ, True),
         P("Numéro de lot", "Le lot du boulier", "Écris le numéro de lot du boulier BO-10, sur le modèle des autres étiquettes.", ["Question", "Réponse"], [["Numéro de lot", X("L2711-BO10")], ["À quoi sert-il ?", C("À retrouver les jouets et les clients d'un lot", ["À retrouver les jouets et les clients d'un lot", "À fixer le prix de vente", "À prouver les essais EN 71"])]], "Modèle : L2711, un tiret, puis la référence du jouet sans tiret.", ["QU-02 donne L2711-QU02 ; BO-10 donne L2711-BO10."], S_ETIQ, True),
         P("Avertissement", "L'avertissement du camion", "Complète l'avertissement obligatoire.", ["Phrase", "Mot manquant"], [["Attention. Ne convient pas aux enfants de moins de … mois.", N(36)], ["Petits…", C("éléments", ["éléments", "jouets", "prix"])], ["Risque d'…", C("étouffement", ["étouffement", "allergie", "erreur"])]], "Reprends l'avertissement des autres étiquettes.", [AVERT], S_ETIQ),
         P("Rendre compte", "Le message à M. Charvet", "Complète le bilan.", ["Question", "Réponse"], [["Étiquettes validées", N(1)], ["Étiquettes bloquées", N(3)], ["Production des jouets bloqués", C("Elle attend l'étiquette corrigée", ["Elle attend l'étiquette corrigée", "Elle démarre, on corrigera plus tard", "Elle est annulée définitivement"])]], "Il manque quelque chose : on ne valide pas et on prévient le responsable.", ["La production ne démarre pas avec une étiquette non conforme."], S_SUIVI, True)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
