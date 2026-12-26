"""Dossier 3 · Suivre les enregistrements des factures d'achat : 10 exercices à compléter.
Méthodes et comptes : cours D3. Forme inspirée des ateliers de contrôle du CERPEG. Entreprises et chiffres inventés."""
from commun import *

COMPETENCE = "2.1.2"
S_CALC = "D3 · Fiche élève, partie 3 « Les calculs et l'enregistrement »"
S_METH = "D3 · Fiche élève, partie 4 « Contrôler avant d'enregistrer »"
S_PIEGES = "D3 · Fiche élève, partie 5 « Les pièges à éviter »"
S_VOCA = "D3 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_AVOIR = "D3 · Fiche professeur, corrigé des questions 4 à 6 et du jeu oral"
A_CALC = "Brut = quantité × prix unitaire. Brut − remise = net commercial. Net commercial + port = total HT. Total HT + TVA 20 % = net à payer TTC."
A_ECR = "Facture d'achat : 607, 6241 et 44566 au débit ; 401 au crédit (on doit de l'argent au fournisseur). Total des débits = total des crédits."
A_AVOIR = "Un avoir s'enregistre à l'envers d'une facture : le fournisseur 401 passe au débit."
A_CTRL = "La quantité se vérifie sur le bon de réception (quantité acceptée). Le prix, la remise et le port se vérifient sur le bon de commande."
C607, C609, C6241, C44566, C401 = ["607 Achats de marchandises", "609 Rabais, remises et ristournes obtenus", "6241 Transports sur achats", "44566 TVA déductible sur ABS", "401 Fournisseurs"]
CPT = [C401, C44566, C607, C6241]
CPT5 = [C401, C44566, C607, C609, C6241]
CONF = ["Conforme", "Pas conforme"]


def F(q, pu, rem, port):
    b = q * pu
    r = b * rem / 100
    nc = b - r
    ht = nc + port
    f = dict(q=q, pu=pu, rem=rem, port=port, b=b, r=r, nc=nc, ht=ht, tva=ht * .2, ttc=ht * 1.2)
    for k, v in f.items():
        assert abs(v - round(v, 2)) < 1e-9, (k, v)
    return f


def calc(f, p):
    return [["Montant brut", L(f["b"], p + "b")], [f"Remise {I(f['rem'])} %", L(f["r"], p + "r", **{p + "b": f["rem"] / 100})], ["Net commercial", L(f["nc"], p + "n", **{p + "b": 1, p + "r": -1})], ["Frais de port", M(f["port"])],
            ["Total HT", L(f["ht"], p + "h", cste=f["port"], **{p + "n": 1})], ["TVA 20 %", L(f["tva"], p + "t", **{p + "h": .2})], ["Net à payer TTC", L(f["ttc"], p + "c", **{p + "h": 1, p + "t": 1})]]


def expl(f, nom=""):
    a = nom + " : " if nom else ""
    return [f"{a}brut = {I(f['q'])} × {M(f['pu'])} = {M(f['b'])} ; remise = {M(f['b'])} × {I(f['rem'])} ÷ 100 = {M(f['r'])} ; net commercial = {M(f['b'])} − {M(f['r'])} = {M(f['nc'])}.".replace("brut", "Brut", 0 if nom else 1),
            f"{a}total HT = {M(f['nc'])} + {M(f['port'])} = {M(f['ht'])} ; TVA = {M(f['ht'])} × 0,20 = {M(f['tva'])} ; net à payer = {M(f['ht'])} + {M(f['tva'])} = {M(f['ttc'])} €.".replace("total", "Total", 0 if nom else 1)]


def doc_fact(titre, f, art):
    return tab(titre, ["Ligne", "Montant"], [[f"{I(f['q'])} {art} à {E(f['pu'])}", M(f["b"])], [f"Remise {I(f['rem'])} %", "− " + M(f["r"])], ["Net commercial", M(f["nc"])], ["Frais de port", M(f["port"])], ["Total HT", M(f["ht"])], ["TVA 20 %", M(f["tva"])], ["Net à payer TTC", M(f["ttc"])]])


def ecr_fact(f, p, titre="L'enregistrement", consigne="Choisis le compte de chaque montant, puis place-le au débit ou au crédit. Laisse vide l'autre colonne."):
    return ECR("Enregistrer une facture d'achat", titre, consigne, [("Net commercial", C607, f["nc"], None), ("Frais de port", C6241, f["port"], None), ("TVA", C44566, f["tva"], None), ("Net à payer TTC", C401, None, f["ttc"])], CPT, A_ECR,
               [f"Débits : {M(f['nc'])} + {M(f['port'])} + {M(f['tva'])} = {M(f['ttc'])} €. C'est bien le montant au crédit.", "Le fournisseur est au crédit : l'entreprise lui doit de l'argent."], S_CALC)


def bon(f, art, titre="Bon de commande"):
    return chp(titre, ["Articles", f"{I(f['q'])} {art} à {E(f['pu'])} HT"], ["Remise", f"{I(f['rem'])} %"], ["Frais de port", E(f["port"]) + " HT"])


def ex1():
    a, b = F(200, 3.5, 5, 25), F(80, 12, 10, 36)
    return EX(1, "Calculer une facture d'achat", "lumen", "Deux factures sont arrivées, mais les montants sont effacés sur les photocopies. Tu les recalcules.",
        [bon(a, "agendas", "Facture 1 · Papiers du Nord"), bon(b, "sacs à dos", "Facture 2 · Sacs & Co")],
        [P("Calculer une facture", "Facture 1 : 200 agendas", "Calcule chaque ligne, en euros.", ["Ligne", "Montant"], calc(a, "a"), A_CALC, expl(a), S_CALC),
         P("Calculer une facture", "Facture 2 : 80 sacs à dos", "Calcule chaque ligne, en euros.", ["Ligne", "Montant"], calc(b, "b"), A_CALC, expl(b) + ["La TVA se calcule sur le total HT, port compris."], S_CALC)])


def ex2():
    n = [str(i) for i in range(1, 7)]
    B, R = "Bon de commande", "Bon de réception"
    return EX(1, "Les documents de l'achat", "barnier", "On te confie le classeur des achats. Les documents sont mélangés : tu commences par retrouver leur ordre et leur rôle.", [],
        [choix("Chaîne des documents", "L'ordre des documents", "Numérote les documents, du premier (1) au dernier (6).", ["Document", "Ordre"], [("Facture", "5"), ("Bon de commande", "2"), ("Règlement", "6"), ("Demande d'achat", "1"), ("Bon de réception", "4"), ("Bon de livraison", "3")], n,
               "On demande, on commande, on est livré, on contrôle, on reçoit la facture, on paie.", ["Demande d'achat, bon de commande, bon de livraison, bon de réception, facture, règlement."], S_AVOIR, True),
         choix("Rapprochement", "Où vérifier ?", "Avec quel document vérifies-tu chaque élément de la facture ?", ["Élément de la facture", "Document"], [("La quantité", R), ("Le prix unitaire", B), ("La remise", B), ("Les frais de port", B)], [B, R, "Bon de livraison"], A_CTRL,
               ["Le bon de livraison ne suffit pas : les articles refusés n'y apparaissent pas."], S_METH),
         choix("Vocabulaire", "Le vocabulaire", "Choisis le bon terme.", ["Définition", "Terme"], [("Document du fournisseur qui annule tout ou partie d'une facture", "Avoir"), ("Montant brut moins la remise", "Net commercial"), ("TVA payée au fournisseur, que l'entreprise récupère", "TVA déductible"), ("Comparer la facture avec les autres documents, ligne par ligne", "Rapprochement"), ("Compte qui montre ce que l'entreprise doit", "Compte 401")],
               ["Avoir", "Net commercial", "TVA déductible", "Rapprochement", "Compte 401"], "Chaque terme sert une seule fois.", ["Un avoir diminue ce que l'on doit au fournisseur.", "Le compte 401 Fournisseurs enregistre la dette."], S_VOCA)])


def ex3():
    f = F(120, 15, 5, 40)
    return EX(1, "Enregistrer une facture", "sport", "La facture de Gourdes Alpines est conforme : tu peux l'enregistrer dans le PGI.", [doc_fact("Facture GA-214 de Gourdes Alpines", f, "gourdes")],
        [ecr_fact(f, "e"),
         P("Contrôler une écriture", "Le contrôle", "Vérifie que l'écriture est équilibrée.", ["Contrôle", "Montant"], [["Total des débits", L(f["ttc"])], ["Total des crédits", L(f["ttc"])]], "Additionne la colonne Débit, puis la colonne Crédit.", ["Total des débits = total des crédits. Sinon, il y a une erreur."], S_CALC),
         vf("Débit et crédit", [("Pour une facture d'achat, le fournisseur est au crédit.", 1), ("La TVA d'un achat est au crédit.", 0), ("Le transport s'enregistre au compte 6241.", 1), ("On enregistre une facture avant de la contrôler.", 0)], A_ECR,
            ["La TVA déductible est au débit : l'entreprise la récupère.", "On contrôle d'abord, on enregistre ensuite."], S_PIEGES)])


def rapproche(cde, rec, fac, faux):
    return P("Rapprocher une facture", "Le rapprochement", "Compare la facture avec les deux autres documents.", ["Élément", "Facture", "Ton contrôle"],
             [["Quantité", I(fac["q"]), C(CONF[faux == "q"], CONF, True)], ["Prix unitaire", E(fac["pu"]), C(CONF[faux == "pu"], CONF, True)], ["Remise", f"{I(fac['rem'])} %", C(CONF[faux == "rem"], CONF, True)], ["Frais de port", E(fac["port"]), C(CONF[faux == "port"], CONF, True)]],
             A_CTRL, [{"q": f"Quantité : {I(fac['q'])} facturés, mais {I(rec)} acceptés au bon de réception.", "rem": f"Remise : {I(fac['rem'])} % facturés, mais {I(cde['rem'])} % sur le bon de commande.",
                       "port": f"Port : {M(fac['port'])} € facturés, mais {M(cde['port'])} € sur le bon de commande.", "pu": f"Prix : {M(fac['pu'])} € facturés, mais {M(cde['pu'])} € sur le bon de commande."}[faux], "Les autres éléments sont identiques."], S_METH)


def avoir(ok, ko, p, compte, motif):
    dh, dt = ko["ht"] - ok["ht"], ko["tva"] - ok["tva"]
    a = P("Avoir", "L'avoir à demander", "Calcule l'avoir : facture reçue − facture correcte.", ["Montant", "Calcul", "Avoir"], [["HT", f"{M(ko['ht'])} − ton total HT", L(dh, p + "ah", cste=ko["ht"], **{p + "h": -1})], ["TVA 20 %", "20 % du HT de l'avoir", L(dt, p + "at", **{p + "ah": .2})], ["TTC", "HT + TVA", L(dh + dt, p + "ac", **{p + "ah": 1, p + "at": 1})]],
          "Avoir TTC = facture reçue − facture correcte. Même calcul pour le HT et la TVA.", [f"HT : {M(ko['ht'])} − {M(ok['ht'])} = {M(dh)} €.", f"TVA : {M(ko['tva'])} − {M(ok['tva'])} = {M(dt)} €.", f"TTC : {M(ko['ttc'])} − {M(ok['ttc'])} = {M(dh+dt)} €."], S_AVOIR)
    b = ECR("Enregistrer un avoir", "L'enregistrement de l'avoir", "Le fournisseur a envoyé son avoir. Enregistre-le.", [("Avoir TTC", C401, L(dh + dt, **{p + "ac": 1}), None), (motif, compte, None, L(dh, **{p + "ah": 1})), ("TVA", C44566, None, L(dt, **{p + "at": 1}))], CPT5, A_AVOIR,
            [f"401 au débit : {M(dh+dt)} €, la dette diminue.", f"Au crédit : {M(dh)} + {M(dt)} = {M(dh+dt)} €."], S_AVOIR)
    return a, b


def ex4():
    ok, ko = F(144, 25, 5, 60), F(150, 25, 5, 60)
    a, b = avoir(ok, ko, "e", C607, "Articles refusés (HT)")
    return EX(2, "Une facture trop élevée", "montel", "Pneus Express demande le règlement de sa facture. Avant de payer, tu la rapproches du bon de commande et du bon de réception.",
        [bon(ko, "balais d'essuie-glace", "Bon de commande n° 48"), chp("Bon de réception", ["Livrés", "150"], ["Refusés", "6 (cassés)"], ["Acceptés", "144"]), doc_fact("Facture PE-1190 de Pneus Express", ko, "balais d'essuie-glace")],
        [rapproche(ko, 144, ko, "q"), P("Calculer une facture", "La facture correcte", "Recalcule la facture avec les bons éléments.", ["Ligne", "Montant"], calc(ok, "e"), A_CALC, expl(ok), S_CALC), a])


def ex5():
    f = F(60, 20, 0, 0)
    h = 5 * 20
    return EX(2, "Enregistrer un avoir", "opale", "Cinq lampes de jardin étaient cassées à la livraison. Le fournisseur Lumi Jardin a envoyé un avoir. Tu mets les comptes à jour.",
        [chp("Facture LJ-77, déjà enregistrée", ["60 lampes à 20,00 €", "1\u202f200,00 € HT"], ["TVA 20 %", E(240)], ["Net à payer", E(1440)]), chp("Avoir AV-12", ["Motif", "5 lampes cassées, retournées"], ["Prix unitaire", "20,00 € HT"], ["TVA", "20 %"])],
        [P("Avoir", "Le montant de l'avoir", "Calcule l'avoir.", ["Ligne", "Montant"], [["Montant HT", L(h, "h")], ["TVA 20 %", L(20, "t", h=.2)], ["Avoir TTC", L(120, "c", h=1, t=1)]], "Quantité retournée × prix unitaire, puis TVA et TTC.", ["5 × 20,00 = 100,00 € HT.", "TVA : 100,00 × 0,20 = 20,00 €.", "TTC : 100,00 + 20,00 = 120,00 €."], S_AVOIR),
         ECR("Enregistrer un avoir", "L'écriture de l'avoir", "Choisis les comptes et place les montants.", [("Avoir TTC", C401, L(120, c=1), None), ("Lampes retournées (HT)", C607, None, L(100, h=1)), ("TVA", C44566, None, L(20, t=1))], CPT, A_AVOIR, ["401 au débit : la dette diminue de 120,00 €.", "607 et 44566 au crédit : 100,00 + 20,00 = 120,00 €."], S_AVOIR),
         P("Avoir", "Ce que l'entreprise doit vraiment", "Combien Jardins d'Opale doit-elle encore à Lumi Jardin ?", ["Question", "Réponse"], [["Reste à payer (€)", L(1320, cste=1440, c=-1)], ["Que fait-on en cas d'erreur sur une facture ?", C("On ne paie pas, on demande un avoir", ["On ne paie pas, on demande un avoir", "On paie, puis on réclame plus tard", "On corrige la facture au stylo"])]],
           "Reste à payer = facture − avoir.", ["1 440,00 − 120,00 = 1 320,00 €.", "Payer une facture fausse en se disant qu'on réclamera plus tard est un piège du cours."], S_PIEGES, True)])


def ex6():
    ok, ko = F(100, 18, 5, 45), F(100, 18, 2, 45)
    a, b = avoir(ok, ko, "e", C609, "Remise oubliée (HT)")
    return EX(2, "La remise oubliée", "azur", "La boutique revend des porte-savons en bois. La facture vient d'arriver, et le montant te semble élevé.",
        [bon(ok, "porte-savons", "Bon de commande n° 112"), chp("Bon de réception", ["Livrés", "100"], ["Refusés", "0"], ["Acceptés", "100"]), doc_fact("Facture BO-305 de Bois Ouvré", ko, "porte-savons")],
        [rapproche(ok, 100, ko, "rem"), P("Calculer une facture", "La facture correcte", "Recalcule la facture avec la bonne remise.", ["Ligne", "Montant"], calc(ok, "e"), A_CALC, expl(ok), S_CALC), a, b])


def ex7():
    f = F(300, 4, 10, 60)
    nt = f["nc"] * .2
    nc = f["nc"] + 60 + nt
    return EX(2, "Une erreur de calcul", "maelle", "La boutique revend des boîtes de thé. Les quantités, le prix, la remise et le port sont conformes. Il reste à refaire les calculs de la facture.",
        [tab("Facture TH-88 de Thés du Monde", ["Ligne", "Montant"], [["300 boîtes à 4,00 €", M(1200)], ["Remise 10 %", "− 120,00"], ["Net commercial", M(1080)], ["Frais de port", M(60)], ["Total HT", M(1140)], ["TVA 20 %", M(nt)], ["Net à payer TTC", M(nc)]])],
        [P("Calculer une facture", "Refaire les calculs", "Recalcule chaque ligne.", ["Ligne", "Montant"], calc(f, "e"), A_CALC, expl(f), S_CALC),
         P("Contrôler une facture", "Trouver l'erreur", "Quelle ligne est fausse, et pourquoi ?", ["Question", "Réponse"], [["Première ligne fausse", C("TVA 20 %", ["Remise 10 %", "Net commercial", "Total HT", "TVA 20 %"], True)], ["Cause de l'erreur", C("La TVA oublie les frais de port", ["La TVA oublie les frais de port", "La remise est calculée deux fois", "Le port est compté deux fois"])],
                                                                                                       ["Montant oublié sur la TVA (€)", L(12, cste=-nt, et=1)]], "Compare tes montants avec ceux de la facture, ligne par ligne.", [f"Le fournisseur a calculé {M(1080)} × 0,20 = {M(nt)} €, sur le net commercial.", f"Il fallait {M(1140)} × 0,20 = {M(228)} €, sur le total HT. Écart : {M(228)} − {M(nt)} = {M(12)} €."], S_PIEGES, True),
         ecr_fact(f, "e", "L'enregistrement de la facture correcte", "Le fournisseur a renvoyé une facture juste. Enregistre-la.")])


def ex8():
    ok, ko = F(250, 8, 4, 50), F(250, 8, 4, 95)
    a, b = avoir(ok, ko, "e", C6241, "Port en trop (HT)")
    return EX(3, "De la livraison à l'avoir", "arlequin", "La boutique de l'atelier revend des foulards. Tu suis la facture jusqu'au bout : contrôle, enregistrement tel que reçu, avoir, reste à payer.",
        [bon(ok, "foulards", "Bon de commande n° 2027-31"), chp("Bon de réception", ["Livrés", "250"], ["Refusés", "0"], ["Acceptés", "250"]), doc_fact("Facture SL-640 de Soieries Lyonnaises", ko, "foulards")],
        [rapproche(ok, 250, ko, "port"), ecr_fact(ko, "x", "La facture telle qu'elle a été reçue", "Le service comptable enregistre d'abord la facture reçue. Passe l'écriture."),
         P("Calculer une facture", "La facture correcte", "Recalcule avec le port du bon de commande.", ["Ligne", "Montant"], calc(ok, "e"), A_CALC, expl(ok), S_CALC), a, b,
         P("Avoir", "Le reste à payer", "Contrôle ce que l'atelier doit après l'avoir.", ["Contrôle", "Montant"], [["Facture reçue − avoir", L(ok["ttc"], cste=ko["ttc"], eac=-1)]], "Le résultat doit être égal à la facture correcte.", [f"{M(ko['ttc'])} − {M(ko['ttc']-ok['ttc'])} = {M(ok['ttc'])} €, le montant de la facture correcte."], S_AVOIR)])


def ex9():
    c1, c2, c3 = F(40, 30, 5, 20), F(200, 6, 0, 30), F(90, 14, 10, 36)
    k2 = F(200, 6.5, 0, 30)
    D = ["Enregistrer la facture", "Demander un avoir"]
    d2 = k2["ttc"] - c2["ttc"]
    k3, o3 = c3, F(80, 14, 10, 36)
    d3 = k3["ttc"] - o3["ttc"]
    return EX(3, "Trois factures, trois décisions", "graphea", "Fin de mois : trois factures de marchandises pour la boutique attendent sur ton bureau. Pour chacune, tu contrôles, tu décides et tu chiffres.",
        [tab("Bons de commande", ["Facture", "Quantité", "Prix HT", "Remise", "Port HT"], [["A · carnets", 40, E(30), "5 %", E(20)], ["B · stylos gravés", 200, E(6), "0 %", E(30)], ["C · agendas", 90, E(14), "10 %", E(36)]]),
         tab("Bons de réception", ["Facture", "Livrés", "Refusés"], [["A", 40, 0], ["B", 200, 0], ["C", 90, 10]]),
         tab("Factures reçues", ["Facture", "Quantité", "Prix HT", "Remise", "Port HT", "Net à payer TTC"], [["A", 40, E(30), "5 %", E(20), E(c1["ttc"])], ["B", 200, E(6.5), "0 %", E(30), E(k2["ttc"])], ["C", 90, E(14), "10 %", E(36), E(k3["ttc"])]], True)],
        [P("Contrôler une facture", "Contrôle et décision", "Repère l'erreur éventuelle, puis décide.", ["Facture", "Erreur", "Décision"],
           [["A", C("Aucune erreur", ["Aucune erreur", "Quantité", "Prix", "Remise", "Port"], True), C(D[0], D, True)], ["B", C("Prix", ["Aucune erreur", "Quantité", "Prix", "Remise", "Port"], True), C(D[1], D, True)], ["C", C("Quantité", ["Aucune erreur", "Quantité", "Prix", "Remise", "Port"], True), C(D[1], D, True)]],
           A_CTRL, ["B : 6,50 € facturés au lieu de 6,00 €.", "C : 90 agendas facturés, mais 90 − 10 = 80 acceptés."], S_METH, True),
         P("Calculer une facture", "Les montants justes", "Calcule le net à payer correct de chaque facture.", ["Facture", "Total HT", "TVA", "Net à payer TTC"], [[n, L(f["ht"], n + "h"), L(f["tva"], n + "t", **{n + "h": .2}), L(f["ttc"], n + "c", **{n + "h": 1, n + "t": 1})] for n, f in (("A", c1), ("B", c2), ("C", o3))],
           A_CALC, [e for n, f in (("A", c1), ("B", c2), ("C", o3)) for e in expl(f, n)], S_CALC, True),
         P("Avoir", "Les avoirs", "Calcule l'avoir TTC à demander.", ["Facture", "Avoir TTC"], [["B", L(d2, cste=k2["ttc"], Bc=-1)], ["C", L(d3, cste=k3["ttc"], Cc=-1)]], "Avoir TTC = facture reçue − facture correcte.",
           [f"B : {M(k2['ttc'])} − {M(c2['ttc'])} = {M(d2)} €.", f"C : {M(k3['ttc'])} − {M(o3['ttc'])} = {M(d3)} €."], S_AVOIR)])


def ex10():
    f = F(150, 10, 4, 60)
    J = ["Juste", "Faux"]
    return EX(3, "Corriger les écritures d'un collègue", "morvan", "La boutique revend des lampes à poser. Hugo, stagiaire, a enregistré la facture et l'avoir. Le PGI refuse de valider : tu corriges.",
        [doc_fact("Facture LU-51 de Luminaires Unis", f, "lampes"), chp("Avoir AV-LU-09", ["10 lampes cassées, retournées", "96,00 € HT"], ["TVA 20 %", E(19.2)], ["Avoir TTC", E(115.2)]),
         tab("Les écritures d'Hugo", ["Compte", "Débit", "Crédit"], [["Facture : 607", M(f["nc"]), ""], ["Facture : 6241", M(60), ""], ["Facture : 44566", "", M(f["tva"])], ["Facture : 401", "", M(f["ttc"])], ["Avoir : 401", "", M(115.2)], ["Avoir : 607", "", M(96)], ["Avoir : 44566", "", M(19.2)]])],
        [choix("Contrôler une écriture", "Juste ou faux ?", "Contrôle chaque ligne d'Hugo.", ["Ligne", "Ton avis"], [("Facture : 607 au débit", "Juste"), ("Facture : 6241 au débit", "Juste"), ("Facture : 44566 au crédit", "Faux"), ("Facture : 401 au crédit", "Juste"), ("Avoir : 401 au crédit", "Faux"), ("Avoir : 607 au crédit", "Juste"), ("Avoir : 44566 au crédit", "Juste")], J,
               A_ECR + " " + A_AVOIR, ["Facture : la TVA déductible va au débit.", "Avoir : le fournisseur va au débit, car la dette diminue."], S_CALC, True),
         ecr_fact(f, "x", "La facture corrigée", "Passe l'écriture juste."),
         ECR("Enregistrer un avoir", "L'avoir corrigé", "Passe l'écriture juste.", [("Avoir TTC", C401, 115.2, None), ("Lampes retournées (HT)", C607, None, 96), ("TVA", C44566, None, 19.2)], CPT, A_AVOIR, ["96,00 + 19,20 = 115,20 €."], S_AVOIR),
         P("Compte fournisseur", "Le compte 401 après correction", "Que doit encore l'ébénisterie à Luminaires Unis ?", ["Calcul", "Montant"], [["Facture − avoir", L(f["ttc"] - 115.2)]], "Au crédit : la facture. Au débit : l'avoir.", [f"{M(f['ttc'])} − 115,20 = {M(f['ttc']-115.2)} €."], S_AVOIR)])


def exercices():
    return [f() for f in (ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9, ex10)]
