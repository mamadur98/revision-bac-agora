// Banque de QCM — Bac Pro AGOrA, Bloc 2 (E2)
// Chaque question : compétence, série, notion, 4 choix (la bonne réponse est TOUJOURS le premier choix
// dans ce fichier ; l'appli mélange l'ordre à l'affichage), explication et source dans les cours du professeur.
// Toutes les questions sont publiées. Le statut sert au suivi de la relecture par les professeurs :
// "a_relire" (pas encore relue), "relue" (relue, OK), "a_corriger" (signalée, reste visible en attendant
// la correction) ou "retiree" (cachée aux élèves).
(function () {
  var Q = [];
  var compteur = {};
  function q(competence, serie, notion, question, choix, explication, source) {
    var cle = serie;
    compteur[cle] = (compteur[cle] || 0) + 1;
    Q.push({
      id: serie + "-" + String(compteur[cle]).padStart(2, "0"),
      competence: competence,
      serie: serie,
      notion: notion,
      question: question,
      choix: choix,
      bonne: 0,
      explication: explication,
      source: source,
      statut: "a_relire",
      remarque: ""
    });
  }

  // =====================================================================
  // ACTIVITÉ 2.1 · SÉRIE A (25 questions)
  // =====================================================================

  // 2.1.1 · D1
  q("2.1.1", "2.1-A", "Stock minimum",
    "Comment calcule-t-on le stock minimum ?",
    ["Consommation journalière × délai de livraison", "Stock maximum − stock au moment de la commande", "Consommation journalière + stock de sécurité", "Stock d'alerte − stock de sécurité − délai de livraison"],
    "Le stock minimum est la quantité consommée pendant le délai de livraison : consommation journalière × délai de livraison.",
    "D1 · Fiche élève, partie 3 « Les calculs à savoir faire »");
  q("2.1.1", "2.1-A", "Stock d'alerte",
    "Une entreprise vend 40 articles par jour, le délai de livraison est de 6 jours et le stock de sécurité de 80 articles. Quel est le stock d'alerte ?",
    ["320 articles", "240 articles", "280 articles", "480 articles"],
    "Stock minimum = 40 × 6 = 240. Stock d'alerte = stock minimum + stock de sécurité = 240 + 80 = 320 articles.",
    "D1 · Fiche élève, partie 3 « Exemple résolu »");
  q("2.1.1", "2.1-A", "Quantité à commander",
    "Le stock maximum est de 900 articles. Le jour de la commande, il reste 320 articles en stock. Combien faut-il commander ?",
    ["580 articles", "900 articles", "1 220 articles", "320 articles"],
    "Quantité à commander = stock maximum − stock au moment de la commande = 900 − 320 = 580 articles.",
    "D1 · Fiche élève, partie 3 « Les calculs à savoir faire »");
  q("2.1.1", "2.1-A", "Stock de sécurité",
    "Qu'est-ce que le stock de sécurité ?",
    ["Une réserve en cas de retard de livraison ou de hausse des ventes", "La quantité consommée entre la commande et la livraison des articles", "Le niveau à ne pas dépasser", "Le comptage réel des articles présents"],
    "Le stock de sécurité est une réserve en plus. Attention à ne pas le confondre avec le stock minimum, qui est la quantité consommée pendant le délai.",
    "D1 · Fiche élève, partie 2 « Le vocabulaire » et partie 5 « Les pièges »");
  q("2.1.1", "2.1-A", "Point de commande",
    "À quel moment doit-on passer la commande ?",
    ["Dès que le stock atteint le stock d'alerte", "Quand le stock passe sous le stock de sécurité", "Quand le stock est à zéro", "Une fois par mois, à date fixe"],
    "Le stock d'alerte est le « point de commande » : on commande dès qu'on l'atteint, sans attendre d'être en dessous.",
    "D1 · Fiche élève, partie 5 « Les pièges à éviter »");

  // 2.1.2 · D3
  q("2.1.2", "2.1-A", "Contrôle de la facture",
    "Pour contrôler la quantité facturée, avec quel document compare-t-on la facture d'achat ?",
    ["Le bon de réception", "Le bon de livraison", "Le devis", "Le relevé de compte"],
    "On compare avec le bon de réception, établi par le magasin après contrôle : les articles refusés n'apparaissent pas sur le bon de livraison.",
    "D3 · Fiche élève, partie 4 « La méthode » et partie 5 « Les pièges »");
  q("2.1.2", "2.1-A", "Net commercial",
    "250 cubes à 9,00 € avec une remise de 4 %. Quel est le net commercial ?",
    ["2 160 €", "2 250 €", "2 200 €", "2 340 €"],
    "Brut = 250 × 9,00 = 2 250 €. Remise = 2 250 × 4 % = 90 €. Net commercial = 2 250 − 90 = 2 160 €.",
    "D3 · Fiche élève, partie 3 « Exemple résolu »");
  q("2.1.2", "2.1-A", "Calcul de la TVA sur facture",
    "Net commercial 2 160 €, frais de port 40 €, TVA 20 %. Quel est le montant de la TVA ?",
    ["440 €", "432 €", "400 €", "528 €"],
    "La TVA se calcule sur le total HT, frais de port compris : (2 160 + 40) × 20 % = 2 200 × 20 % = 440 €.",
    "D3 · Fiche élève, partie 3 « Exemple résolu » et partie 5 « Les pièges »");
  q("2.1.2", "2.1-A", "Avoir",
    "Qu'est-ce qu'un avoir ?",
    ["Un document du fournisseur qui annule tout ou partie d'une facture", "Un document du magasin qui liste les articles refusés à la réception", "Un paiement d'avance au fournisseur", "Une remise accordée sur le bon de commande"],
    "L'avoir est établi par le fournisseur : il annule tout ou partie d'une facture (par exemple l'avoir de 147 € TTC de Bois & Formes).",
    "D3 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.2", "2.1-A", "Facture non conforme",
    "Tu découvres une erreur sur une facture d'achat. Que fais-tu ?",
    ["Je préviens mon responsable et je réclame un avoir au fournisseur", "Je paie la facture et je réclamerai plus tard", "Je corrige moi-même le montant sur la facture", "J'enregistre la facture dans le PGI sans rien dire à mon responsable"],
    "On n'enregistre et on ne fait payer une facture que si elle est conforme. Sinon : prévenir le responsable et réclamer un avoir.",
    "D3 · Fiche élève, partie 4 « La méthode » et partie 5 « Les pièges »");

  // 2.1.3 · D4
  q("2.1.3", "2.1-A", "Champ",
    "Dans une table de base de données, qu'est-ce qu'un champ ?",
    ["Une colonne : un type d'information (téléphone, courriel, délai…)", "Une ligne : toutes les informations sur un seul fournisseur ou un seul client", "Le code unique de chaque fournisseur", "Le fichier complet des fournisseurs"],
    "Le champ est une colonne de la table. La ligne, c'est l'enregistrement ; le code unique, c'est l'identifiant.",
    "D4 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.3", "2.1-A", "Enregistrement",
    "Dans la table « Fournisseurs », la ligne de Bois & Formes est…",
    ["un enregistrement", "un champ", "un identifiant", "un journal des mises à jour"],
    "Un enregistrement est une ligne de la table : tout ce qu'on sait sur un élément.",
    "D4 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.3", "2.1-A", "Doublon",
    "Deux lignes de la table ont le même nom et le même téléphone (F001 et F004). Quelle anomalie est-ce ?",
    ["Un doublon", "Un champ vide", "Une erreur de format", "Une donnée périmée"],
    "Le même élément enregistré deux fois est un doublon : même nom, même téléphone ou même courriel sur deux lignes.",
    "D4 · Fiche élève, partie 3 « Les 4 anomalies »");
  q("2.1.3", "2.1-A", "Erreur de format",
    "Un code postal à 4 chiffres ou un courriel sans @ sont des exemples…",
    ["d'erreur de format", "de doublon", "de donnée périmée", "de champ obligatoire"],
    "Une erreur de format, c'est une donnée qui n'a pas la bonne forme.",
    "D4 · Fiche élève, partie 3 « Les 4 anomalies »");
  q("2.1.3", "2.1-A", "Rechercher par le code",
    "Pour modifier une fiche sans créer de doublon, comment cherches-tu l'enregistrement ?",
    ["Par son code (identifiant)", "Par son nom", "Par sa ville", "Par la date de création"],
    "On cherche l'enregistrement par son code, pas par son nom, pour ne pas créer de doublon.",
    "D4 · Fiche élève, partie 4 « La méthode », étape 2");

  // 2.1.4 · D5
  q("2.1.4", "2.1-A", "Trois domaines de contraintes",
    "Quels sont les trois domaines de contraintes réglementaires étudiés pour Ludix ?",
    ["Le produit, les salariés, l'environnement", "Le prix, la publicité, la livraison", "Les clients, les fournisseurs, la banque", "La TVA, la paie, les stocks"],
    "Les trois domaines sont : le produit (CE, EN 71…), les salariés (DUERP, EPI, FDS) et l'environnement (filière REP).",
    "D5 · Fiche élève, partie 3 « Les trois domaines de contraintes »");
  q("2.1.4", "2.1-A", "Marquage CE",
    "Qui appose le marquage CE sur un jouet ?",
    ["Le fabricant, sous sa responsabilité", "L'État, après contrôle", "Le distributeur qui vend le jouet", "Le laboratoire d'essais"],
    "Piège classique : le marquage CE n'est pas donné par l'État. C'est le fabricant qui l'appose, sous sa responsabilité.",
    "D5 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.1.4", "2.1-A", "Norme EN 71",
    "À quoi correspondent les normes EN 71 ?",
    ["Aux normes européennes d'essai des jouets", "Au document d'évaluation des risques des salariés", "À la fiche de sécurité d'un produit dangereux", "Au recyclage des jouets"],
    "Les normes EN 71 sont les normes européennes d'essai des jouets : mécanique (71-1), inflammabilité (71-2), substances chimiques (71-3).",
    "D5 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.4", "2.1-A", "Avertissement",
    "« Dès 3 ans » sur une boîte de jouet, c'est…",
    ["un conseil d'âge, différent de l'avertissement obligatoire", "l'avertissement obligatoire sur les dangers pour les moins de 36 mois", "le marquage CE", "le numéro de lot"],
    "Il ne faut pas confondre le conseil d'âge « Dès 3 ans » et l'avertissement obligatoire « Ne convient pas aux enfants de moins de 36 mois ».",
    "D5 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.1.4", "2.1-A", "Traçabilité",
    "Quel élément de l'étiquette permet la traçabilité du jouet ?",
    ["Le numéro de lot", "Le marquage CE", "Le conseil d'âge", "Le prix de vente"],
    "La traçabilité, c'est pouvoir retrouver d'où vient un produit et à qui il a été vendu, grâce au numéro de lot (ex. L2701-TR30).",
    "D5 · Fiche élève, partie 2 et partie 4 « Vérifier une étiquette »");

  // 2.1.5 · D6
  q("2.1.5", "2.1-A", "Jour ouvré",
    "Qu'est-ce qu'un jour ouvré ?",
    ["Un jour de travail, du lundi au vendredi, hors jours fériés", "Tous les jours de la semaine", "Un jour de la semaine, du lundi au samedi, jours fériés compris", "Un jour où l'entreprise est fermée"],
    "Un jour ouvré est un jour de travail, du lundi au vendredi (hors jours fériés). Dans un planning, on ne compte pas le samedi ni le dimanche.",
    "D6 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.1.5", "2.1-A", "Tâche critique",
    "Qu'est-ce qu'une tâche critique ?",
    ["Une tâche sans marge : son retard retarde toute la commande", "La tâche la plus longue du planning, celle qui coûte le plus cher", "La première tâche du planning", "Une tâche qu'on peut supprimer"],
    "Une tâche critique n'a pas de marge : tout retard sur elle retarde la date de fin.",
    "D6 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.1.5", "2.1-A", "Marge",
    "Qu'est-ce que la marge d'une tâche ?",
    ["Le nombre de jours de retard possibles sans changer la date de fin", "La durée de la tâche", "Le bénéfice réalisé sur la commande", "Le temps de pause prévu pour les salariés entre deux tâches du planning"],
    "La marge, ce sont les jours de retard possibles sans changer la date de fin.",
    "D6 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.1.5", "2.1-A", "Tâches antérieures",
    "La tâche D (peinture) a deux tâches antérieures : B et C. Quand peut-elle commencer ?",
    ["Quand B et C sont toutes les deux finies", "Dès que B ou C est finie", "Le même jour que B", "Au début du planning"],
    "S'il y a deux tâches antérieures, on attend la dernière : une tâche commence quand toutes ses tâches antérieures sont finies.",
    "D6 · Fiche élève, partie 2 « La méthode » et partie 4 « Les pièges »");
  q("2.1.5", "2.1-A", "Calcul de la marge",
    "Dans le planning du TR-30, la tâche B finit le mardi 2 février et la tâche D (qui attend B) commence le lundi 8 février. Quelle est la marge de B ?",
    ["3 jours", "5 jours", "2 jours", "0 jour"],
    "Entre la fin de B (mardi 2) et le début de D (lundi 8), il y a 3 jours ouvrés : mercredi 3, jeudi 4 et vendredi 5. B a 3 jours de marge.",
    "D6 · Fiche élève, partie 2 « Exemple résolu »");

  // =====================================================================
  // ACTIVITÉ 2.1 · SÉRIE B (25 questions)
  // =====================================================================

  // 2.1.1 · D1
  q("2.1.1", "2.1-B", "Écart d'inventaire",
    "La fiche de stock indique 550 articles. À l'inventaire, on en compte 545. Quel est l'écart ?",
    ["5 articles manquants", "5 articles en trop", "1 095 articles", "Aucun écart"],
    "Écart d'inventaire = différence entre le stock de la fiche et le stock compté : 550 − 545 = 5 articles manquants.",
    "D1 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.1", "2.1-B", "Écart d'inventaire",
    "À l'inventaire, tu constates un écart avec la fiche de stock. Que fais-tu ?",
    ["Je cherche la cause, j'informe mon responsable et je corrige la fiche", "Je corrige la fiche tout de suite, sans chercher la cause ni prévenir personne", "Je ne fais rien, c'est normal", "Je commande la quantité manquante"],
    "S'il y a un écart, on cherche la cause (casse, vol, erreur de saisie), on informe son responsable et on corrige la fiche.",
    "D1 · Fiche élève, partie 4 « La méthode », étape 5");
  q("2.1.1", "2.1-B", "Surstockage",
    "Quel est un risque du surstockage ?",
    ["Des coûts de stockage et de l'argent bloqué", "Des ventes perdues", "L'arrêt de la production", "Un écart d'inventaire"],
    "Le surstockage, c'est trop de stock : coûts de stockage, argent bloqué, risque d'abîmer les articles.",
    "D1 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.1", "2.1-B", "Rupture de stock",
    "Quelle est la conséquence d'une rupture de stock ?",
    ["Des ventes perdues ou une production arrêtée", "Trop d'argent immobilisé", "Des frais de stockage plus élevés que prévu dans l'année", "Un stock maximum dépassé"],
    "Une rupture de stock, c'est quand il n'y a plus d'articles disponibles : ventes perdues, production arrêtée.",
    "D1 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.1", "2.1-B", "Fiche de stock",
    "Stock au 1er janvier : 500. Le 5 janvier, 180 articles sortent. Le stock d'alerte est de 320. Que fais-tu ?",
    ["Le stock est de 320 : je commande, le stock d'alerte est atteint", "Le stock est de 680 : je ne commande pas", "Le stock est de 320 : j'attends qu'il passe sous le stock d'alerte", "Le stock est de 180 : je commande"],
    "500 − 180 = 320 : le stock d'alerte est atteint, on passe commande le jour même.",
    "D1 · Fiche élève, partie 4 « La méthode : tenir une fiche de stock »");

  // 2.1.2 · D3
  q("2.1.2", "2.1-B", "Compte de TVA déductible",
    "Sur quel compte enregistre-t-on la TVA d'une facture d'achat de marchandises ?",
    ["44566 TVA déductible sur ABS", "44571 TVA collectée", "607 Achats de marchandises", "401 Fournisseurs"],
    "La TVA payée au fournisseur est récupérable : 44566 TVA déductible sur autres biens et services, au débit.",
    "D3 · Fiche élève, partie 3 « L'enregistrement d'une facture d'achat »");
  q("2.1.2", "2.1-B", "Compte fournisseur",
    "Lors de l'enregistrement d'une facture d'achat, le compte 401 Fournisseur est…",
    ["au crédit, pour le net à payer TTC", "au débit, pour le net commercial", "au débit, pour le net à payer TTC", "au crédit, pour la TVA"],
    "On doit de l'argent au fournisseur : le compte 401 est au crédit pour le net à payer TTC.",
    "D3 · Fiche élève, partie 3 et partie 5 « Les pièges »");
  q("2.1.2", "2.1-B", "Frais de port",
    "Sur quel compte enregistre-t-on les frais de port d'une facture d'achat ?",
    ["6241 Transports sur achats", "607 Achats de marchandises", "627 Services bancaires", "44566 TVA déductible"],
    "Les frais de port vont au compte 6241 Transports sur achats, au débit.",
    "D3 · Fiche élève, partie 3 « L'enregistrement d'une facture d'achat »");
  q("2.1.2", "2.1-B", "Enregistrer un avoir",
    "Comment s'enregistre un avoir reçu d'un fournisseur ?",
    ["À l'envers d'une facture : le compte 401 au débit", "Comme une facture d'achat : le compte 401 au crédit", "Uniquement au compte 607", "On ne l'enregistre pas"],
    "Un avoir s'enregistre à l'envers d'une facture : le compte fournisseur 401 passe au débit.",
    "D3 · Fiche élève, partie 3");
  q("2.1.2", "2.1-B", "Rapprochement facture / bon de réception",
    "La facture indique 600 porteurs. Le bon de réception indique 590 acceptés et 10 cassés refusés. Que conclus-tu ?",
    ["La facture n'est pas conforme : 10 porteurs refusés sont facturés", "La facture est conforme : 600 porteurs ont bien été commandés et livrés", "Il faut payer 600 porteurs", "Il faut comparer avec le bon de livraison"],
    "On compare la quantité facturée avec la quantité acceptée au bon de réception : 600 facturés pour 590 acceptés, la facture n'est pas conforme. On réclame un avoir.",
    "D3 · Fiche élève, partie 2 (bon de réception, rapprochement) et partie 4 « La méthode »");

  // 2.1.3 · D4
  q("2.1.3", "2.1-B", "Journal des mises à jour",
    "Que note-t-on dans le journal des mises à jour ?",
    ["La date, le code, le champ, l'ancienne et la nouvelle valeur, la source", "Seulement la nouvelle valeur", "Le nom et le mot de passe de la personne qui modifie, avec la nouvelle valeur", "Le montant des factures du fournisseur"],
    "Chaque changement laisse une trace : date, code, champ, ancienne valeur, nouvelle valeur, source.",
    "D4 · Fiche élève, partie 4 « La méthode », étape 4");
  q("2.1.3", "2.1-B", "Fraude au changement de RIB",
    "Tu reçois un courriel urgent qui demande de changer le RIB d'un fournisseur. Que fais-tu ?",
    ["J'appelle le fournisseur au numéro déjà connu et je préviens ma responsable", "Je modifie le RIB tout de suite, c'est urgent", "Je réponds au courriel pour demander une confirmation, puis je modifie le RIB", "Je supprime la fiche du fournisseur"],
    "Un doute (changement de RIB, message urgent, expéditeur inconnu) : on ne modifie rien, on appelle au numéro déjà connu et on prévient sa responsable.",
    "D4 · Fiche élève, partie 4 « La méthode », étape 5");
  q("2.1.3", "2.1-B", "Archiver",
    "Un fournisseur ne travaille plus avec l'entreprise, mais il a un historique de factures. Que fais-tu de sa fiche ?",
    ["Je l'archive", "Je l'efface", "Je la laisse active sans rien changer", "Je la recopie sous un nouveau code"],
    "On n'efface pas un fournisseur qui a un historique de factures : on l'archive, c'est-à-dire qu'on le rend inactif sans l'effacer.",
    "D4 · Fiche élève, partie 2 et partie 5 « Les règles de sécurité »");
  q("2.1.3", "2.1-B", "Donnée personnelle",
    "Le nom et le téléphone d'un contact chez un fournisseur sont…",
    ["des données personnelles, protégées par le RGPD", "des informations publiques sans protection", "des données de santé", "des informations à afficher dans l'atelier"],
    "Une donnée personnelle est une information sur une personne identifiable : on ne garde que celles qui sont nécessaires, exactes et à jour.",
    "D4 · Fiche élève, partie 2 et partie 5 « Les règles de sécurité et le RGPD »");
  q("2.1.3", "2.1-B", "Sécurité de la base",
    "Quelle règle de sécurité s'applique à la base de données ?",
    ["Seules les personnes autorisées la modifient, avec leur propre mot de passe", "Tout le personnel peut la modifier librement", "On partage le mot de passe avec l'équipe pour gagner du temps en cas d'absence", "On ne la sauvegarde jamais"],
    "Seules les personnes autorisées modifient la base ; on ne partage pas son mot de passe ; la base est sauvegardée régulièrement.",
    "D4 · Fiche élève, partie 5 « Les règles de sécurité et le RGPD »");

  // 2.1.4 · D5
  q("2.1.4", "2.1-B", "DUERP",
    "Que signifie DUERP ?",
    ["Document unique d'évaluation des risques professionnels", "Déclaration unique des entreprises responsables de production", "Dossier unique d'enregistrement des produits", "Document d'utilisation des équipements de protection"],
    "Le DUERP est le document unique d'évaluation des risques professionnels, obligatoire dès le premier salarié.",
    "D5 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.4", "2.1-B", "EPI",
    "Lequel de ces exemples est un EPI ?",
    ["Un casque antibruit", "Une fiche de données de sécurité", "Le marquage CE", "Le numéro de lot"],
    "Les EPI sont les équipements de protection individuelle : lunettes, casque antibruit, masque.",
    "D5 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.4", "2.1-B", "FDS",
    "Qu'est-ce qu'une FDS ?",
    ["La fiche de données de sécurité d'un produit dangereux", "La facture du fournisseur de sécurité", "La fiche de déclaration de stock", "Le formulaire de déclaration des produits soumis à la TVA"],
    "La FDS est la fiche de données de sécurité d'un produit dangereux, par exemple les vernis.",
    "D5 · Fiche élève, partie 2 « Le vocabulaire »");
  q("2.1.4", "2.1-B", "Filière REP",
    "Dans une filière REP (responsabilité élargie du producteur)…",
    ["le fabricant finance le recyclage de ses produits", "le client paie le recyclage au moment de jeter le produit", "l'État recycle gratuitement les produits", "le distributeur reprend les produits invendus"],
    "Dans une filière REP, le fabricant finance le recyclage : il adhère à un éco-organisme et lui verse une éco-contribution pour chaque produit mis sur le marché.",
    "D5 · Fiche élève, partie 2 et partie 3 « L'environnement »");
  q("2.1.4", "2.1-B", "Vérifier une étiquette",
    "Sur l'étiquette d'un jouet, le numéro de lot est absent. Que fais-tu ?",
    ["Je ne valide pas l'étiquette et je préviens ma responsable", "Je valide l'étiquette : le numéro de lot n'est pas obligatoire", "J'ajoute moi-même un numéro au hasard", "Je retire le marquage CE"],
    "S'il manque quelque chose sur l'étiquette, on ne la valide pas et on prévient sa responsable.",
    "D5 · Fiche élève, partie 4 « Vérifier une étiquette de jouet », étape 5");

  // 2.1.5 · D6
  q("2.1.5", "2.1-B", "Aléa et marge",
    "Une tâche prend 2 jours de retard. Sa marge est de 3 jours. Que se passe-t-il pour la date de fin ?",
    ["Elle ne change pas", "Elle recule de 2 jours", "Elle recule de 3 jours", "Elle avance de 1 jour"],
    "On compare le retard à la marge : retard ≤ marge → la date de fin ne change pas.",
    "D6 · Fiche élève, partie 3 « Actualiser et diffuser le planning », étape 2");
  q("2.1.5", "2.1-B", "Donnée de santé sur un planning",
    "Théo est en arrêt maladie. Que faut-il écrire sur le planning partagé ?",
    ["« Absent »", "« Malade »", "« Arrêt maladie »", "Le motif précis de l'arrêt"],
    "On écrit « absent » : un arrêt maladie est une donnée de santé, protégée par le RGPD.",
    "D6 · Fiche élève, partie 4 « Les pièges à éviter »");
  q("2.1.5", "2.1-B", "Durée maximale de travail",
    "Pour rattraper un retard, peut-on faire travailler un salarié 11 heures dans une journée ?",
    ["Non : la durée maximale est de 10 heures de travail par jour", "Oui, si c'est urgent", "Oui, si le salarié est d'accord", "Non : la durée maximale est de 8 heures par jour"],
    "La solution proposée doit être possible et légale : la durée maximale de travail est de 10 heures par jour.",
    "D6 · Fiche élève, partie 4 « Les pièges à éviter »");
  q("2.1.5", "2.1-B", "Diffuser un planning",
    "Que doit-on indiquer sur un planning actualisé avant de le diffuser ?",
    ["La date et le numéro de version", "Le nom de la personne qui l'a imprimé", "Les motifs des absences", "Rien de plus que l'ancien planning"],
    "On écrit par exemple « Version 2 du 1er février 2027 » : chacun sait quelle version est la bonne.",
    "D6 · Fiche élève, partie 3 étape 4 et partie 4 « Les pièges »");
  q("2.1.5", "2.1-B", "Compter en jours ouvrés",
    "Une tâche se termine le vendredi 5 février. La tâche suivante commence…",
    ["le lundi 8 février", "le samedi 6 février", "le dimanche 7 février", "le mardi 9 février"],
    "On compte en jours ouvrés, du lundi au vendredi : après le vendredi 5, le jour suivant est le lundi 8 février.",
    "D6 · Fiche élève, partie 1 « Le vocabulaire » (jour ouvré)");

  // =====================================================================
  // ACTIVITÉ 2.2 · SÉRIE A (40 questions)
  // =====================================================================

  // 2.2.1 · D7
  q("2.2.1", "2.2-A", "Réciprocité",
    "Ludix reçoit un virement d'un client. Où apparaît-il ?",
    ["Au débit du compte 512 chez Ludix, au crédit sur le relevé de la banque", "Au crédit du compte 512 et au crédit du relevé", "Au débit du compte 512 et au débit du relevé", "Au crédit du compte 512 chez Ludix, au débit sur le relevé de la banque"],
    "Réciprocité : les deux documents sont tenus en sens inverse. Un encaissement est au débit chez Ludix (512) et au crédit sur le relevé.",
    "D7 · Fiche élève, partie 2 « La réciprocité »");
  q("2.2.1", "2.2-A", "Opération non pointée",
    "Où place-t-on une opération non pointée dans l'état de rapprochement ?",
    ["Du côté où elle manque", "Du côté où elle figure déjà", "Des deux côtés", "Nulle part : on l'ignore"],
    "Chaque opération non pointée se place du côté où elle manque.",
    "D7 · Fiche élève, partie 3 « La méthode », étape 3, et partie 5 « Les pièges »");
  q("2.2.1", "2.2-A", "Chèque non encaissé",
    "Le chèque n° 4522, émis par Ludix, n'apparaît pas encore sur le relevé. Faut-il l'enregistrer chez Ludix ?",
    ["Non : il est déjà enregistré, on le surveille sur le relevé suivant", "Oui : on l'enregistre une deuxième fois, quand il arrive sur le relevé", "Oui : on l'annule dans le compte 512", "Non : on le supprime du compte 512"],
    "Un chèque pas encore encaissé est déjà dans le 512 de Ludix : on ne fait rien, on le surveille sur le relevé suivant.",
    "D7 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.2.1", "2.2-A", "Frais bancaires",
    "Des frais de tenue de compte apparaissent sur le relevé, mais pas chez Ludix. Quelle écriture passe-t-on ?",
    ["627 au débit, 512 au crédit", "512 au débit, 627 au crédit", "411 au débit, 512 au crédit", "On ne passe aucune écriture"],
    "Les frais bancaires s'enregistrent chez Ludix : 627 Services bancaires au débit, 512 Banque au crédit.",
    "D7 · Fiche élève, partie 4 « L'exemple résolu » et partie 5 « Les pièges »");
  q("2.2.1", "2.2-A", "Soldes rectifiés",
    "Après l'état de rapprochement, les deux soldes rectifiés sont différents. Que fais-tu ?",
    ["Je cherche l'erreur : pointage, montants, calculs", "J'arrange les chiffres pour qu'ils soient égaux", "Je garde le solde de la banque", "Je garde le solde de Ludix"],
    "Les deux soldes rectifiés doivent être égaux. S'ils diffèrent, on cherche l'erreur (pointage, chiffres inversés, calculs) : on n'arrange pas les chiffres.",
    "D7 · Fiche élève, partie 5 « Les pièges à éviter »");

  // 2.2.2 · D8
  q("2.2.2", "2.2-A", "Calcul d'une échéance",
    "Une facture est datée du 27 janvier, payable à 30 jours date de facture. Quelle est l'échéance ?",
    ["Le 26 février", "Le 27 février", "Le 28 février", "Le 25 février"],
    "Il reste 4 jours en janvier (28 au 31). 30 − 4 = 26 : échéance le 26 février.",
    "D8 · Fiche élève, partie 3 « Calculer une échéance »");
  q("2.2.2", "2.2-A", "Bon à payer",
    "Qu'est-ce que le bon à payer (BAP) ?",
    ["L'accord écrit du responsable, après contrôle de la facture", "Le chèque envoyé au fournisseur", "La facture du fournisseur", "Le relevé de la banque qui prouve que la facture est bien payée"],
    "Le BAP est l'accord écrit du responsable après contrôle de la facture. Sans BAP, on bloque la facture et on prévient Mme Morel.",
    "D8 · Fiche élève, partie 1 et partie 6 « Les pièges »");
  q("2.2.2", "2.2-A", "Payer à l'échéance",
    "Quand faut-il payer une facture fournisseur ?",
    ["À l'échéance : ni avant, ni après", "Dès réception, pour être tranquille", "Quand le fournisseur relance", "En fin d'année"],
    "On paie à l'échéance : payer avant fait sortir l'argent trop tôt, payer après coûte des pénalités.",
    "D8 · Fiche élève, partie 2 « La procédure » et partie 6 « Les pièges »");
  q("2.2.2", "2.2-A", "Enregistrer un règlement",
    "Ludix paie une facture fournisseur par virement. Quelle écriture ?",
    ["401 Fournisseurs au débit, 512 Banque au crédit", "512 Banque au débit, 401 Fournisseurs au crédit", "607 Achats au débit, 512 Banque au crédit", "401 Fournisseurs au débit, 607 Achats au crédit"],
    "Le règlement solde la dette : 401 au débit, 512 au crédit.",
    "D8 · Fiche élève, partie 2 étape 5 et partie 5 « L'exemple résolu »");
  q("2.2.2", "2.2-A", "Délai de paiement légal",
    "Entre professionnels, quel est le délai de paiement maximum convenu ?",
    ["60 jours après la date de la facture", "30 jours après la date de la facture", "90 jours après la livraison", "Il n'y a pas de maximum"],
    "Le délai convenu entre professionnels est au maximum de 60 jours après la date de la facture. Sans accord, c'est 30 jours après la livraison.",
    "D8 · Fiche élève, partie 4 « Ce que dit la loi »");

  // 2.2.3 · D9
  q("2.2.3", "2.2-A", "Débit et crédit de la trésorerie",
    "Lors d'un encaissement, le compte de trésorerie (512 ou 530) est…",
    ["au débit", "au crédit", "au débit et au crédit", "ni au débit ni au crédit"],
    "Ludix reçoit de l'argent : la trésorerie augmente, elle est au débit. Pour un décaissement, elle est au crédit.",
    "D9 · Fiche élève, partie 2 « La règle du débit et du crédit »");
  q("2.2.3", "2.2-A", "Subvention",
    "Ludix reçoit une subvention de 2 000 € de la Région. Quel compte crédite-t-on ?",
    ["741 Subventions d'exploitation", "701 Ventes de produits finis", "411 Clients", "401 Fournisseurs"],
    "Une subvention est une aide d'un organisme public, pas une vente : compte 741 Subventions d'exploitation.",
    "D9 · Fiche élève, partie 5 « L'exemple résolu » et partie 6 « Les pièges »");
  q("2.2.3", "2.2-A", "Journaux",
    "Dans le PGI, dans quel journal saisit-on un paiement en espèces ?",
    ["Le journal de caisse (CA)", "Le journal de banque (BQ)", "Le journal des achats", "Le journal des ventes"],
    "Les opérations en espèces vont dans le journal de caisse (CA) ; celles en banque dans le journal de banque (BQ).",
    "D9 · Fiche élève, partie 1 « Le vocabulaire » et partie 3 « La méthode »");
  q("2.2.3", "2.2-A", "Pièce justificative",
    "On te demande de saisir une opération, mais tu n'as aucune pièce justificative. Que fais-tu ?",
    ["Je demande la pièce : pas d'écriture sans pièce justificative", "Je saisis l'opération de mémoire", "J'invente un numéro de pièce", "Je la saisis tout de suite et je chercherai la pièce en fin de mois"],
    "Toute écriture part d'une pièce justificative (avis de virement, ticket de caisse…).",
    "D9 · Fiche élève, partie 3 étape 1 et partie 6 « Les pièges »");
  q("2.2.3", "2.2-A", "Plafond des espèces",
    "Un client professionnel veut payer 1 200 € en espèces. Que fais-tu ?",
    ["Je refuse et je propose un virement ou un chèque", "J'accepte, l'argent est bienvenu", "J'accepte, si le client signe un reçu avec son nom et la date", "J'accepte 1 200 € en deux tickets"],
    "Quand un professionnel paie ou est payé, c'est 1 000 € au maximum en espèces.",
    "D9 · Fiche élève, partie 4 « Trois règles » et partie 6 « Les pièges »");

  // 2.2.4 · D10
  q("2.2.4", "2.2-A", "Du TTC au HT",
    "Un montant est de 1 548 € TTC, avec une TVA à 20 %. Quel est le montant HT ?",
    ["1 290 €", "1 238,40 €", "1 857,60 €", "1 528 €"],
    "HT = TTC ÷ 1,20 = 1 548 ÷ 1,20 = 1 290 €. La TVA = 1 548 − 1 290 = 258 €. Piège : on ne multiplie pas le TTC par 20 %.",
    "D10 · Fiche élève, partie 2 « Les calculs » et partie 6 « Les pièges »");
  q("2.2.4", "2.2-A", "TVA nette due",
    "TVA collectée : 17 538 €. Total de la TVA déductible (lignes 19 + 20 + 22) : 9 300 €. Résultat ?",
    ["TVA nette due de 8 238 €", "Crédit de TVA de 8 238 €", "TVA nette due de 26 838 €", "TVA nette due de 17 538 €"],
    "TVA nette due = TVA collectée − TVA déductible = 17 538 − 9 300 = 8 238 € (ligne 16 − ligne 23).",
    "D10 · Fiche élève, partie 4 « La CA3 de février 2027 »");
  q("2.2.4", "2.2-A", "Crédit de TVA",
    "La TVA déductible du mois est plus élevée que la TVA collectée. Que se passe-t-il ?",
    ["Crédit de TVA : rien à payer, il se reporte sur la déclaration suivante", "L'entreprise doit payer la différence à l'État avec la déclaration suivante", "L'entreprise ne dépose pas de déclaration", "La TVA déductible est perdue"],
    "Un résultat négatif n'est pas « à payer » : c'est un crédit de TVA, reporté en ligne 22 de la déclaration suivante.",
    "D10 · Fiche élève, partie 1 et partie 6 « Les pièges »");
  q("2.2.4", "2.2-A", "TVA sur immobilisations",
    "Ludix achète une machine pour l'atelier. Sur quelle ligne de la CA3 va sa TVA déductible ?",
    ["Ligne 19 : TVA déductible sur immobilisations", "Ligne 20 : TVA déductible sur autres biens et services", "Ligne 16 : TVA collectée", "Ligne 22 : report du crédit"],
    "Machines et ordinateurs sont des immobilisations : leur TVA va en ligne 19, pas en ligne 20.",
    "D10 · Fiche élève, partie 3 « La méthode » et partie 6 « Les pièges »");
  q("2.2.4", "2.2-A", "TVA non déductible",
    "Ludix achète une voiture de tourisme pour son commercial. Que fait-on de la TVA ?",
    ["Elle n'est pas déductible : elle n'entre pas dans la déclaration", "On la met en ligne 19", "On la met en ligne 20, avec la TVA déductible sur les biens et services", "On la met en TVA collectée"],
    "La TVA d'un véhicule de tourisme n'est pas déductible : elle n'entre nulle part dans la CA3.",
    "D10 · Fiche élève, partie 4 et partie 5 « Les règles à connaître »");

  // 2.2.5 · D12
  q("2.2.5", "2.2-A", "Montants TTC",
    "Dans un budget de trésorerie, quels montants utilise-t-on ?",
    ["Les montants TTC : ce qui est vraiment payé", "Les montants HT", "Les montants TTC, mais sans les frais de port payés", "Les montants du compte de résultat"],
    "Le budget de trésorerie prend les montants TTC, c'est-à-dire l'argent qui entre ou sort vraiment.",
    "D12 · Fiche élève, partie 1 et partie 4 « Les règles à connaître »");
  q("2.2.5", "2.2-A", "Charge non décaissée",
    "Doit-on inscrire la dotation aux amortissements dans le budget de trésorerie ?",
    ["Non : c'est une charge non décaissée, aucun argent ne sort", "Oui, chaque mois", "Oui : c'est une charge de l'entreprise, à payer en fin d'année", "Oui, mais en encaissement"],
    "L'amortissement est une charge, mais aucun argent ne sort : il ne va pas dans le budget de trésorerie.",
    "D12 · Fiche élève, partie 1 et partie 5 « Les pièges »");
  q("2.2.5", "2.2-A", "Trésorerie de fin de mois",
    "Comment calcule-t-on la trésorerie de fin de mois ?",
    ["Trésorerie de début de mois + encaissements − décaissements", "Encaissements − décaissements seulement", "Trésorerie de début de mois − encaissements + décaissements", "Chiffre d'affaires − charges"],
    "Fin de mois = début + encaissements − décaissements. Elle devient la trésorerie de début du mois suivant.",
    "D12 · Fiche élève, partie 2 « La méthode »");
  q("2.2.5", "2.2-A", "Encaissements clients",
    "Les clients paient 40 % le mois de la vente et 60 % le mois suivant. Ventes de mars : 102 000 € ; ventes d'avril : 96 000 €. Encaissements d'avril ?",
    ["99 600 €", "96 000 €", "102 000 €", "79 200 €"],
    "Avril : 60 % des ventes de mars (102 000 × 60 % = 61 200) + 40 % des ventes d'avril (96 000 × 40 % = 38 400) = 99 600 €.",
    "D12 · Fiche élève, partie 3 « L'exemple résolu »");
  q("2.2.5", "2.2-A", "Trésorerie de fin de mois",
    "Trésorerie début mai : 26 800 €. Encaissements de mai : 93 600 €. Décaissements de mai : 122 000 €. Trésorerie fin mai ?",
    ["−1 600 €", "1 600 €", "−28 400 €", "55 200 €"],
    "26 800 + 93 600 − 122 000 = −1 600 € : la trésorerie devient négative en mai.",
    "D12 · Fiche élève, partie 3 « L'exemple résolu »");

  // 2.2.6 · D13
  q("2.2.6", "2.2-A", "Fonds de roulement",
    "Ressources stables : 168 200 €. Actif immobilisé : 87 000 €. Quel est le fonds de roulement ?",
    ["81 200 €", "255 200 €", "66 000 €", "15 200 €"],
    "FR = ressources stables − actif immobilisé = 168 200 − 87 000 = 81 200 €.",
    "D13 · Fiche élève, partie 3 « L'exemple résolu »");
  q("2.2.6", "2.2-A", "Besoin en fonds de roulement",
    "Stocks + créances : 142 000 €. Dettes d'exploitation : 76 000 €. Quel est le BFR ?",
    ["66 000 €", "218 000 €", "81 200 €", "76 000 €"],
    "BFR = (stocks + créances) − dettes d'exploitation = 142 000 − 76 000 = 66 000 €.",
    "D13 · Fiche élève, partie 3 « L'exemple résolu »");
  q("2.2.6", "2.2-A", "Trésorerie nette",
    "FR = 81 200 € et BFR = 66 000 €. Quelle est la trésorerie nette ?",
    ["15 200 €", "147 200 €", "−15 200 €", "66 000 €"],
    "Trésorerie nette = FR − BFR = 81 200 − 66 000 = 15 200 €. On vérifie avec disponibilités − découvert.",
    "D13 · Fiche élève, partie 3 et partie 4 « Les formules »");
  q("2.2.6", "2.2-A", "Découvert",
    "Le découvert bancaire (concours bancaires courants), c'est…",
    ["une dette de trésorerie, pas une ressource stable", "une ressource stable", "un actif immobilisé", "une créance client"],
    "Le découvert est une dette de trésorerie : on ne le compte pas dans les ressources stables.",
    "D13 · Fiche élève, partie 1 et partie 5 « Les pièges »");
  q("2.2.6", "2.2-A", "Règle d'or",
    "Selon la règle d'or, comment finance-t-on un investissement durable ?",
    ["Par une ressource durable", "Par un découvert bancaire", "Par la trésorerie du mois", "Par les crédits fournisseurs"],
    "Règle d'or : un investissement durable se finance par une ressource durable. Exemple : la machine de 24 000 € financée par emprunt laisse le FR à 81 200 €.",
    "D13 · Fiche élève, partie 2 et partie 3");

  // Ajoutées le 26/12/2026 : chaque dossier du livre a ses 5 questions dans chaque série
  q("2.2.4", "2.2-A", "Régime simplifié",
    "Ludix Éveil a un chiffre d'affaires HT de 190 000 € et moins de 15 000 € de TVA par an. Quel est son régime de TVA ?",
    ["Le réel simplifié", "Le réel normal", "Aucun : elle ne déclare pas la TVA", "Le réel normal un mois sur deux"],
    "Régime simplifié : chiffre d'affaires HT de ventes entre 85 000 € et 840 000 €, et moins de 15 000 € de TVA par an.",
    "D11 · Fiche élève, partie 4 « Les règles à connaître »");
  q("2.2.4", "2.2-A", "CA12",
    "Au régime simplifié, qu'est-ce que la CA12 ?",
    ["La déclaration annuelle de TVA", "L'acompte de TVA de décembre", "La déclaration mensuelle de TVA", "Le compte des acomptes de TVA"],
    "CA12 : déclaration annuelle de TVA du régime simplifié, faite en ligne. Elle compare la TVA due de l'année et les acomptes versés.",
    "D11 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.2.4", "2.2-A", "Acompte de juillet",
    "La TVA nette due de 2025 était de 10 000 €. Quel est l'acompte de juillet 2026 ?",
    ["5 500 €", "4 000 €", "5 000 €", "10 000 €"],
    "Juillet : 55 % de la TVA nette due l'année précédente = 10 000 × 55 % = 5 500 €.",
    "D11 · Dossier élève, ticket de sortie");
  q("2.2.4", "2.2-A", "Dispense d'acomptes",
    "Une entreprise au régime simplifié avait 800 € de TVA due l'an dernier. Quels acomptes paie-t-elle ?",
    ["Aucun : elle est dispensée et paie tout avec la CA12", "Un seul, de 800 €, en juillet", "Deux : 440 € en juillet et 320 € en décembre", "Deux acomptes de 400 €"],
    "Pas d'acompte si la TVA due l'année précédente est inférieure à 1 000 € : l'entreprise paie tout avec la CA12.",
    "D11 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.2.4", "2.2-A", "Enregistrer un acompte",
    "Sur quel compte enregistre-t-on un acompte de TVA payé par la banque ?",
    ["44581, au débit", "44551, au débit", "44571, au crédit", "44581, au crédit"],
    "Acompte : 44581 au débit, 512 Banque au crédit. Piège : l'enregistrer au compte 44551.",
    "D11 · Fiche élève, partie 2 et partie 5 « Les pièges »");
  q("2.2.6", "2.2-A", "Résultat",
    "Produits : 500 000 €. Charges : 470 000 €. Quel est le résultat ?",
    ["Un bénéfice de 30 000 €", "Une perte de 30 000 €", "Un bénéfice de 970 000 €", "Un bénéfice de 500 000 €"],
    "Résultat = produits − charges = 500 000 − 470 000 = 30 000 € : positif, c'est un bénéfice.",
    "D14 · Dossier élève, ticket de sortie");
  q("2.2.6", "2.2-A", "Résultat financier",
    "Ludix paie 1 200 € d'intérêts d'emprunt et n'a pas de produits financiers. Quel est son résultat financier ?",
    ["−1 200 €", "1 200 €", "0 €", "−2 400 €"],
    "Résultat financier = produits financiers − charges financières = 0 − 1 200 = −1 200 €.",
    "D14 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.2.6", "2.2-A", "Charge non décaissée",
    "Une dotation aux amortissements fait-elle sortir de l'argent ?",
    ["Non : elle constate une perte de valeur", "Oui : elle est payée au fournisseur du bien", "Oui : elle est versée à la banque chaque mois", "Non : elle fait entrer de l'argent"],
    "La dotation constate la perte de valeur annuelle d'un bien durable. Aucun argent ne sort : c'est une charge non décaissée.",
    "D14 · Fiche élève, partie 1 et dossier élève, ticket de sortie");
  q("2.2.6", "2.2-A", "Dotation aux provisions",
    "Un client en difficulté risque de ne pas payer 4 000 €. Que fait l'entreprise ?",
    ["Une dotation aux provisions de 4 000 €", "Une dotation aux amortissements de 4 000 €", "Un emprunt à long terme de 4 000 €", "Une baisse du chiffre d'affaires de 4 000 €"],
    "Dotation aux provisions : une perte probable, inscrite à l'avance.",
    "D14 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.2.6", "2.2-A", "Commenter",
    "Le chiffre d'affaires de Ludix augmente de 4 % et son résultat net de 25 %. Que peut-on dire ?",
    ["Ludix a mieux maîtrisé ses charges", "Ses charges ont augmenté plus vite que ses ventes", "Ludix est en perte cette année", "Ses ventes ont augmenté de 25 %"],
    "L'activité progresse un peu, le bénéfice beaucoup plus : les charges ont augmenté moins vite que les ventes.",
    "D14 · Fiche élève, partie 3 « L'exemple résolu »");

  // =====================================================================
  // ACTIVITÉ 2.2 · SÉRIE B (40 questions)
  // =====================================================================

  // 2.2.1 · D7
  q("2.2.1", "2.2-B", "Solde rectifié",
    "Côté Ludix : solde 13 414,50 €, virement reçu non enregistré 1 080,00 €, frais bancaires non enregistrés 38,40 €. Quel est le solde rectifié ?",
    ["14 456,10 €", "12 372,90 €", "14 532,90 €", "13 414,50 €"],
    "On ajoute les encaissements et on retranche les décaissements : 13 414,50 + 1 080,00 − 38,40 = 14 456,10 €.",
    "D7 · Fiche élève, partie 4 « L'exemple résolu »");
  q("2.2.1", "2.2-B", "Opération non pointée",
    "La remise de chèques R-07 figure dans le compte 512 de Ludix, mais pas encore sur le relevé. De quel côté la place-t-on ?",
    ["Du côté de la banque (relevé), en encaissement", "Du côté de Ludix, en encaissement", "Du côté de Ludix, en décaissement", "On ne la place pas"],
    "Elle manque sur le relevé : on la place du côté de la banque. C'est un encaissement, donc on l'ajoute.",
    "D7 · Fiche élève, partie 3 étape 3 et partie 4");
  q("2.2.1", "2.2-B", "Écriture de régularisation",
    "Un virement reçu du client Le Coffre à Jouets apparaît sur le relevé, mais pas chez Ludix. Quelle écriture passe-t-on chez Ludix ?",
    ["512 Banque au débit, 411 Clients au crédit", "411 Clients au débit, 512 Banque au crédit", "627 au débit, 512 au crédit", "Aucune écriture"],
    "On enregistre chez Ludix les opérations qui manquaient chez Ludix : un encaissement client, 512 au débit, 411 au crédit.",
    "D7 · Fiche élève, partie 4 (écritures du 31/01)");
  q("2.2.1", "2.2-B", "Pointage",
    "Pour pointer une opération, que faut-il vérifier ?",
    ["Le montant, mais aussi la nature et le numéro (chèque, remise, virement)", "Seulement le montant : deux opérations différentes n'ont jamais le même montant", "Seulement la date", "Seulement le libellé"],
    "Piège : pointer seulement sur le montant. Il faut aussi vérifier la nature et le numéro de l'opération.",
    "D7 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.2.1", "2.2-B", "État de rapprochement",
    "À quoi sert un état de rapprochement ?",
    ["À expliquer l'écart entre le compte 512 et le relevé de la banque", "À calculer la TVA du mois", "À prévoir les encaissements et les décaissements des mois suivants", "À payer les fournisseurs"],
    "L'état de rapprochement est le tableau qui explique l'écart entre le compte 512 et le relevé de compte.",
    "D7 · Fiche élève, partie 1 « Le vocabulaire »");

  // 2.2.2 · D8
  q("2.2.2", "2.2-B", "Pénalités de retard",
    "Que risque Ludix si elle paie un fournisseur en retard ?",
    ["Des pénalités pour chaque jour de retard et une indemnité de 40 € par facture", "Rien du tout", "Seulement une lettre de rappel : les pénalités n'existent pas entre professionnels", "La perte de la TVA déductible"],
    "En cas de retard, le fournisseur peut réclamer des pénalités de retard pour chaque jour de retard et une indemnité forfaitaire de 40 € par facture.",
    "D8 · Fiche élève, partie 4 « Ce que dit la loi »");
  q("2.2.2", "2.2-B", "Lettrage",
    "Qu'est-ce que le lettrage d'un compte fournisseur ?",
    ["Relier par une même lettre une facture, ses avoirs et son règlement", "Écrire une lettre au fournisseur", "Classer les fournisseurs par ordre alphabétique dans la base de données", "Envoyer une lettre de relance"],
    "Lettrer, c'est relier par une même lettre une facture, ses avoirs et son règlement. Exemple : lettre A pour F-2027-052, l'avoir et le virement.",
    "D8 · Fiche élève, partie 1 et partie 5");
  q("2.2.2", "2.2-B", "Facture et avoir",
    "Facture de 9 180,00 € et avoir de 147,00 € sur cette facture. Combien Ludix doit-elle payer ?",
    ["9 033,00 €", "9 180,00 €", "9 327,00 €", "147,00 €"],
    "On paie facture − avoir : 9 180,00 − 147,00 = 9 033,00 €.",
    "D8 · Fiche élève, partie 5 et partie 6 « Les pièges »");
  q("2.2.2", "2.2-B", "Justifier le solde",
    "Dans un compte 401 lettré, une ligne n'a pas de lettre. Qu'est-ce que cela signifie ?",
    ["C'est une facture qui reste à payer : elle explique le solde", "C'est une erreur à supprimer", "C'est un règlement en double", "Le fournisseur est archivé"],
    "Une ligne sans lettre est une facture qui reste à payer : c'est elle qui explique le solde du compte.",
    "D8 · Fiche élève, partie 5 « L'exemple résolu »");
  q("2.2.2", "2.2-B", "Sous-traitant",
    "Qu'est-ce qu'un sous-traitant ?",
    ["Une entreprise qui fabrique une partie du produit", "Une entreprise qui vend des biens à Ludix", "Une entreprise qui rend un service (nettoyage…)", "Un client de Ludix"],
    "Fournisseur : vend des biens ; sous-traitant : fabrique une partie du produit (Gravure Laser 94) ; prestataire : rend un service (Net'Pro Services).",
    "D8 · Fiche élève, partie 1 « Le vocabulaire »");

  // 2.2.3 · D9
  q("2.2.3", "2.2-B", "Billetage",
    "Qu'est-ce que le billetage ?",
    ["Le comptage des billets et des pièces de la caisse", "L'impression des tickets de caisse", "Le dépôt des espèces à la banque", "La saisie des ventes en espèces de la journée dans le PGI"],
    "Le billetage est le comptage des billets et des pièces ; on le compare au solde théorique de la caisse.",
    "D9 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.2.3", "2.2-B", "Écart de caisse",
    "Solde théorique de la caisse : 836,50 €. Billetage : 824,50 €. Quel est l'écart ?",
    ["−12,00 €", "+12,00 €", "−1 661,00 €", "Aucun écart"],
    "Écart de caisse = compté − théorique = 824,50 − 836,50 = −12,00 € : il manque 12 €.",
    "D9 · Fiche élève, partie 1 et partie 5 « L'exemple résolu »");
  q("2.2.3", "2.2-B", "Écart de caisse",
    "Il manque 12 € dans la caisse. Que fais-tu ?",
    ["Je cherche la pièce oubliée, puis je préviens Mme Morel", "Je comble l'écart avec mon argent, puis je préviens Mme Morel", "Je modifie le solde théorique", "Je ne dis rien"],
    "On ne comble jamais un écart avec son argent : on cherche la pièce oubliée (ici le ticket des piles), puis on prévient Mme Morel.",
    "D9 · Fiche élève, partie 5 et partie 6 « Les pièges »");
  q("2.2.3", "2.2-B", "Conservation des pièces",
    "Pendant combien de temps garde-t-on les pièces justificatives ?",
    ["10 ans", "1 an", "3 ans", "5 ans"],
    "On garde les pièces justificatives 10 ans.",
    "D9 · Fiche élève, partie 4 « Trois règles à connaître »");
  q("2.2.3", "2.2-B", "Caisse jamais créditrice",
    "Le solde de la caisse peut-il être négatif (créditeur) ?",
    ["Non : la caisse ne peut jamais être créditrice", "Oui, en cas de forte dépense", "Oui, en fin de mois", "Oui, si la banque l'autorise"],
    "La caisse ne peut pas être « dans le rouge » : on ne peut pas sortir plus d'espèces qu'il n'y en a.",
    "D9 · Fiche élève, partie 4 « Trois règles à connaître »");

  // 2.2.4 · D10 et D11
  q("2.2.4", "2.2-B", "Taux de TVA",
    "Quel est le taux de TVA sur les jouets vendus par Ludix ?",
    ["20 %", "10 %", "5,5 %", "2,1 %"],
    "Les jouets sont au taux de 20 %. Les autres taux en France : 10 %, 5,5 % (livres) et 2,1 %.",
    "D10 · Fiche élève, partie 2 « Les calculs »");
  q("2.2.4", "2.2-B", "CA3 du réel normal",
    "Au réel normal, quand Ludix dépose-t-elle sa CA3 ?",
    ["Chaque mois, en ligne, entre le 15 et le 24 du mois suivant, avec le paiement", "Une fois par an, en mai", "Chaque trimestre, par courrier", "Deux fois par an, en ligne, en juillet et en décembre, avec le paiement d'un acompte"],
    "Au réel normal, la CA3 se dépose chaque mois, en ligne, entre le 15 et le 24 du mois suivant, avec le paiement.",
    "D10 · Fiche élève, partie 5 « Les règles à connaître »");
  q("2.2.4", "2.2-B", "Report du crédit de TVA",
    "Le mois précédent, Ludix avait un crédit de TVA. Où l'inscrit-on sur la CA3 du mois ?",
    ["En ligne 22 : report du crédit de la déclaration précédente", "En ligne 16 : TVA collectée", "En ligne 19 : immobilisations", "On ne le reporte pas"],
    "Le crédit du mois précédent se reporte en ligne 22 et s'ajoute à la TVA déductible (ligne 23).",
    "D10 · Fiche élève, partie 3 étape 4 et partie 6 « Les pièges »");
  q("2.2.4", "2.2-B", "Acomptes du réel simplifié",
    "Au réel simplifié, la TVA nette due l'année précédente était de 12 000 €. Quels sont les acomptes de juillet et de décembre ?",
    ["6 600 € en juillet et 4 800 € en décembre", "6 000 € et 6 000 €", "4 800 € en juillet et 6 600 € en décembre", "1 000 € chaque mois"],
    "Acomptes : 55 % en juillet (12 000 × 55 % = 6 600 €) et 40 % en décembre (12 000 × 40 % = 4 800 €), calculés sur la TVA de l'année précédente.",
    "D11 · Fiche élève, partie 1 « Le vocabulaire » et partie 3");
  q("2.2.4", "2.2-B", "CA12 : solde ou excédent",
    "Au réel simplifié, TVA nette due de l'année : 14 297 €. Acomptes versés : 11 400 €. Que montre la CA12 ?",
    ["Un solde à payer de 2 897 €", "Un excédent de versement de 2 897 €", "Un solde à payer de 14 297 €", "Un solde à payer de 25 697 €"],
    "Solde = TVA nette due − acomptes = 14 297 − 11 400 = 2 897 €, payé avec la CA12. Si les acomptes dépassaient la TVA due, ce serait un excédent.",
    "D11 · Fiche élève, partie 3 « La CA12 de 2026 de Ludix Éveil »");

  // 2.2.5 · D12
  q("2.2.5", "2.2-B", "Trésorerie négative",
    "Le budget montre une trésorerie négative en mai à cause de l'achat d'une machine payée en une fois. Quelle solution est proposée dans le cours ?",
    ["Payer la machine en deux fois (mai et juin)", "Ne pas payer les salaires de mai", "Supprimer la TVA à décaisser", "Ne rien faire"],
    "Solution du cours : payer la machine en deux fois, en mai et en juin. La trésorerie reste positive. Un découvert autorisé est une autre solution possible.",
    "D12 · Fiche élève, partie 1 (Solutions) et partie 3");
  q("2.2.5", "2.2-B", "TVA à décaisser",
    "Dans le budget de trésorerie, quand inscrit-on la TVA à décaisser ?",
    ["Le mois suivant : la TVA du mois précédent est payée ce mois-ci (CA3)", "Le mois de la vente : la TVA se paie quand la facture est envoyée au client", "En fin d'année", "On ne l'inscrit pas"],
    "Piège : oublier la TVA à décaisser. La TVA du mois précédent est payée ce mois-ci, avec la CA3.",
    "D12 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.2.5", "2.2-B", "Le bon mois",
    "Dans un budget de trésorerie, à quel mois inscrit-on un encaissement ?",
    ["Le mois où l'argent entre vraiment", "Le mois de la facture", "Le mois de la commande", "Toujours en fin de trimestre"],
    "On note l'argent le mois où il entre ou sort, pas le mois de la facture.",
    "D12 · Fiche élève, partie 4 « Les règles à connaître »");
  q("2.2.5", "2.2-B", "Solde du mois",
    "En mai : encaissements 93 600 €, décaissements 122 000 €. Quel est le solde du mois ?",
    ["−28 400 €", "28 400 €", "215 600 €", "−1 600 €"],
    "Solde du mois = encaissements − décaissements = 93 600 − 122 000 = −28 400 €.",
    "D12 · Fiche élève, partie 1 et partie 3");
  q("2.2.5", "2.2-B", "Budget de trésorerie",
    "À quoi sert un budget de trésorerie ?",
    ["À prévoir, mois par mois, l'argent qui entre et qui sort", "À calculer le bénéfice de l'année : produits moins charges", "À enregistrer les factures d'achat", "À faire l'inventaire du stock"],
    "Le budget de trésorerie dit à l'avance si l'entreprise aura assez d'argent chaque mois.",
    "D12 · Fiche élève, partie 1 et partie 2");

  // 2.2.6 · D14
  q("2.2.6", "2.2-B", "Bilan et compte de résultat",
    "Quelle phrase est juste ?",
    ["Le compte de résultat est le film de l'année ; le bilan est une photo à une date", "Le bilan est le film de l'année ; le compte de résultat est une photo", "Le bilan et le compte de résultat donnent la même information", "Le compte de résultat montre la trésorerie"],
    "Le compte de résultat est le film de l'année (produits − charges = résultat). Le bilan est une photo du patrimoine à une date.",
    "D14 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.2.6", "2.2-B", "Dotation aux amortissements",
    "Une machine de 24 000 € est amortie sur 5 ans. Quelle est la dotation annuelle ?",
    ["4 800 €", "24 000 €", "120 000 €", "2 400 €"],
    "Dotation annuelle = valeur du bien ÷ durée = 24 000 ÷ 5 = 4 800 € par an.",
    "D14 · Fiche élève, partie 1 et partie 4 « Les formules »");
  q("2.2.6", "2.2-B", "Taux d'évolution",
    "Chiffre d'affaires : 1 000 000 € en 2025 et 1 040 000 € en 2026. Quel est le taux d'évolution ?",
    ["+4 %", "+3,85 %", "+40 %", "+0,4 %"],
    "Taux d'évolution = (N − N-1) ÷ N-1 × 100 = 40 000 ÷ 1 000 000 × 100 = +4 %. On divise par l'année de départ.",
    "D14 · Fiche élève, partie 3 et partie 5 « Les pièges »");
  q("2.2.6", "2.2-B", "Résultat net",
    "Comment obtient-on le résultat net ?",
    ["Résultat d'exploitation + résultat financier − impôt", "Chiffre d'affaires − achats", "Produits financiers − charges financières", "Résultat d'exploitation − dotations"],
    "Résultat net = résultat d'exploitation + résultat financier − impôt.",
    "D14 · Fiche élève, partie 2 et partie 4 « Les formules »");
  q("2.2.6", "2.2-B", "Résultat et trésorerie",
    "Ludix a fait un bénéfice de 26 200 €. Peut-on dire qu'elle a 26 200 € de plus en banque ?",
    ["Non : un bénéfice n'est pas de l'argent en banque", "Oui, c'est la même chose", "Oui, mais seulement en fin d'année", "Non : il faut ajouter la TVA"],
    "Résultat ≠ trésorerie : les amortissements, les provisions et les clients pas encore payés expliquent la différence.",
    "D14 · Fiche élève, partie 2 et partie 5 « Les pièges »");

  // Ajoutées le 26/12/2026 : chaque dossier du livre a ses 5 questions dans chaque série
  q("2.2.4", "2.2-B", "TVA sur une vente TTC",
    "Une vente de 2 400 € TTC à 20 % : quelle est la TVA collectée ?",
    ["400 €", "480 €", "2 000 €", "240 €"],
    "HT = 2 400 ÷ 1,20 = 2 000 € ; TVA = 2 400 − 2 000 = 400 €. Piège : multiplier le TTC par 20 %.",
    "D10 · Dossier élève, ticket de sortie");
  q("2.2.4", "2.2-B", "Écriture de liquidation",
    "La TVA nette due de février est de 8 238 €. Où l'inscrit-on dans l'écriture de liquidation ?",
    ["Au crédit du 44551 TVA à décaisser", "Au débit du 44571 TVA collectée", "Au crédit du 44566 TVA déductible", "Au débit du 512 Banque"],
    "Liquidation : 44571 au débit ; 44566, 44562 et 44567 au crédit ; la TVA nette due va au crédit du 44551 TVA à décaisser.",
    "D10 · Fiche élève, partie 4 « L'exemple résolu : la CA3 »");
  q("2.2.4", "2.2-B", "Excédent de versement",
    "Acomptes versés : 9 500 €. TVA nette due de l'année : 8 000 €. Que se passe-t-il ?",
    ["Un excédent de versement de 1 500 € : rien à payer", "Un solde à payer de 1 500 € avec la CA12", "Un solde à payer de 8 000 € avec la CA12", "Une dispense d'acomptes pour l'année en cours"],
    "9 500 − 8 000 = 1 500 € d'excédent de versement : rien à payer. Il est remboursé ou imputé sur les acomptes suivants.",
    "D11 · Dossier élève, ticket de sortie");
  q("2.2.4", "2.2-B", "Date de la CA12",
    "Quand dépose-t-on la CA12 ?",
    ["Au plus tard le 2e jour ouvré après le 1er mai de l'année suivante", "Chaque mois, en ligne, entre le 15 et le 24 du mois suivant, avec le paiement", "En juillet et en décembre, avec les acomptes", "Au plus tard le 31 décembre de l'année"],
    "CA12 en ligne, au plus tard le 2e jour ouvré après le 1er mai de l'année suivante.",
    "D11 · Fiche élève, partie 4 « Les règles à connaître »");
  q("2.2.4", "2.2-B", "Base des acomptes",
    "Sur quelle TVA calcule-t-on les acomptes de juillet et de décembre ?",
    ["La TVA due de l'année précédente", "La TVA due de l'année en cours", "La TVA collectée depuis janvier", "La TVA déductible sur immobilisations"],
    "Piège : calculer les acomptes sur la TVA de l'année en cours. On les calcule sur la TVA due de l'année précédente.",
    "D11 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.2.6", "2.2-B", "Ressources stables",
    "Capitaux propres : 140 200 €. Emprunt à long terme : 28 000 €. Quel est le total des ressources stables ?",
    ["168 200 €", "140 200 €", "112 200 €", "28 000 €"],
    "Ressources stables = capitaux propres + emprunts = 140 200 + 28 000 = 168 200 €. Piège : oublier l'emprunt.",
    "D13 · Fiche élève, partie 1 et partie 5 « Les pièges »");
  q("2.2.6", "2.2-B", "Actif immobilisé",
    "Quelle valeur des machines prend-on pour calculer le fonds de roulement ?",
    ["La valeur nette, après amortissements", "La valeur d'achat, sur la facture", "La valeur TTC, avec la TVA", "La valeur d'une machine neuve"],
    "Piège : prendre la valeur d'achat des machines. On prend la valeur nette, après amortissements.",
    "D13 · Fiche élève, partie 5 « Les pièges à éviter »");
  q("2.2.6", "2.2-B", "Trésorerie négative",
    "FR : 50 000 €. BFR : 60 000 €. Que peut-on dire ?",
    ["Trésorerie de −10 000 € : le FR ne couvre pas le BFR", "Trésorerie de 10 000 € : l'entreprise est équilibrée", "Trésorerie de 110 000 € : l'entreprise est équilibrée", "Trésorerie de −10 000 € : le FR couvre le BFR"],
    "Trésorerie = FR − BFR = 50 000 − 60 000 = −10 000 €. Le FR ne couvre pas le BFR : la banque finance le manque.",
    "D13 · Dossier élève, ticket de sortie");
  q("2.2.6", "2.2-B", "Besoin en fonds de roulement",
    "Que contient le besoin en fonds de roulement ?",
    ["Stocks + créances − dettes d'exploitation", "Stocks + créances + disponibilités", "Capitaux propres + emprunts", "Actif immobilisé − emprunts à long terme"],
    "BFR = (stocks + créances) − dettes d'exploitation. Piège : y mettre les disponibilités.",
    "D13 · Fiche élève, partie 4 « Les formules »");
  q("2.2.6", "2.2-B", "Financer un investissement",
    "Ludix paie comptant une machine de 24 000 €. Son FR était de 81 200 €. Que devient-il ?",
    ["Il baisse à 57 200 €", "Il reste à 81 200 €", "Il monte à 105 200 €", "Il tombe à 0 €"],
    "Payée comptant, la machine augmente l'actif immobilisé sans ressource stable en face : 81 200 − 24 000 = 57 200 €.",
    "D13 · Fiche élève, partie 3 « L'exemple résolu »");

  // =====================================================================
  // ACTIVITÉ 2.3 · SÉRIE A (20 questions)
  // =====================================================================

  // 2.3.1 · D15 (fiche élève, dossier élève, diaporama, fiche professeur) et référentiel
  q("2.3.1", "2.3-A", "Date limite de résiliation",
    "Comment calcule-t-on la date limite de résiliation d'un contrat ?",
    ["Échéance − préavis", "Échéance + préavis", "Date de signature + préavis", "Date du jour + 1 mois"],
    "Phrase clé du cours : « Date limite = échéance − préavis ». Après cette date, il est trop tard pour arrêter.",
    "D15 · Fiche élève, partie 2 · Fiche professeur, phrase clé 1");
  q("2.3.1", "2.3-A", "Date limite de résiliation",
    "La licence du PGI a une échéance au 30/09/2027 et un préavis de 2 mois. Quelle est la date limite pour résilier ?",
    ["Le 31/07/2027", "Le 30/11/2027", "Le 31/08/2027", "Le 30/09/2027"],
    "Les échéances sont en fin de mois : la date limite est la fin du mois situé 2 mois avant, soit le 31/07/2027.",
    "D15 · Diaporama, diapo 6 « Échéance et préavis » · Dossier élève, Doc 2");
  q("2.3.1", "2.3-A", "Reconduction tacite",
    "Nous sommes le 12 avril 2027. La date limite de résiliation du copieur était le 28/02/2027. Peut-on arrêter le contrat au 31/05/2027 ?",
    ["Non : la date limite est passée, le contrat est reconduit jusqu'au 31/05/2028", "Oui, il suffit d'envoyer un courriel", "Oui, avec une lettre recommandée envoyée avant l'échéance, donc avant le 31/05/2027", "Oui, en payant 40 € d'indemnité"],
    "Pas de résiliation à temps : le contrat continue. Le copieur est reconduit pour un an, jusqu'au 31/05/2028.",
    "D15 · Diaporama, diapo 8 · Fiche professeur, corrigé Q3");
  q("2.3.1", "2.3-A", "Reconduction tacite",
    "Qu'est-ce que la reconduction tacite ?",
    ["Sans résiliation à temps, le contrat continue tout seul", "Le contrat s'arrête automatiquement à l'échéance", "Le prestataire peut changer le prix du contrat sans prévenir", "Le contrat est renégocié chaque mois"],
    "Reconduction tacite : sans résiliation à temps, le contrat continue tout seul, comme le prévoit le contrat.",
    "D15 · Fiche élève, partie 1 · Fiche professeur, quiz D16 (Q2)");
  q("2.3.1", "2.3-A", "Coût annuel",
    "Un abonnement coûte 30 € HT par mois. Quel est son coût annuel ?",
    ["360 € HT", "30 € HT", "300 € HT", "390 € HT"],
    "Coût annuel = prix mensuel × 12 = 30 × 12 = 360 € HT. L'oubli du « × 12 » est une erreur fréquente.",
    "D15 · Fiche professeur, corrigé du ticket de sortie");
  q("2.3.1", "2.3-A", "Coût annuel du copieur",
    "Le copieur coûte 145 € HT par mois de location, plus 38 € HT de pages imprimées par mois. Quel est son coût annuel ?",
    ["2 196 € HT", "1 740 € HT", "183 € HT", "2 635,20 € HT"],
    "(145 + 38) × 12 = 183 × 12 = 2 196 € HT.",
    "D15 · Fiche professeur, corrigé Q2 et carte B2 du jeu");
  q("2.3.1", "2.3-A", "Activités support",
    "Que sont les activités support ?",
    ["Les tâches qui permettent à l'entreprise de bien fonctionner", "Les ventes aux clients", "Les tâches de fabrication des jouets, de la découpe à l'emballage", "Le recrutement du personnel"],
    "Les activités support permettent à l'entreprise de bien fonctionner (copieur, PGI, extincteurs…). Sans elles, Ludix s'arrête.",
    "D15 · Fiche élève, partie 1 · Diaporama, diapo 5");
  q("2.3.1", "2.3-A", "Préavis",
    "Qu'est-ce que le préavis d'un contrat ?",
    ["Le délai pour prévenir le prestataire avant l'échéance", "La date de fin de la période du contrat", "Le prix à payer pour résilier", "La durée totale du contrat, de la signature à la date d'échéance"],
    "Le préavis est le délai pour prévenir le prestataire avant l'échéance (3 mois pour le copieur, par exemple).",
    "D15 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.3.1", "2.3-A", "Agenda partagé",
    "Pourquoi programmer les alertes dans l'agenda partagé plutôt que dans le carnet de Mme Morel ?",
    ["Toute l'équipe voit les dates : rien n'est oublié pendant une absence", "C'est obligatoire par la loi", "Le carnet coûte plus cher", "L'agenda partagé résilie le contrat automatiquement à la bonne date, sans lettre"],
    "L'agenda partagé est visible par toute l'équipe : si une personne est absente, la date n'est pas oubliée.",
    "D15 · Diaporama, diapo 13 · Fiche professeur, corrigé Q6");
  q("2.3.1", "2.3-A", "Indicateurs du référentiel",
    "Selon le référentiel, sur quoi est évalué le suivi des petites fournitures et consommables ?",
    ["L'optimisation du stock", "La qualité de l'accueil client", "L'exactitude de la déclaration de TVA", "Le respect du planning de production"],
    "Pour la compétence 2.3.1, l'indicateur « Petites fournitures et consommables » est l'optimisation du stock.",
    "Référentiel Bac Pro AGOrA, page 3, compétence 2.3.1");

  // 2.3.2 · D16
  q("2.3.2", "2.3-A", "Note de service",
    "Qu'est-ce qu'une note de service ?",
    ["Un écrit de la direction qui donne une consigne à appliquer", "Un écrit qui informe, sans consigne", "Un courriel personnel entre collègues", "Le compte rendu d'une réunion, envoyé à tous les participants"],
    "Phrase clé : « Une note de service donne une consigne ; une note d'information informe. » Elle est datée, numérotée et signée par la direction.",
    "D16 · Fiche élève, parties 1 et 4 · Fiche professeur, phrase clé 2");
  q("2.3.2", "2.3-A", "Note d'information",
    "Pour annoncer le nouveau contrat de maintenance Sérénité, sans donner de consigne, quel écrit choisir ?",
    ["Une note d'information", "Une note de service", "Un avoir", "Une lettre de résiliation"],
    "Une note d'information informe sans donner de consigne, comme l'annonce du nouveau contrat de maintenance.",
    "D16 · Fiche élève, partie 1 · Dossier élève, travail à faire");
  q("2.3.2", "2.3-A", "Choisir le support",
    "Une information urgente concerne l'atelier, qui n'a pas d'ordinateur. Quel support choisir ?",
    ["L'affichage à l'atelier et une annonce orale (réunion ou chef d'atelier)", "Un courriel à tout le personnel, avec une demande d'accusé de réception obligatoire", "Le dossier partagé seulement", "Une visioconférence"],
    "L'atelier n'a pas d'ordinateur : un courriel ne serait pas lu. On affiche et on annonce à l'oral.",
    "D16 · Fiche professeur, corrigé du ticket de sortie · Fiche élève, partie 5");
  q("2.3.2", "2.3-A", "Donnée de santé",
    "Théo est en arrêt maladie après une opération du genou. Inès le remplace. Que diffuse-t-on à l'atelier ?",
    ["L'absence de Théo et son remplacement par Inès, sans le motif", "Le motif médical de l'arrêt", "La date de l'opération, l'hôpital et la durée prévue de l'arrêt", "Rien du tout, même pas l'absence"],
    "Le motif médical est une donnée de santé : on ne le diffuse pas. On dit seulement l'absence et le remplacement.",
    "D16 · Fiche professeur, corrigé Q2 (I4) · Fiche élève, partie 5");
  q("2.3.2", "2.3-A", "Nommer un fichier",
    "Quel nom de fichier respecte la règle de nommage de Ludix (AAAA-MM-JJ_type_objet) ?",
    ["2027-04-19_NS-04_formation-laser.pdf", "note.docx", "Formation laser version finale.pdf", "19-04-2027 note service.pdf"],
    "Règle de nommage : AAAA-MM-JJ_type_objet (NS = note de service, NI = note d'information). Un nom clair, dans le bon dossier partagé.",
    "D16 · Dossier élève, Doc 3 · Fiche élève, partie 5");
  q("2.3.2", "2.3-A", "Destinataires",
    "Qui sont les destinataires d'une information interne ?",
    ["Les personnes qui ont besoin de l'information, et seulement elles", "Tout le personnel, toujours : une information interne est pour tous", "Seulement la direction", "Les clients et les fournisseurs"],
    "On vise les destinataires utiles : envoyer tout à tout le monde est un piège (trop de messages, informations confidentielles).",
    "D16 · Fiche élève, partie 1 et partie 5");
  q("2.3.2", "2.3-A", "Pourquoi pas un courriel à tous",
    "Pourquoi ne pas envoyer toutes les informations par courriel à tout le personnel de Ludix ?",
    ["L'atelier n'a pas d'ordinateur, et chacun reçoit seulement ce qui le concerne", "Parce que le courriel est interdit en entreprise", "Parce que le courriel coûte cher", "Parce que la direction ne lit pas ses courriels et préfère toujours les réunions"],
    "Les salariés de l'atelier ne liraient pas le courriel. Et chacun ne doit recevoir que ce qui le concerne : trop de messages, on ne lit plus rien, et certaines informations sont confidentielles.",
    "D16 · Fiche professeur, corrigé Q1");
  q("2.3.2", "2.3-A", "Agenda partagé",
    "L'inventaire annuel aura lieu le vendredi 25 juin : la date doit figurer dans le planning de chacun. Quel support convient le mieux ?",
    ["L'agenda partagé", "Le panneau d'affichage seulement", "Une visioconférence", "Le dossier partagé des contrats"],
    "L'agenda partagé sert aux dates, réunions, invitations et alertes.",
    "D16 · Dossier élève, Doc 3 et exercice (situation d)");
  q("2.3.2", "2.3-A", "Visioconférence",
    "La gérante veut faire le point chaque mois avec Mme Morel, qui travaille à 30 km. Quel support est adapté ?",
    ["La visioconférence", "Le panneau d'affichage", "Une note de service", "Le registre des prêts"],
    "La visioconférence sert à échanger à distance ; on ajoute le rendez-vous dans l'agenda partagé des deux personnes.",
    "D16 · Dossier élève, exercice (situation b) · Fiche professeur, corrigé de l'exercice");
  q("2.3.2", "2.3-A", "Méthode",
    "Avant de diffuser une information, quelle est la première question à se poser ?",
    ["Qui a besoin de l'information (et qui ne doit pas l'avoir) ?", "Quelle police utiliser ?", "Combien de pages écrire, et avec quelle mise en page ou quelles couleurs ?", "Quel est le prix du support ?"],
    "La méthode en 4 questions : qui a besoin de l'information ? quand ? comment la verront-ils ? où la classer ?",
    "D16 · Fiche élève, partie 2 « La méthode en 4 questions »");

  // =====================================================================
  // ACTIVITÉ 2.3 · SÉRIE B (20 questions)
  // =====================================================================

  // 2.3.1 · D15 et référentiel
  q("2.3.1", "2.3-B", "Comparer des contrats",
    "En 2026, le contrat Essentiel a coûté 3 100 € HT (forfait, dépannages et pièces). Le contrat Sérénité aurait coûté 2 920 € HT. Que conclus-tu ?",
    ["Sérénité était moins cher de 180 € HT", "Essentiel était moins cher, son forfait est plus bas", "Les deux coûtent la même chose", "On ne peut pas comparer"],
    "Phrase clé : « On compare le coût total, pas le prix affiché. » 3 100 − 2 920 = 180 € HT d'économie avec Sérénité.",
    "D15 · Diaporama, diapo 11 · Fiche professeur, corrigé Q4 et Q5");
  q("2.3.1", "2.3-B", "Coût d'un dépannage",
    "Avec le contrat Essentiel, comment est facturé un dépannage ?",
    ["90 € HT de déplacement + 65 € HT par heure + les pièces", "Il est compris dans le forfait", "65 € HT forfaitaires", "Seulement les pièces"],
    "Avec Essentiel, chaque dépannage est facturé en plus : 90 € HT de déplacement + 65 € HT par heure + pièces.",
    "D15 · Dossier élève, Doc 3 · Fiche professeur, carte A1");
  q("2.3.1", "2.3-B", "Changer de contrat",
    "Comment passer du contrat Essentiel (échéance 31/12/2027, préavis 1 mois) au contrat Sérénité sans payer en double ?",
    ["Résilier l'Essentiel avant le 30/11/2027, et démarrer Sérénité le 01/01/2028", "Signer Sérénité tout de suite et garder l'Essentiel", "Arrêter l'Essentiel demain sans prévenir", "Attendre le 31/12/2027 pour résilier l'Essentiel, et démarrer Sérénité le 01/01/2028"],
    "Résilier avant la date limite (30/11/2027) par lettre recommandée ; l'Essentiel finit le 31/12/2027 ; Sérénité démarre le 01/01/2028.",
    "D15 · Diaporama, diapo 12 · Fiche professeur, corrigé Q5");
  q("2.3.1", "2.3-B", "Coût total",
    "Pour choisir entre deux contrats, que compare-t-on ?",
    ["Le coût total : forfait, dépannages et pièces", "Seulement le prix du forfait", "Seulement le nombre de visites", "Le prix TTC de l'un avec le prix HT de l'autre"],
    "On compare le coût total, sur la même base (HT avec HT), pas seulement le forfait.",
    "D15 · Fiche élève, partie 5 « Les pièges » · Diaporama, diapo 14");
  q("2.3.1", "2.3-B", "Lire le contrat",
    "Qu'est-ce qui fixe l'échéance, le préavis et la forme de la résiliation ?",
    ["Le contrat lui-même (souvent : lettre recommandée)", "Le Code du travail", "Le prestataire, comme il veut", "L'agenda partagé"],
    "C'est le contrat qui fixe l'échéance, le préavis et la forme de la résiliation, souvent une lettre recommandée.",
    "D15 · Fiche élève, partie 4 « Les règles à connaître »");
  q("2.3.1", "2.3-B", "Consommables compris",
    "Il n'y a plus de toner couleur pour le copieur. Le contrat Bureautix prévoit « toner compris ». Que fais-tu ?",
    ["Je commande le toner auprès de Bureautix, sans rien payer en plus", "Je l'achète au magasin d'à côté", "Je résilie le contrat", "J'attends la prochaine visite de maintenance, même si elle est dans un mois"],
    "Le toner est compris dans le contrat Bureautix : on le commande auprès d'eux, sans payer en plus.",
    "D15 · Dossier élève, Doc 2 · Fiche professeur, carte B3");
  q("2.3.1", "2.3-B", "Ressources partagées",
    "Un intérimaire veut emprunter la clé du local à bois pour le week-end. Que fais-tu ?",
    ["Je demande l'accord du responsable et je la note au registre des prêts", "Je la lui donne tout de suite : il travaille chez Ludix, c'est une personne connue", "Je refuse toujours", "Je lui fais une copie de la clé"],
    "Seulement avec l'accord du responsable, et en notant au registre des prêts : nom, date, heure de sortie et de retour, signature.",
    "D15 · Fiche professeur, corrigé du jeu, carte A3");
  q("2.3.1", "2.3-B", "Registre des prêts",
    "Le registre des prêts de clés contient les noms des salariés. Peut-on l'afficher dans le couloir ?",
    ["Non : il contient des données personnelles, on le range dans un espace réservé", "Oui, pour que tout le monde sache qui a les clés et à quelle date elles reviennent", "Oui, si les noms sont écrits en petit", "Oui, mais seulement le week-end"],
    "Le registre contient des données personnelles : on n'y note que ce qui est utile et on le range dans un espace réservé (classeur ou dossier à accès limité).",
    "D15 · Fiche professeur, corrigé de la question bonus");
  q("2.3.1", "2.3-B", "Contrat à durée déterminée",
    "Peut-on arrêter un contrat à durée déterminée en cours de route ?",
    ["Non : il s'exécute jusqu'à son terme", "Oui, à tout moment", "Oui, avec un simple courriel", "Oui, si le prix augmente"],
    "Un contrat à durée déterminée s'exécute jusqu'à son terme : on ne l'arrête pas en cours de route.",
    "D15 · Fiche élève, partie 4 « Les règles à connaître »");
  q("2.3.1", "2.3-B", "Indicateurs du référentiel",
    "Selon le référentiel, sur quoi est évaluée l'organisation des réunions, en présentiel ou à distance ?",
    ["La rationalité et la réactivité dans la gestion des agendas, l'efficacité dans l'organisation et le suivi de la réunion", "L'exactitude de l'état de rapprochement", "La conformité des enregistrements de factures", "L'optimisation du stock"],
    "Pour la compétence 2.3.1, l'indicateur « Réunions en présentiel ou à distance » porte sur la gestion des agendas et l'efficacité de l'organisation et du suivi de la réunion.",
    "Référentiel Bac Pro AGOrA, page 3, compétence 2.3.1");

  // 2.3.2 · D16
  q("2.3.2", "2.3-B", "Droits d'accès",
    "Que définissent les droits d'accès d'un dossier partagé ?",
    ["Qui peut lire et qui peut modifier le dossier", "La taille maximale du dossier", "La date de suppression du dossier", "Le nom du fichier"],
    "Les droits d'accès disent qui peut lire et qui peut modifier un dossier.",
    "D16 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.3.2", "2.3-B", "Sauvegarde",
    "Qu'est-ce qu'une sauvegarde ?",
    ["Une copie de sécurité, pour ne rien perdre", "Un document mis à la corbeille", "Une note de service archivée à la fin de l'année", "Un droit d'accès en lecture"],
    "La sauvegarde est une copie de sécurité : le dossier partagé de Ludix est sauvegardé chaque nuit.",
    "D16 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.3.2", "2.3-B", "Donnée sensible",
    "Parmi ces informations, laquelle est une donnée sensible ?",
    ["Le motif d'un arrêt de travail (la santé)", "La date d'une réunion", "Le nom d'un fournisseur", "L'horaire du rangement de l'atelier"],
    "Une donnée personnelle est toute information sur une personne ; la santé est une donnée sensible.",
    "D16 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.3.2", "2.3-B", "Une seule version à jour",
    "Où garde-t-on la version à jour d'un document de travail ?",
    ["À un seul endroit : le dossier partagé, avec des droits d'accès", "Une copie sur l'ordinateur de chaque salarié, pour gagner du temps", "Dans la messagerie de chacun", "Sur une clé USB"],
    "Un seul endroit pour la version à jour : le dossier partagé, avec des droits d'accès.",
    "D16 · Fiche élève, partie 4 « Les règles à connaître »");
  q("2.3.2", "2.3-B", "Contenu d'une note",
    "Que doit dire une note de service complète ?",
    ["Qui ? quoi ? quand ? où ? comment ? à qui s'adresser ?", "Seulement l'objet", "Seulement la date", "Le motif des absences et le nom de tous les salariés concernés"],
    "Pour écrire, on vérifie : qui ? quoi ? quand ? où ? comment ? à qui s'adresser ? Oublier la date, le lieu ou le contact est un piège.",
    "D16 · Fiche élève, partie 2 et partie 5");
  q("2.3.2", "2.3-B", "Données personnelles",
    "Un collègue propose d'afficher au panneau, visible des clients, la liste des salariés d'astreinte avec leur portable personnel et leur adresse. Qu'en penses-tu ?",
    ["Non : ces données personnelles ne vont qu'à ceux qui en ont besoin", "Oui, c'est pratique pour tout le monde", "Oui, mais seulement le portable", "Oui, si on demande aux clients de ne pas regarder cette partie du panneau"],
    "Phrase clé : « Une donnée personnelle ne va qu'à ceux qui en ont besoin. » Il existe un téléphone d'astreinte : c'est lui qu'on diffuse.",
    "D16 · Dossier élève, jeu (carte C) · Fiche professeur, phrase clé 3");
  q("2.3.2", "2.3-B", "Espace collaboratif",
    "Qu'est-ce qu'un espace collaboratif ?",
    ["Un espace numérique commun : dossier, agenda, messagerie, visioconférence", "Le bureau de la direction", "La salle de pause", "Le panneau d'affichage de l'atelier, où chacun peut laisser un mot à l'équipe"],
    "Un espace collaboratif est un espace numérique commun, comme « Ludix-Commun ».",
    "D16 · Fiche élève, partie 1 « Le vocabulaire »");
  q("2.3.2", "2.3-B", "Consigne de sécurité",
    "Chez Ludix Éveil, une consigne de sécurité concerne le local de stockage : ne pas empiler les cartons au-delà de 1,80 m. Quel support choisir ?",
    ["Un affichage dans le local de stockage", "Un courriel à la gérante", "Une visioconférence", "Le dossier partagé seulement"],
    "La consigne doit être vue sur place, au bon moment : on l'affiche dans le local.",
    "D16 · Dossier élève, exercice (situation e) · Fiche professeur, corrigé de l'exercice");
  q("2.3.2", "2.3-B", "Documents confidentiels",
    "La réunion des associés pour approuver les comptes : où mettre les documents de la réunion ?",
    ["Dans un dossier à accès réservé", "Au panneau d'affichage de l'atelier", "Dans un courriel à tout le personnel", "Sur le bureau de l'ordinateur d'accueil"],
    "Les documents des associés sont confidentiels : convocation par courriel, invitation dans l'agenda partagé et documents dans un dossier à accès réservé.",
    "D16 · Fiche professeur, corrigé Q2 (I3)");
  q("2.3.2", "2.3-B", "Indicateurs du référentiel",
    "Selon le référentiel, la diffusion de l'information interne est évaluée notamment sur…",
    ["le respect des dispositions éthiques et réglementaires en matière de conservation et de diffusion de données", "l'exactitude de la déclaration de TVA", "l'optimisation du stock", "la cohérence du planning de production"],
    "Indicateurs de la 2.3.2 : respect des dispositions éthiques et réglementaires (conservation et diffusion de données) ; adéquation des données diffusées aux attentes des acteurs internes.",
    "Référentiel Bac Pro AGOrA, page 3, compétence 2.3.2");

  window.QUESTIONS = Q;
})();
