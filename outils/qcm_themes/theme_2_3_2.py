"""Thème 2.3.2 · Actualiser et diffuser l'information interne sur le support adéquat (D16)."""
from commun import Q, distincts, choisir_extras

COMPETENCE = "2.3.2"

S_VOCA = "D16 · Fiche élève, partie 1 « Le vocabulaire »"
S_METH = "D16 · Fiche élève, partie 2 « La méthode en 4 questions »"
S_EX = "D16 · Fiche élève, partie 3 « L'exemple résolu : une note de service »"
S_REGLES = "D16 · Fiche élève, partie 4 « Les règles à connaître »"
S_PIEGES = "D16 · Fiche élève, partie 5 « Les pièges à éviter »"
S_Q2 = "D16 · Fiche professeur, corrigé du cours, partie 1 (Q2)"
S_Q3 = "D16 · Fiche professeur, corrigé du cours, partie 1 (Q3)"
S_EXO = "D16 · Dossier élève, exercice individuel (situation e) · Fiche professeur, corrigé de l'exercice"
S_PHRASES = "D16 · Fiche professeur, « Les 3 phrases clés »"

# entreprise, secteur, équipe sans ordinateur (nom, nombre), responsable d'équipe, réunion habituelle,
# consigne (objet court, texte, date, lieu), information (objet), salarié absent (prénom, remplaçant, motif),
# local (nom, consigne de sécurité), espace partagé, élément manquant dans le brouillon, date du jour (AAAA-MM-JJ), numéro de note
ENTREPRISES = [
    ("Ébénisterie Morvan", "fabricant de meubles", ("l'atelier", 9), "Karim, chef d'atelier", "la réunion du lundi",
     ("formation-scie", "formation obligatoire à la nouvelle scie à format", "le jeudi 14 octobre, de 9 h à 11 h", "à l'atelier"),
     "le nouveau contrat de maintenance des machines", ("Hugo", "Karim", "une opération du genou"),
     ("le local des vernis", "ne pas stocker plus de 20 litres de vernis"), "Morvan-Commun", "date", "2027-10-04", "07"),
    ("Biscuiterie Lacombe", "biscuiterie", ("le fournil", 7), "Léa, cheffe de production", "le point du matin",
     ("hygiene", "port de la charlotte obligatoire", "à partir du lundi 8 novembre", "au fournil"),
     "le changement de fournisseur de farine", ("Samir", "Léa", "une grippe"),
     ("la chambre froide", "fermer la porte après chaque passage"), "Lacombe-Partage", "lieu", "2027-10-28", "12"),
    ("Cycles Barnier", "magasin de cycles", ("l'atelier de réparation", 4), "Yanis, chef d'atelier", "la réunion du mardi",
     ("rangement-atelier", "rangement de l'atelier chaque samedi de 17 h à 17 h 30", "à partir du samedi 5 juin", "à l'atelier de réparation"),
     "les nouveaux horaires d'ouverture du magasin", ("Nina", "Yanis", "une hospitalisation"),
     ("la réserve des pneus", "ne pas empiler les pneus au-delà de 1,50 m"), "Barnier-Équipe", "contact", "2027-05-26", "04"),
    ("Chocolaterie Maëlle", "chocolaterie", ("le laboratoire", 6), "Inès, cheffe chocolatière", "le point du lundi",
     ("temperage", "formation obligatoire à la nouvelle tempéreuse", "le mercredi 13 octobre, de 14 h à 16 h", "au laboratoire"),
     "le nouveau contrat d'entretien des chambres froides", ("Paul", "Inès", "une allergie sévère"),
     ("le local de stockage", "ne pas empiler les cartons au-delà de 1,80 m"), "Maëlle-Commun", "date", "2027-10-01", "09"),
    ("Imprimerie Graphéa", "imprimerie", ("l'atelier d'impression", 11), "Lucas, chef d'atelier", "la réunion du lundi",
     ("bouchons-oreilles", "port obligatoire des bouchons d'oreilles", "à partir du lundi 15 mars", "à l'atelier d'impression"),
     "le nouveau logiciel de planning", ("Chloé", "Lucas", "un congé maladie"),
     ("le local des encres", "garder la porte fermée et la ventilation allumée"), "Graphéa-Partage", "lieu", "2027-03-05", "03"),
    ("Savonnerie Azur", "savonnerie artisanale", ("l'atelier de fabrication", 5), "Clara, cheffe d'atelier", "le point du matin",
     ("gants", "port des gants et des lunettes pour manipuler la soude", "à partir du lundi 6 septembre", "à l'atelier de fabrication"),
     "la nouvelle offre de mutuelle", ("Tom", "Clara", "une blessure à la main"),
     ("le local des huiles", "ranger les bidons au sol, jamais en hauteur"), "Azur-Équipe", "contact", "2027-08-30", "06"),
    ("Garage Montel", "garage automobile", ("l'atelier mécanique", 8), "Nicolas, chef d'atelier", "la réunion du lundi",
     ("pont", "formation obligatoire au nouveau pont élévateur", "le vendredi 18 juin, de 8 h à 10 h", "à l'atelier mécanique"),
     "le nouveau contrat de nettoyage des locaux", ("Malik", "Nicolas", "une opération de l'épaule"),
     ("le local des huiles usagées", "ne jamais fumer ni approcher une flamme"), "Montel-Commun", "date", "2027-06-07", "05"),
    ("Textiles Arlequin", "atelier de couture", ("l'atelier de couture", 10), "Jade, cheffe d'atelier", "le point du lundi",
     ("ciseaux", "rangement des ciseaux dans les boîtes fermées à chaque pause", "à partir du lundi 4 octobre", "à l'atelier de couture"),
     "la nouvelle carte de restauration", ("Emma", "Jade", "un examen médical"),
     ("la réserve de tissus", "laisser libre l'accès à l'extincteur"), "Arlequin-Partage", "contact", "2027-09-27", "08"),
    ("Restaurant Le Pressoir", "restaurant", ("la cuisine", 6), "Marc, chef de cuisine", "le briefing de 11 h",
     ("allergenes", "affichage des allergènes sur chaque plat du jour", "à partir du mardi 1er juin", "en cuisine"),
     "le nouveau fournisseur de légumes", ("Lina", "Marc", "une fracture"),
     ("la chambre froide", "noter la température matin et soir"), "Pressoir-Équipe", "contact", "2027-05-24", "02"),
    ("Atelier Cuir Marin", "maroquinerie", ("l'atelier", 5), "Manon, cheffe d'atelier", "la réunion du lundi",
     ("cutters", "utilisation des cutters avec le gant de protection", "à partir du lundi 8 novembre", "à l'atelier"),
     "le nouveau contrat du copieur", ("Rayan", "Manon", "une infection"),
     ("le local de teinture", "aérer 10 minutes après chaque utilisation"), "CuirMarin-Commun", "date", "2027-11-02", "10"),
]


FEMININS = {"Nina", "Chloé", "Emma", "Lina"}


def cas():
    sortie = []
    for i, e in enumerate(ENTREPRISES):
        (nom, secteur, (equipe, nb), chef, reunion, (slug, consigne, quand, ou), info, (absent, remplacant, motif),
         (local, secu), espace, manque, date_iso, num) = e
        chef_prenom = chef.split(",")[0]
        elle = absent in FEMININS
        absent_e = "absente" if elle else "absent"
        le_la = "la" if elle else "le"
        nom_fichier = f"{date_iso}_NS-{num}_{slug}.pdf"
        donnees = [["Équipes", f"{equipe} : {nb} salariés, sans ordinateur, chef : {chef} · le bureau : ordinateurs, messagerie, agenda partagé"],
                   ["Réunion habituelle", reunion],
                   ["Espace collaboratif", f"« {espace} » (dossier partagé, agenda partagé, messagerie), sauvegardé chaque nuit"],
                   ["À diffuser", [f"Consigne de la direction : {consigne}, {quand}, {ou}",
                                   f"Information : {info}",
                                   f"{absent} sera {absent_e} 3 semaines ({motif}) ; {remplacant} {le_la} remplace",
                                   f"Sécurité dans {local} : {secu}"]]]
        contexte = (f"Tu es assistant(e) chez {nom}, {secteur}. La direction te demande de diffuser plusieurs informations internes "
                    "puis de ranger chaque note dans l'espace collaboratif.")

        q_type = Q("Note de service",
                   f"Pour la consigne « {consigne} », quel écrit prépares-tu ?",
                   "Une note de service : elle donne une consigne à appliquer",
                   ["Une note d'information : elle informe l'équipe, sans donner aucune consigne", "Un simple message oral à la réunion, sans aucun écrit",
                    "Un compte rendu de réunion, pour garder une trace écrite"],
                   "Une note de service donne une consigne ; une note d'information informe.", S_PHRASES)
        q_support = Q("Choisir le support",
                      f"Comment diffuses-tu cette consigne aux {nb} salariés de {equipe} ?",
                      f"Affichage dans {equipe} et annonce à {reunion}",
                      [f"Un courriel à chaque salarié de {equipe}, avec accusé de lecture",
                       f"Le fichier dans le dossier partagé « {espace} », sans affichage",
                       f"Une visioconférence avec les {nb} salariés de {equipe}"],
                      f"Les salariés de {equipe} n'ont pas d'ordinateur : ils ne liraient pas le courriel. "
                      "Piège : envoyer un courriel à des salariés sans ordinateur.",
                      S_PIEGES)
        q_dest = Q("Destinataires",
                   "À qui s'adresse la note de service ?",
                   f"Aux salariés de {equipe} et à {chef}, avec une copie à la direction",
                   [f"À tout le personnel de {nom} et à ses clients, pour que chacun soit informé",
                    f"À la direction seulement, qui transmettra ensuite à {chef_prenom}",
                    f"À tous les contacts de la messagerie de {nom}"],
                   "Destinataires : les personnes qui ont besoin de l'information, et seulement elles (dans le cours : « Inès et les opérateurs "
                   "de l'atelier ; copie à la direction »). Piège : envoyer l'information à tout le monde.",
                   S_Q2)
        q_absence = Q("Données personnelles",
                      f"{absent} est {absent_e} 3 semaines pour {motif}. Qu'annonces-tu à l'équipe ?",
                      f"L'absence de {absent} et son remplacement par {remplacant}, sans le motif",
                      [f"L'absence et le motif ({motif}), pour que chacun comprenne", f"Rien : on ne parle jamais des absences",
                       f"Le motif seulement, affiché dans {equipe}"],
                      "Le motif médical est une donnée de santé : on dit seulement l'absence et le remplacement. "
                      "Une donnée personnelle ne va qu'à ceux qui en ont besoin.",
                      S_Q3)
        elements = {"date": ("la date", f"« {consigne[0].upper() + consigne[1:]}, {ou}. Pour toute question, s'adresser à {chef_prenom}. »"),
                    "lieu": ("le lieu", f"« {consigne[0].upper() + consigne[1:]}, {quand}. Pour toute question, s'adresser à {chef_prenom}. »"),
                    "contact": ("la personne à qui s'adresser", f"« {consigne[0].upper() + consigne[1:]}, {quand}, {ou}. »")}
        manquant, brouillon = elements[manque]
        autres = [v[0] for k, v in elements.items() if k != manque] + ["l'objet précis de la consigne à appliquer"]
        q_manque = Q("Rédiger la note",
                     f"Voici le brouillon du corps de la note : {brouillon} Que manque-t-il ?",
                     manquant[0].upper() + manquant[1:],
                     [a[0].upper() + a[1:] for a in autres][:3],
                     "Pour écrire, je vérifie : qui ? quoi ? quand ? où ? comment ? à qui s'adresser ? "
                     "Piège : oublier la date, le lieu ou le contact.",
                     S_PIEGES)
        faux_noms = ["note.pdf", f"NS-{num}.pdf", f"{slug}_note de service_définitive.docx",
                     f"{date_iso[8:10]}-{date_iso[5:7]}_{slug}.pdf"]
        q_nom = Q("Classer et nommer",
                  f"La note de service n° {date_iso[:4]}-{num} est datée du {date_iso[8:10]}/{date_iso[5:7]}/{date_iso[:4]}. Quel nom de fichier choisis-tu ?",
                  nom_fichier,
                  distincts(nom_fichier, faux_noms),
                  "Un nom clair, sur le modèle du cours : AAAA-MM-JJ_NS-numéro_objet.pdf. Piège : enregistrer « note.docx » sur son bureau.",
                  S_EX)

        q_info = Q("Note d'information",
                   f"Pour annoncer {info}, quel écrit prépares-tu ?",
                   "Une note d'information : elle informe, sans consigne",
                   ["Une note de service : elle donne une consigne à appliquer", "Une convocation à une réunion pour l'annoncer de vive voix",
                    "Un compte rendu, signé par chaque salarié"],
                   "Note d'information : un écrit qui informe, sans consigne.", S_VOCA)
        q_classe = Q("Classer l'information",
                     "Où ranges-tu la note de service une fois diffusée ?",
                     f"Dans « {espace} » : bon dossier, nom clair, droits d'accès",
                     ["Sur le bureau de mon ordinateur, dans un dossier « Notes » bien rangé",
                      "Dans ma messagerie, en gardant le courriel envoyé à l'équipe",
                      "Sur une clé USB que je range dans le tiroir du bureau"],
                     "Un seul endroit pour la version à jour : le dossier partagé, avec des droits d'accès.", S_REGLES)
        q_carac = Q("Note de service",
                    "Quelles sont les caractéristiques d'une note de service ?",
                    "Elle donne une consigne ; elle est datée, numérotée et signée par la direction",
                    ["Elle informe sans consigne ; elle est datée mais n'a pas besoin de signature",
                     "Elle est rédigée par le salarié concerné et signée par son chef d'équipe",
                     "Elle donne une consigne, sans date ni numéro, pour rester valable longtemps"],
                    "Une note de service donne une consigne ; elle est datée, numérotée et signée par la direction.", S_REGLES)
        q_sauv = Q("Sauvegarde",
                   f"« {espace} » est sauvegardé chaque nuit. À quoi sert une sauvegarde ?",
                   "À garder une copie de sécurité, pour ne rien perdre en cas de panne",
                   ["À envoyer chaque nuit une copie des fichiers aux clients", "À effacer les anciens fichiers pour libérer de la place",
                    "À donner accès au dossier à tout le personnel"],
                   "Sauvegarde : une copie de sécurité pour ne rien perdre.", S_VOCA)
        q_methode = Q("La méthode en 4 questions",
                      "Quelle est la première question à te poser avant de diffuser une information ?",
                      "Qui a besoin de l'information (et qui ne doit pas l'avoir) ?",
                      ["Quelle police et quelle mise en page choisir pour que la note soit belle ?", "Combien de pages faut-il écrire pour être complet ?",
                       "Comment l'envoyer à tout le monde le plus vite possible ?"],
                      "Méthode : 1. qui ? 2. quand ? 3. comment les destinataires la verront ? 4. où la classer, avec quel nom et quels droits ?",
                      S_METH)
        q_local = Q("Consigne de sécurité",
                    f"Consigne pour {local} : « {secu} ». Quel support choisis-tu ?",
                    f"Un affichage dans {local}",
                    ["Un courriel à toute l'équipe, à lire sur le téléphone", "Une visioconférence avec toute l'équipe", f"Le dossier partagé « {espace} » seulement"],
                    "La consigne doit être vue sur place, au moment où on en a besoin : un affichage dans le local.",
                    S_EXO)
        q_droits = Q("Droits d'accès",
                     "Les documents d'une réunion des associés sont confidentiels. Que fais-tu ?",
                     "Un dossier à accès réservé, et l'invitation dans l'agenda partagé",
                     ["Je les affiche dans l'atelier pour que les associés les voient",
                      "Le dossier commun ouvert à tous, et l'invitation par affichage",
                      "Je les envoie par courriel à tout le personnel, en mettant les associés en copie cachée"],
                     "Droits d'accès : qui peut lire, qui peut modifier un dossier. Documents confidentiels : dossier à accès réservé.",
                     S_Q2)
        pool = [q_info, q_classe, q_carac, q_sauv, q_methode, q_local, q_droits]
        extras = choisir_extras(pool, i, 4)
        sortie.append({"entreprise": nom, "secteur": secteur, "contexte": contexte, "donnees": donnees,
                       "questions": [q_type, q_support, q_dest, q_absence, q_manque, q_nom] + extras})
    return sortie
