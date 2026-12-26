// Référentiel Bac Pro AGOrA — Bloc 2 (épreuve E2)
// Source : Referentiel_Bac_Pro_AGOrA_Terminale.pdf (page 3) et tableau validé par le professeur le 04/12/2026.
window.REFERENTIEL = {
  bloc: {
    code: "2",
    intitule: "Organiser et suivre l'activité de production (de biens ou de services)",
    epreuve: "E2 · écrit 3 h 30 · coef. 4"
  },
  activites: [
    {
      code: "2.1",
      intitule: "Suivi administratif de l'activité de production",
      competences: [
        { code: "2.1.1", intitule: "Appliquer les procédures internes de gestion des approvisionnements et des stocks", cours: ["D1", "D2"] },
        { code: "2.1.2", intitule: "Assurer le suivi des enregistrements des factures d'achats à l'aide d'un progiciel dédié ou d'un PGI", cours: ["D3"] },
        { code: "2.1.3", intitule: "Actualiser les bases de données internes nécessaires à l'activité de production", cours: ["D4"] },
        { code: "2.1.4", intitule: "Prendre en compte les contraintes réglementaires liées à l'activité de production de l'organisation", cours: ["D5"] },
        { code: "2.1.5", intitule: "Mettre à disposition des plannings d'activité actualisés", cours: ["D6"] }
      ]
    },
    {
      code: "2.2",
      intitule: "Suivi financier de l'activité de production",
      competences: [
        { code: "2.2.1", intitule: "Établir un état de rapprochement", cours: ["D7"] },
        { code: "2.2.2", intitule: "Appliquer les procédures en vigueur en matière de règlement des fournisseurs, sous-traitants et prestataires", cours: ["D8"] },
        { code: "2.2.3", intitule: "Assurer le suivi des enregistrements des mouvements de trésorerie à l'aide d'un progiciel dédié ou d'un PGI", cours: ["D9"] },
        { code: "2.2.4", intitule: "Déterminer les éléments nécessaires à l'élaboration de la déclaration de TVA", cours: ["D10", "D11"] },
        { code: "2.2.5", intitule: "Établir un état périodique de trésorerie", cours: ["D12"] },
        { code: "2.2.6", intitule: "Rendre compte de l'équilibre financier et de la situation économique de l'organisation", cours: ["D13", "D14"] }
      ]
    },
    {
      code: "2.3",
      intitule: "Gestion opérationnelle des espaces (physiques et virtuels) de travail",
      competences: [
        { code: "2.3.1", intitule: "Prendre en charge les activités support nécessaires au bon fonctionnement de l'organisation", cours: ["D15"] },
        { code: "2.3.2", intitule: "Actualiser et diffuser l'information interne sur le support adéquat", cours: ["D16"] }
      ]
    }
  ],
  // Les dossiers du livre, dans l'ordre du sommaire.
  dossiers: [
    { code: "D1", numero: 1, activite: "2.1", competence: "2.1.1", titre: "Suivre les approvisionnements et les stocks" },
    { code: "D2", numero: 2, activite: "2.1", competence: "2.1.1", titre: "Valoriser les stocks et suivre les coûts" },
    { code: "D3", numero: 3, activite: "2.1", competence: "2.1.2", titre: "Suivre les enregistrements des factures d'achat" },
    { code: "D4", numero: 4, activite: "2.1", competence: "2.1.3", titre: "Actualiser les bases de données internes" },
    { code: "D5", numero: 5, activite: "2.1", competence: "2.1.4", titre: "Prendre en compte les contraintes réglementaires liées à l'activité de production" },
    { code: "D6", numero: 6, activite: "2.1", competence: "2.1.5", titre: "Mettre à disposition des plannings d'activité actualisés" },
    { code: "D7", numero: 7, activite: "2.2", competence: "2.2.1", titre: "Établir un état de rapprochement" },
    { code: "D8", numero: 8, activite: "2.2", competence: "2.2.2", titre: "Appliquer les procédures en vigueur en matière de règlement fournisseurs" },
    { code: "D9", numero: 9, activite: "2.2", competence: "2.2.3", titre: "Suivre les enregistrements des mouvements de trésorerie" },
    { code: "D10", numero: 10, activite: "2.2", competence: "2.2.4", titre: "Préparer la déclaration de TVA (régime du réel normal)" },
    { code: "D11", numero: 11, activite: "2.2", competence: "2.2.4", titre: "Préparer la déclaration de TVA (régime du réel simplifié)" },
    { code: "D12", numero: 12, activite: "2.2", competence: "2.2.5", titre: "Établir un état périodique de trésorerie" },
    { code: "D13", numero: 13, activite: "2.2", competence: "2.2.6", titre: "Rendre compte de l'équilibre financier de l'organisation" },
    { code: "D14", numero: 14, activite: "2.2", competence: "2.2.6", titre: "Rendre compte de la situation économique de l'organisation" },
    { code: "D15", numero: 15, activite: "2.3", competence: "2.3.1", titre: "Prendre en charge les activités support" },
    { code: "D16", numero: 16, activite: "2.3", competence: "2.3.2", titre: "Actualiser et diffuser l'information interne sur le support adéquat" }
  ],
  // Règle de validation d'un dossier
  seuil: 0.8,
  seriesRequises: 2
};

// Dossier d'une question : son champ « dossier », sinon le début de sa source (« D10 · … »),
// sinon le seul dossier de sa compétence (questions tirées du référentiel).
window.dossierDe = function (q) {
  if (q.dossier) return q.dossier;
  var m = /^D\d+/.exec(q.source);
  if (m) return m[0];
  return window.REFERENTIEL.dossiers.filter(function (d) { return d.competence === q.competence; })[0].code;
};
