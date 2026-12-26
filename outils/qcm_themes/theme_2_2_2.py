"""Thème 2.2.2 · Appliquer les procédures de règlement des fournisseurs, sous-traitants et prestataires (D8)."""
import datetime as dt
from commun import Q, distincts, choisir_extras, eur2, D

COMPETENCE = "2.2.2"

S_VOCA = "D8 · Fiche élève, partie 1 « Le vocabulaire »"
S_PROC = "D8 · Fiche élève, partie 2 « La procédure de règlement »"
S_ECH = "D8 · Fiche élève, partie 3 « Calculer une échéance »"
S_LOI = "D8 · Fiche élève, partie 4 « Ce que dit la loi »"
S_EX = "D8 · Fiche élève, partie 5 « L'exemple résolu : le compte 401 »"
S_PIEGES = "D8 · Fiche élève, partie 6 « Les pièges à éviter »"

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def fr(d, jour=False):
    j = "1er" if d.day == 1 else str(d.day)
    return (JOURS[d.weekday()] + " " if jour else "") + f"{j} {MOIS[d.month - 1]}"


def explication_echeance(d, n):
    """Méthode du cours : jours restants dans le mois, puis on continue dans les mois suivants."""
    def nb_jours(an, mois):
        suivant = dt.date(an + (mois == 12), mois % 12 + 1, 1)
        return (suivant - dt.date(an, mois, 1)).days
    reste = nb_jours(d.year, d.month) - d.day
    etapes = [f"il reste {reste} jours en {MOIS[d.month - 1]} ({d.day + 1} au {nb_jours(d.year, d.month)})"]
    n2 = n - reste
    etapes.append(f"{n} − {reste} = {n2}")
    an, mois = d.year + (d.month == 12), d.month % 12 + 1
    while n2 > nb_jours(an, mois):
        lg = nb_jours(an, mois)
        etapes.append(f"{MOIS[mois - 1]} compte {lg} jours : {n2} − {lg} = {n2 - lg}")
        n2 -= lg
        an, mois = an + (mois == 12), mois % 12 + 1
    fin = d + dt.timedelta(days=n)
    assert (fin.month, fin.day) == (mois, n2)
    return "Date de facture + " + str(n) + " jours : " + " ; ".join(etapes) + f" → échéance le {fr(fin)}."


def M(s):
    return D(s.replace(" ", ""))


# entreprise, secteur, responsable, fournisseur, sous-traitant/prestataire (nom, rôle),
# facture 1 (n°, date, montant) + avoir 1, facture 2 à payer (n°, date, montant, délai en jours) + avoir 2,
# facture 3 récente (n°, date, montant)
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", "Mme Collin", "Bois du Jura", ("Sculptures Lebrun", "sous-traitant : il sculpte les pieds de table"),
     ("F-118", dt.date(2027, 1, 8), "4 860.00", "120.00"), ("F-162", dt.date(2027, 2, 12), "3 924.00", 30, "84.00"), ("F-201", dt.date(2027, 3, 2), "2 550.00")),
    ("Biscuiterie Lacombe", "biscuiterie", "M. Aubert", "Farines Beauce", ("Nettoyage Éclat", "prestataire : il nettoie l'atelier"),
     ("FB-0412", dt.date(2027, 3, 5), "2 640.00", "96.00"), ("FB-0450", dt.date(2027, 3, 18), "3 180.00", 45, "0.00"), ("FB-0497", dt.date(2027, 4, 22), "1 875.60")),
    ("Textiles Arlequin", "atelier de couture", "Mme Benoît", "Tissus Lyonnais", ("Broderies Vasquez", "sous-traitant : il brode les logos"),
     ("TL-2207", dt.date(2027, 4, 14), "5 412.00", "210.00"), ("TL-2251", dt.date(2027, 5, 21), "4 308.00", 30, "156.00"), ("TL-2290", dt.date(2027, 6, 10), "2 964.00")),
    ("Garage Montel", "garage automobile", "M. Montel", "Autopièces Rhône", ("Informatique Sud", "prestataire : il assure la maintenance du logiciel"),
     ("AR-889", dt.date(2027, 5, 3), "1 968.00", "48.00"), ("AR-921", dt.date(2027, 5, 27), "2 412.00", 60, "0.00"), ("AR-956", dt.date(2027, 6, 28), "3 105.60")),
    ("Savonnerie Azur", "savonnerie artisanale", "Mme Ferrand", "Huiles du Midi", ("Étiquettes Express", "sous-traitant : il imprime les étiquettes"),
     ("HM-301", dt.date(2027, 6, 2), "3 720.00", "180.00"), ("HM-334", dt.date(2027, 6, 24), "2 856.00", 30, "72.00"), ("HM-360", dt.date(2027, 7, 20), "1 608.00")),
    ("Cycles Barnier", "magasin de cycles", "Mme Okafor", "Pédalux", ("Transports Alpins", "prestataire : il livre les vélos aux clients"),
     ("PX-77", dt.date(2027, 8, 9), "6 240.00", "312.00"), ("PX-91", dt.date(2027, 9, 14), "4 572.00", 45, "0.00"), ("PX-104", dt.date(2027, 10, 5), "2 100.00")),
    ("Imprimerie Graphéa", "imprimerie", "Mme Nguyen", "Papeteries Delval", ("Reliures Martin", "sous-traitant : il relie les catalogues"),
     ("PD-5530", dt.date(2027, 9, 6), "7 380.00", "246.00"), ("PD-5588", dt.date(2027, 9, 29), "5 016.00", 30, "120.00"), ("PD-5612", dt.date(2027, 10, 25), "3 240.00")),
    ("Chocolaterie Maëlle", "chocolaterie", "Mme Haddad", "Cacao Import", ("Froid Service", "prestataire : il entretient les chambres froides"),
     ("CI-140", dt.date(2027, 10, 11), "8 160.00", "408.00"), ("CI-152", dt.date(2027, 10, 28), "6 732.00", 60, "0.00"), ("CI-171", dt.date(2027, 11, 24), "4 488.00")),
    ("Atelier Cuir Marin", "maroquinerie", "Mme Roche", "Tannerie du Lot", ("Coutures Lamy", "sous-traitant : il coud les doublures"),
     ("TL-66", dt.date(2027, 10, 19), "2 088.00", "54.00"), ("TL-73", dt.date(2027, 11, 16), "2 664.00", 30, "90.00"), ("TL-80", dt.date(2027, 12, 6), "1 512.00")),
    ("Restaurant Le Pressoir", "restaurant", "M. Lambert", "Primeurs du Val", ("Linge Blanc", "prestataire : il lave le linge de table"),
     ("PV-1204", dt.date(2027, 11, 3), "1 236.00", "36.00"), ("PV-1239", dt.date(2027, 11, 22), "1 518.00", 45, "0.00"), ("PV-1270", dt.date(2027, 12, 13), "984.00")),
]


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, resp, fourn, (st_nom, st_role), (n1, d1, m1, av1), (n2, d2, m2, delai, av2), (n3, d3, m3) = e
        m1, av1, m2, av2, m3 = M(m1), M(av1), M(m2), M(av2), M(m3)
        reg1 = m1 - av1
        ech = d2 + dt.timedelta(days=delai)
        reste_mois = (dt.date(d2.year + (d2.month == 12), d2.month % 12 + 1, 1) - d2).days - 1
        a_payer = m2 - av2
        lignes = [f"{fr(d1)} · Facture {n1} · crédit {eur2(m1)} · lettre A",
                  f"Avoir sur {n1} · débit {eur2(av1)} · lettre A",
                  f"Virement, règlement de {n1} · débit {eur2(reg1)} · lettre A",
                  f"{fr(d2)} · Facture {n2} · crédit {eur2(m2)} · « {delai} jours date de facture, par virement » · bon à payer signé"]
        if av2:
            lignes.append(f"Avoir sur {n2} · débit {eur2(av2)}")
        lignes.append(f"{fr(d3)} · Facture {n3} · crédit {eur2(m3)}")
        donnees = [["Compte 401 " + fourn, lignes]]
        contexte = (f"Tu es assistant(e) comptable chez {nom}, {secteur}. Tu prépares le règlement des fournisseurs avec {resp}, "
                    f"qui signe les bons à payer et valide les virements.")

        bon_ech = fr(ech)
        q_ech = Q("Échéance",
                  f"La facture {n2} est datée du {fr(d2)}, payable à {delai} jours date de facture. Quelle est son échéance ?",
                  bon_ech,
                  distincts(bon_ech, [fr(ech + dt.timedelta(days=1)), fr(ech - dt.timedelta(days=1)),
                                      fr(d2.replace(month=d2.month % 12 + 1) if delai == 30 else d2 + dt.timedelta(days=delai + 2)),
                                      fr(d2 + dt.timedelta(days=delai - 3)), fr(ech + dt.timedelta(days=2))]),
                  explication_echeance(d2, delai),
                  S_ECH)
        if av2:
            q_montant = Q("Payer facture − avoir",
                          f"Combien vas-tu payer à {fourn} pour la facture {n2} ?",
                          eur2(a_payer),
                          distincts(eur2(a_payer), [eur2(m2), eur2(m2 + av2), eur2(a_payer + m3), eur2(m2 - av1)]),
                          f"On paie facture − avoir : {eur2(m2)} − {eur2(av2)} = {eur2(a_payer)}. Piège : oublier un avoir.",
                          S_PIEGES)
        else:
            q_montant = Q("Montant à payer",
                          f"Combien vas-tu payer à {fourn} pour la facture {n2} ?",
                          eur2(m2),
                          distincts(eur2(m2), [eur2(m2 + m3), eur2(m2 - av1), eur2(m2 + 40), eur2(m3)]),
                          f"Il n'y a pas d'avoir sur {n2} : on paie le montant de la facture, {eur2(m2)}, à l'échéance.",
                          S_PROC)
        montant = a_payer if av2 else m2
        q_ecr = Q("Enregistrer le règlement",
                  f"Le virement à {fourn} est fait. Quelle écriture passes-tu ?",
                  f"401 {fourn} au débit, 512 Banque au crédit : {eur2(montant)}",
                  [f"512 Banque au débit, 401 {fourn} au crédit : {eur2(montant)}",
                   f"607 Achats au débit, 512 Banque au crédit : {eur2(montant)}",
                   f"401 {fourn} au crédit, 411 Clients au débit : {eur2(montant)}"],
                  "Règlement d'un fournisseur : 401 au débit, 512 Banque au crédit.", S_EX)
        lettres = f"La facture {n2}" + (", son avoir" if av2 else "") + " et le virement"
        q_lettre = Q("Lettrage",
                     f"Après le paiement, quelles lignes du compte 401 reçoivent la lettre B ?",
                     lettres,
                     distincts(lettres, [f"Les factures {n2} et {n3}", f"La facture {n3} et le virement",
                                         f"La facture {n1} et le virement", f"La facture {n2} seule"]),
                     "Le lettrage relie par une même lettre une facture, ses avoirs et son règlement.", S_EX)
        q_solde = Q("Justifier le solde",
                    f"Après le paiement de {n2}, que doit encore {nom} à {fourn} ?",
                    f"{eur2(m3)} : la facture {n3}, sans lettre",
                    distincts(f"{eur2(m3)} : la facture {n3}, sans lettre",
                              [f"{eur2(m3 + m2)} : les factures {n2} et {n3}", "0,00 € : toutes les factures sont payées",
                               f"{eur2(av1)} : l'avoir sur {n1}", f"{eur2(m1)} : la facture {n1}"]),
                    "Une ligne sans lettre est une facture qui reste à payer : c'est elle qui explique le solde.", S_EX)
        q_bap = Q("Bon à payer",
                  f"Une autre facture de {fourn} arrive sans bon à payer signé. Que fais-tu ?",
                  f"Je la bloque et je préviens {resp}",
                  ["Je la paie tout de suite : le fournisseur attend", "Je signe moi-même le bon à payer", "Je la paie à moitié en attendant"],
                  "Piège : payer une facture sans bon à payer. Le BAP est l'accord écrit du responsable, après contrôle de la facture.",
                  S_PIEGES)
        q_quand = Q("Payer à l'échéance",
                    f"Un collègue veut payer {n2} dès aujourd'hui, avant l'échéance, « pour être tranquille ». Qu'en penses-tu ?",
                    "On paie à l'échéance, ni avant, ni après",
                    ["Bonne idée : le plus tôt est le mieux pour l'entreprise", "On paie toujours 10 jours après l'échéance, pas avant",
                     "On attend la relance du fournisseur"],
                    "Procédure : je paie à l'échéance, ni avant, ni après.", S_PROC)
        nb_f = 2 + i % 3
        q_penal = Q("Paiement en retard",
                    f"{nom} a payé {nb_f} factures en retard. Quelle indemnité forfaitaire le fournisseur peut-il réclamer, en plus des pénalités ?",
                    f"{40 * nb_f} €",
                    distincts(f"{40 * nb_f} €", ["40 €", f"{40 * nb_f * 2} €", "0 €", f"{40 * (nb_f + 1)} €"]),
                    f"En cas de retard : pénalités pour chaque jour de retard et indemnité forfaitaire de 40 € par facture : {nb_f} × 40 = {40 * nb_f} €.",
                    S_LOI)
        q_loi = Q("Délai légal",
                  f"{fourn} propose à {nom} de payer à 90 jours date de facture. Est-ce possible ?",
                  "Non : 60 jours au maximum après la date de la facture",
                  ["Oui : le délai est libre si les deux entreprises sont d'accord", "Oui, si le montant est inférieur à 10 000 €", "Non : 10 jours au maximum après la date de la facture"],
                  "Le délai convenu entre professionnels est au maximum de 60 jours après la date de la facture ; sans accord, 30 jours après la livraison.",
                  S_LOI)
        q_relance = Q("Payer deux fois",
                      f"{fourn} envoie une relance pour la facture {n1}. Que fais-tu avant de payer ?",
                      f"Je vérifie le compte 401 : {n1} est lettrée, donc déjà payée",
                      ["Je paie tout de suite, pour éviter les pénalités de retard et l'indemnité", "Je paie la moitié et j'attends la réponse", "Je demande un avoir au fournisseur"],
                      "Piège : payer deux fois après une relance. On vérifie le lettrage du compte 401 avant de payer.", S_PIEGES)
        q_rib = Q("RIB",
                  f"Un courriel de « {fourn} » demande de payer {n2} sur un nouveau RIB. Que fais-tu ?",
                  "J'appelle le numéro de la fiche fournisseur",
                  ["J'utilise le nouveau RIB : le courriel vient du fournisseur", "Je réponds au courriel pour demander une confirmation du RIB", "Je paie la moitié sur chaque RIB"],
                  "Piège : changer de RIB sur un simple courriel. On utilise le RIB de la fiche fournisseur et on appelle le numéro connu.",
                  S_PIEGES)
        q_st = Q("Fournisseur, sous-traitant, prestataire",
                 f"{st_nom} travaille pour {nom} : {st_role.split(' : ')[1]}. Comment l'appelle-t-on ?",
                 st_role.split(" : ")[0][0].upper() + st_role.split(" : ")[0][1:],
                 [x for x in ("Fournisseur", "Sous-traitant", "Prestataire", "Client") if x.lower() != st_role.split(" : ")[0]][:3],
                 "Fournisseur : vend des biens ; sous-traitant : fabrique une partie du produit ; prestataire : rend un service.",
                 S_VOCA)
        q_echeancier = Q("Échéancier",
                         f"À quoi sert l'échéancier de {nom} ?",
                         "À lister les factures à payer, classées par échéance",
                         ["À lister les factures des clients, classées par échéance", "À calculer la TVA du mois", "À ranger les bons de livraison"],
                         "Échéancier : liste des factures à payer, classées par échéance. On le surveille pour éviter les pénalités.",
                         S_VOCA)
        pool = [q_quand, q_penal, q_loi, q_relance, q_rib, q_st, q_echeancier]
        extras = choisir_extras(pool, i, 4)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_ech, q_montant, q_ecr, q_lettre, q_solde, q_bap] + extras})
    return sortie
