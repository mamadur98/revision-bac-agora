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
        { code: "2.1.1", intitule: "Appliquer les procédures internes de gestion des approvisionnements et des stocks", cours: ["D1"] },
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
  dossiers: {
    D1: "Suivre les approvisionnements et les stocks",
    D3: "Suivre les enregistrements des factures d'achat",
    D4: "Actualiser les bases de données internes",
    D5: "Prendre en compte les contraintes réglementaires de la production",
    D6: "Mettre à disposition des plannings d'activité actualisés",
    D7: "Établir un état de rapprochement",
    D8: "Appliquer les procédures de règlement des fournisseurs",
    D9: "Suivre les mouvements de trésorerie",
    D10: "Préparer la déclaration de TVA (réel normal)",
    D11: "Préparer la déclaration de TVA (réel simplifié)",
    D12: "Établir un état périodique de trésorerie",
    D13: "Rendre compte de l'équilibre financier",
    D14: "Rendre compte de la situation économique",
    D15: "Prendre en charge les activités support",
    D16: "Actualiser et diffuser l'information interne"
  },
  // Règle de validation d'une compétence
  seuil: 0.8,
  seriesRequises: 2
};
