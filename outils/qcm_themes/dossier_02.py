"""Dossier 2 · Valoriser les stocks et suivre les coûts : 10 QCM, une livraison à valoriser par entreprise fictive.

Méthodes du cours du professeur : diaporama « Séance Dossier 2 – Combien vaut notre stock ? » (artifact KtgPcyYB1enNeAXoQUvAsK)
et document de cours en ligne, séquence 1 (artifact HmFw2sswmcYkXq8JLZaY3y).
"""
from commun import Q, distincts, choisir_extras, eur2, nombre, pct, arrondi, D

COMPETENCE = "2.1.1"

DIAPO = "D2 · Diaporama « Combien vaut notre stock ? », diapo "
S_POURQUOI = DIAPO + "6 « Pourquoi donner une valeur au stock ? »"
S_COUT = DIAPO + "7 « Une entrée vaut son coût d'achat »"
S_PRINCIPE = DIAPO + "8 « Le CMUP, le principe »"
S_CMUP = DIAPO + "9 « Le CMUP, le calcul »"
S_FICHE = DIAPO + "10 « La fiche de stock valorisée au CMUP »"
S_PEPS = DIAPO + "11 « Premier entré, premier sorti »"
S_COMP = DIAPO + "12 « Deux méthodes, deux résultats »"

# entreprise, secteur, mois, article (pluriel), fournisseur, (stock initial, coût unitaire), première sortie,
# (quantité livrée, prix brut, remise %, transport total), deuxième sortie
# Les chiffres sont choisis pour que le coût d'achat et le CMUP tombent juste au centime.
ENTREPRISES = [
    ("Papeterie Lumen", "magasin de fournitures", "mars", "ramettes de papier", "Papiers du Nord", (400, "4.00"), 240, (340, "4.60", 5, "44.20"), 200),
    ("Cycles Barnier", "magasin de cycles", "avril", "casques", "Casque & Co", (80, "21.00"), 50, (70, "24.00", 5, "49.00"), 40),
    ("Sport Altitude", "magasin de sport", "mai", "gourdes", "Gourdes Alpines", (300, "7.50"), 140, (340, "8.20", 5, "71.40"), 220),
    ("Garage Montel", "garage automobile", "octobre", "batteries", "Batteries Est", (70, "32.00"), 40, (70, "36.00", 10, "112.00"), 45),
    ("Biscuiterie Lacombe", "biscuiterie", "novembre", "boîtes en métal", "Métal Déco", (900, "1.80"), 500, (850, "2.00", 5, "127.50"), 600),
    ("Savonnerie Azur", "savonnerie artisanale", "février", "flacons", "Verrerie Sud", (1500, "0.60"), 900, (1400, "0.80", 15, "28.00"), 1100),
    ("Chocolaterie Maëlle", "chocolaterie", "mars", "boîtes en carton", "Cartons Fins", (1400, "1.10"), 800, (900, "1.30", 10, "72.00"), 700),
    ("Textiles Arlequin", "atelier de couture", "septembre", "rouleaux de tissu", "Tissus Lyonnais", (90, "48.00"), 50, (110, "50.00", 2, "220.00"), 60),
    ("Imprimerie Graphéa", "imprimerie", "juin", "cartons de papier", "Papeterie Rhénane", (250, "15.00"), 160, (210, "16.50", 6, "102.90"), 130),
    ("Ébénisterie Morvan", "fabricant de meubles", "janvier", "poignées de porte", "Quincaillerie Jura", (300, "5.40"), 180, (280, "6.20", 5, "30.80"), 170),
]


def exact(x):
    """Refuse un résultat qui ne tombe pas juste au centime."""
    assert x == arrondi(x), x
    return arrondi(x)


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        nom, secteur, mois, art, fourn, (s0, c0), s1, (q, brut, rem, transport), s2 = e
        c0, brut, rem, transport = D(c0), D(brut), D(rem), D(transport)
        net = exact(brut * (100 - rem) / 100)
        tu = exact(transport / q)
        c1 = net + tu
        q0 = s0 - s1                       # stock restant juste avant la livraison
        v0, v1 = q0 * c0, q * c1
        cmup = exact((v0 + v1) / (q0 + q))
        final = q0 + q - s2
        sc, fc = s2 * cmup, final * cmup
        assert q0 < s2 < q0 + q and c1 > c0 and c1 != brut, nom
        sp = v0 + (s2 - q0) * c1
        fp = final * c1
        assert sc + fc == v0 + v1 == sp + fp and fp > fc and sp < sc, nom
        simple = arrondi((c0 + c1) / 2)
        n = nombre
        premier = "1er " + mois
        donnees = [["Stock", [f"{premier} : {n(s0)} {art} à {eur2(c0)} l'unité", f"5 {mois}, sortie : {n(s1)} {art}"]],
                   [f"Facture {fourn} du 11 {mois}, hors taxes",
                    [f"{n(q)} {art} à {eur2(brut)} l'unité", f"Remise : {pct(rem)}", f"Frais de transport : {eur2(transport)} pour toute la livraison"]],
                   ["Après la livraison", f"15 {mois}, sortie : {n(s2)} {art}"]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. L'entreprise vient de recevoir une livraison de {art}, "
                    "à un autre prix que la précédente. On te demande combien vaut le stock.")

        q_tu = Q("Frais d'achat", "Quel est le montant du transport par unité livrée ?", eur2(tu),
                 distincts(eur2(tu), [eur2(transport / (q0 + q)), eur2(transport / q0), eur2(transport / s0), eur2(tu * 2)]),
                 f"Transport par unité = frais de transport ÷ quantité livrée = {eur2(transport)} ÷ {n(q)} = {eur2(tu)}.", S_COUT)
        q_cout = Q("Coût d'achat", f"Quel est le coût d'achat unitaire des {art}, pour la livraison du 11 {mois} ?",
                   eur2(c1),
                   distincts(eur2(c1), [eur2(net), eur2(brut + tu), eur2(net - tu), eur2(brut)]),
                   f"Coût d'achat unitaire = prix d'achat net + frais d'achat par unité. Prix net : {eur2(brut)} − {pct(rem)} = {eur2(net)}. "
                   f"Coût d'achat : {eur2(net)} + {eur2(tu)} = {eur2(c1)}.", S_COUT)
        q_cmup = Q("CMUP", f"Quel est le CMUP après la livraison du 11 {mois} ?", eur2(cmup),
                   distincts(eur2(cmup), [eur2(simple), eur2(c1), eur2(c0), eur2((q * c0 + q0 * c1) / (q0 + q))]),
                   f"CMUP = (valeur du stock avant + valeur de l'entrée) ÷ (quantité avant + quantité entrée). Il restait {n(s0)} − {n(s1)} = {n(q0)} {art}. "
                   f"({eur2(v0)} + {eur2(v1)}) ÷ ({n(q0)} + {n(q)}) = {eur2(v0 + v1)} ÷ {n(q0 + q)} = {eur2(cmup)}.", S_CMUP)
        q_sc = Q("Sortie au CMUP", f"Avec le CMUP, quelle est la valeur de la sortie du 15 {mois} ?", eur2(sc),
                 distincts(eur2(sc), [eur2(s2 * c1), eur2(s2 * c0), eur2(s2 * simple), eur2(sp)]),
                 f"Chaque sortie est valorisée au CMUP, jusqu'à la prochaine entrée : {n(s2)} × {eur2(cmup)} = {eur2(sc)}.", S_FICHE)
        q_fc = Q("Stock final au CMUP", f"Avec le CMUP, combien vaut le stock après la sortie du 15 {mois} ?", eur2(fc),
                 distincts(eur2(fc), [eur2(fp), eur2(final * c0), eur2(v0 + v1), eur2(final * simple)]),
                 f"Il reste {n(q0 + q)} − {n(s2)} = {n(final)} {art}. Montant du stock = quantité × coût unitaire = {n(final)} × {eur2(cmup)} = {eur2(fc)}. "
                 f"Contrôle : {eur2(v0 + v1)} − {eur2(sc)} = {eur2(fc)}.", S_FICHE)
        q_sp = Q("Sortie en PEPS", f"Avec la méthode PEPS, quelle est la valeur de la sortie du 15 {mois} ?", eur2(sp),
                 distincts(eur2(sp), [eur2(s2 * c1), eur2(s2 * c0), eur2(sc)]),
                 f"On sort d'abord les {n(q0)} anciens : {n(q0)} × {eur2(c0)} = {eur2(v0)}. Il en manque {n(s2 - q0)}, pris dans la livraison : "
                 f"{n(s2 - q0)} × {eur2(c1)} = {eur2((s2 - q0) * c1)}. Total : {eur2(sp)}.", S_PEPS)
        q_fp = Q("Stock final en PEPS", f"Avec la méthode PEPS, combien vaut le stock après la sortie du 15 {mois} ?", eur2(fp),
                 distincts(eur2(fp), [eur2(fc), eur2(final * c0), eur2(q * c1), eur2(final * simple)]),
                 f"Les anciens sont tous sortis. Il reste {n(final)} {art} de la dernière livraison : {n(final)} × {eur2(c1)} = {eur2(fp)}.", S_PEPS)

        # Questions de cours, en rotation
        pool = [
            Q("CMUP", f"Un collègue calcule ({eur2(c0)} + {eur2(c1)}) ÷ 2 = {eur2(simple)} pour trouver le coût moyen. Que lui réponds-tu ?",
              "C'est faux : il faut tenir compte des quantités à chaque prix",
              ["C'est juste : on additionne les deux coûts et on divise par deux", "C'est faux : il faut prendre le coût le plus récent",
               "C'est faux : il faut ajouter la TVA avant de diviser"],
              f"Il y a {n(q0)} {art} à {eur2(c0)} et {n(q)} à {eur2(c1)} : les plus nombreux doivent peser plus lourd dans la moyenne. C'est une moyenne pondérée.", S_PRINCIPE),
            Q("CMUP", "Quand l'entreprise doit-elle recalculer le CMUP ?", "Après chaque entrée en stock",
              ["Après chaque sortie de stock", "Une seule fois, au début de l'année", "Seulement quand le stock est vide"],
              "Le CMUP est recalculé après chaque entrée. Il sert à valoriser toutes les sorties jusqu'à la prochaine entrée.", S_CMUP),
            Q("PEPS", "Que veut dire PEPS ?", "Premier entré, premier sorti",
              ["Prix d'entrée, prix de sortie", "Premier entré, prix de sortie", "Prix élevé, premier sorti"],
              "PEPS : premier entré, premier sorti. On vide d'abord les articles les plus anciens, à leur coût d'origine. On l'appelle aussi FIFO.", S_PEPS),
            Q("Comparer CMUP et PEPS", f"Ici, le prix des {art} a monté. Quelle méthode donne le stock final le plus élevé ?",
              "Le PEPS : il reste les articles les plus récents, donc les plus chers",
              ["Le CMUP : il reste les articles les plus anciens, donc les moins chers", "Le CMUP : une moyenne est toujours plus élevée",
               "Aucune : les deux donnent la même valeur"],
              f"Quand les prix montent, le PEPS donne des sorties moins chères et un stock final plus élevé : {eur2(fp)} contre {eur2(fc)} au CMUP.", S_COMP),
            Q("Comparer CMUP et PEPS", "Quel est l'écart entre le stock final en PEPS et le stock final au CMUP ?", eur2(fp - fc),
              distincts(eur2(fp - fc), [eur2((c1 - cmup) * s2), eur2((c1 - c0) * final), eur2(0), eur2((fp - fc) * 2)]),
              f"PEPS : {eur2(fp)}. CMUP : {eur2(fc)}. Écart : {eur2(fp)} − {eur2(fc)} = {eur2(fp - fc)}. Deux méthodes, deux résultats.", S_COMP),
            Q("Frais d'achat", f"{nom} achète aussi des {art} à l'étranger. Quel frais s'ajoute au prix pour calculer le coût d'achat ?",
              "Les droits de douane",
              ["La publicité pour les vendre", "Le loyer de l'entreprise", "La livraison chez les clients"],
              "Les frais d'achat sont payés pour faire venir l'article : transport, droits de douane, assurance du transport.", S_COUT),
            Q("Pourquoi valoriser", f"Un incendie détruit la réserve de {nom}. À quoi sert la valeur du stock ?",
              "À l'assureur, qui rembourse la valeur du stock",
              ["À la banque, qui rembourse les emprunts de l'entreprise", "Au fournisseur, qui remplace les articles", "Aux clients, qui annulent leurs commandes"],
              "En cas d'incendie ou de vol, l'assureur rembourse la valeur du stock. Il faut donc la connaître.", S_POURQUOI),
            Q("Choix de la méthode", f"{nom} utilise le CMUP. Un collègue propose de passer au PEPS cette année, puis de revenir au CMUP l'an prochain. Qu'en penses-tu ?",
              "Non : l'entreprise garde la même méthode d'une année sur l'autre",
              ["Oui : on choisit chaque année la méthode qui donne le stock le plus élevé", "Oui : les deux méthodes donnent le même résultat",
               "Non : la méthode PEPS est interdite"],
              "L'entreprise choisit une méthode et la garde d'une année sur l'autre.", S_COMP),
            Q("Suivre les coûts", f"Le coût moyen des {art} est passé de {eur2(c0)} à {eur2(cmup)}. Comment l'expliques-tu ?",
              "Les nouveaux articles coûtent plus cher que les anciens",
              ["Les sorties ont été plus nombreuses que les entrées", "Le stock a baissé, donc chaque article vaut plus", "La TVA a été ajoutée au coût d'achat"],
              f"La livraison est entrée à {eur2(c1)} l'unité, au lieu de {eur2(c0)} pour les anciens : le coût moyen monte.", S_PRINCIPE),
            Q("Pourquoi valoriser", f"L'entreprise connaît le coût des {art} qui sortent du stock. Que peut-elle calculer ?",
              "La marge : ce que rapportent les articles vendus",
              ["Le stock de sécurité : la réserve en cas de retard", "Le délai de livraison du fournisseur", "Le nombre de salariés à embaucher"],
              "On sait combien ont coûté les articles vendus, donc ce qu'ils rapportent : c'est la marge.", S_POURQUOI),
        ]
        extras = choisir_extras(pool, i, 3)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_tu, q_cout, q_cmup, q_sc, q_fc, q_sp, q_fp] + extras})
    return sortie
