"""Thème 2.1.1 · Appliquer les procédures internes de gestion des approvisionnements et des stocks (D1)."""
from commun import Q, distincts, choisir_extras, nombre

COMPETENCE = "2.1.1"

S_CALC = "D1 · Fiche élève, partie 3 « Les calculs à savoir faire »"
S_FICHE = "D1 · Fiche élève, partie 4 « Tenir une fiche de stock » · Fiche professeur, corrigé des cartes"
S_VOCA = "D1 · Fiche élève, partie 2 « Le vocabulaire à connaître »"
S_PIEGES = "D1 · Fiche élève, partie 5 « Les pièges à éviter »"
S_IMPREVU = "D1 · Dossier élève, cartes imprévu · Fiche professeur, phase 6 (réponses attendues)"
S_COURRIEL = "D1 · Dossier élève, partie 2 (courriel de commande) · Fiche professeur, exemple de courriel"
S_APPEL = "D1 · Dossier élève, partie 3 « Le déroulé de l'appel »"

# entreprise, secteur, ville, article (réf., désignation, pluriel), fournisseur, responsable,
# conso/jour, délai, sécurité, maximum, stock jour 1, sorties jours 2 à 5,
# retard (jours), hausse (%), fiche/compté à l'inventaire
ENTREPRISES = [
    ("Vélos Rivière", "fabricant de vélos", "SE-40", "selle confort", "selles confort", "Cyclopièces SARL", "Mme Garnier",
     20, 5, 40, 500, 260, [50, 45, 25, 20], 2, 4, (412, 405)),
    ("Papeterie Lumen", "magasin de fournitures scolaires", "CA-96", "cahier 96 pages", "cahiers 96 pages", "Papiers du Centre", "M. Benali",
     35, 4, 70, 600, 380, [80, 95, 30, 35], 3, 5, (318, 310)),
    ("Jardins d'Opale", "jardinerie", "TR-40", "sac de terreau 40 L", "sacs de terreau", "Substrats de l'Ouest", "Mme Lefèvre",
     12, 8, 24, 400, 200, [30, 50, 12, 15], 1, 3, (264, 258)),
    ("Fournil d'Arsène", "boulangerie artisanale", "FA-25", "sac de farine 25 kg", "sacs de farine", "Moulin de la Sèvre", "M. Diallo",
     50, 3, 100, 800, 420, [120, 60, 40, 55], 2, 6, (530, 522)),
    ("Imprimerie Graphéa", "imprimerie", "RA-80", "ramette de papier A4", "ramettes", "Papeteries Delval", "Mme Nguyen",
     18, 6, 36, 450, 230, [70, 20, 15, 10], 3, 4, (377, 370)),
    ("Bel'Herbe Cosmétiques", "fabricant de cosmétiques", "FL-50", "flacon en verre 50 ml", "flacons", "Verrerie Astier", "M. Rossi",
     45, 5, 90, 1000, 560, [100, 145, 40, 50], 2, 5, (742, 730)),
    ("Électro Dumas", "magasin d'électroménager", "BK-17", "bouilloire", "bouilloires", "Électrodis", "Mme Petit",
     16, 7, 32, 380, 210, [66, 10, 20, 15], 2, 3, (291, 288)),
    ("Sport Altitude", "magasin de sport", "GO-75", "gourde inox", "gourdes inox", "Inoxia", "M. Moreau",
     25, 6, 60, 700, 400, [60, 70, 75, 30], 3, 4, (466, 459)),
    ("Chocolaterie Maëlle", "chocolaterie", "BC-24", "boîte cadeau", "boîtes cadeaux", "Cartonnages Rémy", "Mme Haddad",
     30, 4, 45, 500, 300, [90, 50, 30, 20], 1, 5, (355, 349)),
    ("Bricol'Ouest", "magasin de bricolage", "VI-60", "boîte de vis", "boîtes de vis", "Fixations Martel", "M. Fontaine",
     14, 9, 28, 420, 240, [30, 56, 15, 20], 2, 6, (301, 296)),
]

ELEMENTS_COURRIEL = ["un objet clair", "la référence et la désignation de l'article", "la quantité commandée",
                     "la date de livraison souhaitée", "une formule de politesse et une signature"]


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        (nom, secteur, ref, art, arts, fournisseur, resp, c, d, s, M, s1, sorties,
         retard, hausse, (fiche, compte)) = e
        mini = c * d
        alerte = mini + s
        stocks = [s1]
        for x in sorties:
            stocks.append(stocks[-1] - x)
        jour_cde = next(j + 1 for j, st in enumerate(stocks) if st <= alerte)
        st_cde = stocks[jour_cde - 1]
        assert jour_cde >= 2 and min(stocks) > s, nom
        qte = M - st_cde
        livraison = jour_cde + d
        mvts = f"Jour 1 : stock {s1} ; " + " ; ".join(f"Jour {j + 2} : sortie {x}" for j, x in enumerate(sorties))
        donnees = [
            ["Article", f"{ref} « {art} »"],
            ["Fournisseur", fournisseur],
            ["Consommation moyenne", f"{c} par jour"],
            ["Délai de livraison", f"{d} jours"],
            ["Stock de sécurité", f"{s}"],
            ["Stock maximum", f"{M}"],
            ["Mouvements", mvts],
        ]
        contexte = (f"Tu es assistant(e) au service approvisionnement de {nom}, {secteur}. "
                    f"{resp}, responsable logistique, te demande de suivre le stock de l'article {ref} et de dire quand et combien commander.")

        # ---------- questions de base (calculs) ----------
        q_min = Q("Stock minimum",
                  f"Quel est le stock minimum de l'article {ref} ?",
                  f"{mini} {arts}",
                  [f"{x} {arts}" for x in distincts(mini, [c + d, alerte, s * d, c * (d + 1)])],
                  f"Stock minimum = consommation × délai = {c} × {d} = {mini} : c'est ce qu'on consomme pendant le délai de livraison.",
                  S_CALC)
        q_alerte = Q("Stock d'alerte",
                     f"Quel est le stock d'alerte de l'article {ref} ?",
                     f"{alerte} {arts}",
                     [f"{x} {arts}" for x in distincts(alerte, [mini, mini + 2 * s, M - mini, c * d * 2, alerte - c])],
                     f"Stock d'alerte = stock minimum + stock de sécurité = {mini} + {s} = {alerte}. Ne pas oublier le stock de sécurité.",
                     S_CALC)
        autres_jours = [f"Jour {j}" for j in (jour_cde + 1, jour_cde - 1, 5, 4, 3, 2) if 2 <= j <= 5 and j != jour_cde]
        fiche_txt = ", ".join(f"jour {j + 1} : {st}" for j, st in enumerate(stocks))
        exact = st_cde == alerte
        q_jour = Q("Fiche de stock",
                   f"Complète la fiche de stock de l'article {ref}. Quel jour faut-il passer la commande ?",
                   f"Jour {jour_cde}",
                   distincts(f"Jour {jour_cde}", autres_jours + ["Aucun jour : le stock reste au-dessus du stock de sécurité"]),
                   f"Stocks : {fiche_txt}. Le jour {jour_cde}, le stock ({st_cde}) "
                   + ("atteint" if exact else "passe sous")
                   + f" le stock d'alerte ({alerte}) : on commande dès qu'il l'atteint ou passe dessous.",
                   S_FICHE)
        q_qte = Q("Quantité à commander",
                  f"Le jour {jour_cde}, quelle quantité de {arts} faut-il commander ?",
                  f"{qte} {arts}",
                  [f"{x} {arts}" for x in distincts(qte, [M - alerte, M - mini, M - s, M, M - st_cde + s])],
                  f"Quantité à commander = stock maximum − stock au moment de la commande = {M} − {st_cde} = {qte}.",
                  S_CALC)
        q_liv = Q("Délai de livraison",
                  f"La commande est passée le jour {jour_cde}. Quel jour la livraison est-elle prévue ?",
                  f"Jour {livraison}",
                  distincts(f"Jour {livraison}", [f"Jour {livraison - 1}", f"Jour {livraison + 1}", f"Jour {jour_cde + 1}", f"Jour {d}"]),
                  f"La livraison arrive {d} jours après la commande : jour {jour_cde} + {d} = jour {livraison}.",
                  S_FICHE)

        # ---------- pool de questions en rotation ----------
        conso_retard = retard * c

        def verdict(n):
            if n < s:
                return f"{n} {arts} consommés en plus : le stock de sécurité ({s}) suffit, il en reste {s - n}"
            if n == s:
                return f"{n} {arts} consommés en plus : c'est exactement le stock de sécurité, il ne reste plus de marge"
            return f"{n} {arts} consommés en plus : le stock de sécurité ({s}) ne suffit pas, risque de rupture"

        bon_verdict = verdict(conso_retard)
        faux_verdicts = [v for v in (
            f"{conso_retard} {arts} consommés en plus : le stock de sécurité ({s}) suffit, il en reste {max(s - conso_retard, 0) + s}",
            f"{conso_retard} {arts} consommés en plus : c'est exactement le stock de sécurité, il ne reste plus de marge",
            f"{conso_retard} {arts} consommés en plus : le stock de sécurité ({s}) ne suffit pas, risque de rupture",
        ) if v != bon_verdict]
        q_retard = Q("Imprévu : retard de livraison",
                     f"Au téléphone, {fournisseur} annonce {retard} jour{'s' if retard > 1 else ''} de retard de livraison. Que peux-tu dire, si les ventes restent normales ?",
                     bon_verdict,
                     faux_verdicts[:2] + ["Rien ne change : la commande est déjà passée"],
                     f"Pendant le retard, on consomme {retard} × {c} = {conso_retard}. On compare avec le stock de sécurité ({s}). "
                     f"Il faut aussi demander une date ferme, surveiller les sorties et prévenir {resp}.",
                     S_IMPREVU)

        moitie = qte // 2
        jours_exact = moitie / c
        jours = int(jours_exact)
        txt_jours = f"{jours} jours" if jours_exact == jours else f"environ {jours} jours"
        q_partiel = Q("Imprévu : livraison partielle",
                      f"{fournisseur} ne peut livrer que la moitié de ta commande de {qte} {arts}, soit {moitie}. Combien de jours de consommation cette moitié couvre-t-elle ?",
                      txt_jours,
                      distincts(txt_jours, [f"environ {qte // c} jours", f"{d} jours", f"environ {jours + 3} jours", f"environ {max(jours - 2, 1)} jours"]),
                      (f"{moitie} ÷ {c} = {jours} : " if jours_exact == jours else f"{moitie} ÷ {c} ≈ {nombre(round(jours_exact, 1), 1)} : ") + f"la moitié tient {txt_jours}. "
                      f"On accepte la livraison partielle, on demande la date du solde par écrit et on informe {resp}.",
                      S_IMPREVU)

        q_prix = Q("Imprévu : hausse de prix",
                   f"{fournisseur} annonce que ses prix ont augmenté de {hausse} % et que le nouveau tarif s'applique à ta commande. Que fais-tu ?",
                   f"Je n'accepte pas seul : je rappelle le tarif prévu, je demande le nouveau tarif par écrit et j'informe {resp}",
                   ["J'accepte tout de suite pour ne pas retarder la livraison",
                    "J'annule la commande sans prévenir personne",
                    f"Je promets de payer l'ancien prix plus tard, sans rien noter"],
                   f"Une hausse de prix est une décision qui revient à la responsable ({resp}) : l'assistant(e) ne l'accepte pas seul(e) et demande une confirmation écrite.",
                   S_IMPREVU)

        # La référence figure toujours dans l'objet : on ne la fait donc jamais « manquer » (sinon deux réponses possibles).
        manque = ELEMENTS_COURRIEL[[0, 2, 3, 4][i % 4]]
        objet = "" if manque == ELEMENTS_COURRIEL[0] else (
            f"Commande – {ref} {art}" + ("" if manque == ELEMENTS_COURRIEL[2] else f" – {qte} unités"))
        designation = "les articles" if manque == ELEMENTS_COURRIEL[1] else f"{arts}, référence {ref}"
        quantite = "" if manque == ELEMENTS_COURRIEL[2] else f"{qte} "
        date = "" if manque == ELEMENTS_COURRIEL[3] else f" Merci de nous livrer au plus tard le jour {livraison}."
        fin = " Merci." if manque == ELEMENTS_COURRIEL[4] else f" Cordialement, Prénom Nom, assistant(e) approvisionnement, {nom}."
        courriel = (f"Objet : {objet or '(vide)'} — « Madame, Monsieur, nous souhaitons vous commander {quantite}{designation}."
                    f"{date} Pouvez-vous nous confirmer la bonne réception de cette commande ?{fin} »")
        presents = [x for x in ELEMENTS_COURRIEL if x != manque]
        q_courriel = Q("Courriel de commande",
                       f"Voici le courriel de commande préparé pour {fournisseur}. {courriel} Que manque-t-il ?",
                       manque[0].upper() + manque[1:],
                       [p[0].upper() + p[1:] for p in presents[:3]],
                       "Un courriel de commande contient : un objet clair (commande + référence), la référence et la désignation, "
                       "la quantité, la date de livraison souhaitée, une formule de politesse et une signature (nom, fonction, entreprise).",
                       S_COURRIEL)

        ecart = fiche - compte
        q_inventaire = Q("Écart d'inventaire",
                         f"À l'inventaire, la fiche de stock de l'article {ref} indique {fiche}, mais on compte {compte} {arts}. Que fais-tu ?",
                         f"Écart de {ecart} manquants : je cherche la cause, je préviens {resp} et je corrige la fiche",
                         [f"Écart de {ecart} manquants : je corrige la fiche sans rien dire",
                          f"Écart de {fiche + compte} : je recommande tout de suite",
                          "Aucun écart à signaler : la fiche fait foi"],
                         f"Écart d'inventaire = stock de la fiche − stock compté = {fiche} − {compte} = {ecart}. On cherche la cause (casse, vol, erreur de saisie), "
                         "on informe le responsable et on corrige la fiche.",
                         "D1 · Fiche élève, partie 4 (étape 5) et partie 2 « Écart d'inventaire »")

        q_rupture = Q("Rupture de stock",
                      f"Chez {nom}, le stock de l'article {ref} tombe à 0 alors que des clients en demandent encore. Comment s'appelle cette situation ?",
                      "Une rupture de stock : ventes perdues, clients mécontents",
                      ["Un surstockage : argent bloqué", "Un écart d'inventaire", "Le stock d'alerte"],
                      "Rupture = trop peu de stock (plus d'articles disponibles : ventes perdues, production arrêtée). Surstockage = trop de stock.",
                      S_VOCA)

        q_surstock = Q("Surstockage",
                       f"Pour profiter d'un prix, un collègue veut commander {nombre(M * 4)} {arts}, alors que le stock maximum est de {M}. Quel est le risque ?",
                       "Un surstockage : coûts de stockage, argent bloqué, risque d'abîmer les articles",
                       ["Une rupture de stock : ventes perdues", "Aucun risque : plus on a de stock, mieux c'est",
                        "Un écart d'inventaire"],
                       f"Le stock maximum ({M}) est le niveau à ne pas dépasser : place, argent immobilisé. Au-delà, c'est le surstockage.",
                       S_VOCA)

        q_secu = Q("Stock de sécurité",
                   f"À quoi sert le stock de sécurité de {s} {arts} chez {nom} ?",
                   "C'est une réserve en plus, en cas de retard de livraison ou de hausse des ventes",
                   [f"C'est ce qu'on consomme pendant le délai de livraison ({mini})",
                    "C'est le niveau à ne jamais dépasser",
                    "C'est la quantité à commander à chaque fois"],
                   f"Ne pas confondre : stock minimum = consommé pendant le délai ({c} × {d} = {mini}) ; stock de sécurité = réserve en plus ({s}).",
                   S_PIEGES)

        q_unites = Q("Même unité partout",
                     f"Un collègue de {nom} donne la consommation de {art} par jour, mais le délai du fournisseur en semaines. Que faut-il faire avant de calculer le stock minimum ?",
                     "Mettre la consommation et le délai dans la même unité",
                     ["Multiplier directement les deux chiffres", "Ajouter le stock de sécurité au délai",
                      "Prendre le stock maximum à la place"],
                     "Piège du cours : compter le délai en semaines alors que la consommation est par jour. Même unité partout.",
                     S_PIEGES)

        q_appel = Q("Appel au fournisseur",
                    f"Tu appelles {fournisseur} pour confirmer la commande. Après t'être présenté(e) et avoir rappelé la commande, que fais-tu quand le fournisseur répond ?",
                    "J'écoute sa réponse et je la reformule",
                    ["Je raccroche pour envoyer un nouveau courriel", "Je conclus tout de suite et je remercie",
                     "Je lui donne les chiffres de vente de l'entreprise"],
                    "Le déroulé de l'appel : 1. se présenter ; 2. rappeler la commande ; 3. écouter et reformuler ; "
                    "4. vérifier avec ses calculs si le stock tient et proposer une solution ; 5. conclure et remercier.",
                    S_APPEL)

        q_maxi = Q("Stock maximum",
                   f"Chez {nom}, pourquoi le stock de l'article {ref} ne doit-il pas dépasser {M} ?",
                   "Par manque de place et pour ne pas bloquer d'argent",
                   ["Parce que c'est le niveau qui déclenche la commande",
                    "Parce que c'est la réserve en cas de retard",
                    "Parce que la loi interdit d'avoir plus de stock"],
                   "Le stock maximum est le niveau à ne pas dépasser : place disponible, argent immobilisé.",
                   S_VOCA)

        pool = [q_retard, q_partiel, q_prix, q_courriel, q_inventaire, q_rupture, q_surstock, q_secu, q_unites, q_appel, q_maxi]
        # Les imprévus et le courriel reviennent souvent : on en garde toujours 2 parmi les 4 premiers.
        extras = choisir_extras(pool[:4], i, 2) + choisir_extras(pool[4:], i, 3)
        sortie.append({
            "entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
            "questions": [q_min, q_alerte, q_jour, q_qte, q_liv] + extras,
        })
    return sortie
