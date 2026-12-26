/* Révision Bac AGOrA — appli élève
   - Aucune IA, aucune connexion : les questions sont dans data/questions.js et data/themes.js, les exercices dans data/exercices.js.
   - Toutes les questions sont publiées, sauf celles retirées par le professeur (statut « retiree »).
   - Les résultats restent sur l'appareil (localStorage), rien n'est envoyé. */
(function () {
  "use strict";

  var REF = window.REFERENTIEL;
  var TOUTES = window.QUESTIONS || [];
  var CLE = "agora-revision-resultats-v1";
  var CLE_BROUILLONS = "agora-revision-brouillons-v1"; // exercices commencés
  var CLE_QCM = "agora-revision-qcm-v1";               // QCM commencés
  var CLE_ASTUCE = "agora-revision-astuce-v1";         // astuce d'installation déjà fermée
  var TAILLE_BAC = 20;
  var app = document.getElementById("app");

  // ---------- Données de référence ----------
  // L'appli suit le sommaire du livre : activité → dossiers → questions du dossier.
  var EXO = window.EXO;
  var DOSSIERS = REF.dossiers;
  var dossiers = {};         // code (« D10 ») -> { code, numero, activite, competence, titre }
  DOSSIERS.forEach(function (d) { dossiers[d.code] = d; });
  var intitules = {};        // compétence -> intitulé
  REF.activites.forEach(function (a) {
    a.competences.forEach(function (c) { intitules[c.code] = c.intitule; });
  });
  function activite(code) { return REF.activites.filter(function (a) { return a.code === code; })[0]; }

  // QCM en entreprise (data/themes.js) : 10 QCM par dossier, chacun sur une entreprise fictive.
  var CAS = window.CAS_THEMES || {};
  var QUESTIONS_THEMES = window.QUESTIONS_THEMES || [];

  var parId = {};
  TOUTES.concat(QUESTIONS_THEMES).forEach(function (q) {
    q.dossier = window.dossierDe(q);
    parId[q.id] = q;
  });

  // Questions affichées : toutes, sauf celles que le professeur a retirées (statut « retiree »).
  // Les autres statuts (a_relire, relue, a_corriger) servent seulement au suivi de la relecture côté professeur.
  function visible(q) { return q.statut !== "retiree"; }

  // QCM en entreprise : questions dans l'ordre du QCM (elles suivent la situation)
  var qcmEntreprises = {};
  QUESTIONS_THEMES.filter(visible).forEach(function (q) {
    if (CAS[q.serie]) (qcmEntreprises[q.serie] = qcmEntreprises[q.serie] || []).push(q);
  });
  function qcmDuDossier(code) {
    return Object.keys(qcmEntreprises).filter(function (s) { return CAS[s].dossier === code; }).sort();
  }
  // Exercices à compléter (data/exercices.js, affichés par exercices.js) : « D1-E01 ».
  // Chaque partie d'exercice a une notion : elle alimente « À revoir », comme une question.
  var exercices = {};
  (window.EXERCICES || []).filter(visible).forEach(function (ex) {
    exercices[ex.id] = ex;
    ex.parties.forEach(function (p, i) {
      parId[ex.id + "-P" + (i + 1)] = { id: ex.id + "-P" + (i + 1), dossier: ex.dossier, competence: ex.competence,
        serie: ex.id, notion: p.notion, explication: p.aide, source: p.source };
    });
  });
  function exercicesDuDossier(code) {
    return Object.keys(exercices).filter(function (e) { return exercices[e].dossier === code; }).sort();
  }
  function estEntreprise(code) { return /^TD?\d/.test(code); }

  // Séries A et B de chaque dossier : « D10-A », « D10-B »
  var questionsPubliees = TOUTES.filter(visible);
  var series = {};
  questionsPubliees.forEach(function (q) {
    var cle = q.dossier + "-" + q.serie.split("-")[1];
    (series[cle] = series[cle] || []).push(q);
  });
  function seriesDuDossier(code) {
    return Object.keys(series).filter(function (s) { return s.split("-")[0] === code; }).sort();
  }
  var dossiersAvecQcm = DOSSIERS.filter(function (d) { return seriesDuDossier(d.code).length; });

  // ---------- Stockage local ----------
  function lire() {
    try {
      var d = JSON.parse(localStorage.getItem(CLE));
      if (d && Array.isArray(d.tentatives)) return d;
    } catch (e) { /* données illisibles : on repart de zéro */ }
    return { tentatives: [] };
  }
  function ecrire(d) {
    try { localStorage.setItem(CLE, JSON.stringify(d)); }
    catch (e) { alert("Impossible d'enregistrer le résultat sur cet appareil (mémoire pleine ou navigation privée)."); }
  }

  // Travaux commencés : { code: { date, ... } }. L'élève peut quitter et reprendre plus tard.
  function lireObjet(cle) {
    try { return JSON.parse(localStorage.getItem(cle)) || {}; } catch (e) { return {}; }
  }
  function garder(cle, code, valeur) {
    var o = lireObjet(cle);
    if (valeur) { valeur.date = new Date().toISOString(); o[code] = valeur; } else delete o[code];
    try { localStorage.setItem(cle, JSON.stringify(o)); } catch (e) { /* tant pis : on continue sans sauvegarde */ }
  }

  // ---------- Calculs ----------
  // Pour chaque dossier : le meilleur résultat à chaque série, et si elle est réussie (≥ 80 %).
  // On compte question par question : les anciennes séries, qui couvraient toute une activité, comptent donc aussi,
  // à condition que l'élève ait répondu à toutes les questions de la série du dossier.
  function etatDossiers() {
    var tentatives = lire().tentatives.filter(function (t) { return t.mode === "serie"; }).map(function (t) {
      var rep = {};
      (t.reponses || []).forEach(function (r) { rep[r.id] = r.ok; });
      return rep;
    });
    var etat = {};
    DOSSIERS.forEach(function (d) {
      var e = etat[d.code] = { meilleur: {}, nbReussies: 0, valide: false };
      seriesDuDossier(d.code).forEach(function (s) {
        tentatives.forEach(function (rep) {
          if (!series[s].every(function (q) { return q.id in rep; })) return;
          var taux = series[s].filter(function (q) { return rep[q.id]; }).length / series[s].length;
          if (!(e.meilleur[s] >= taux)) e.meilleur[s] = taux;
        });
        if (e.meilleur[s] >= REF.seuil) e.nbReussies++;
      });
      e.valide = e.nbReussies >= REF.seriesRequises;
    });
    return etat;
  }

  // Tout ce qu'il faut pour afficher l'avancement, lu une seule fois par écran
  function lireSuivi() {
    var s = { tentatives: lire().tentatives, etat: etatDossiers(), scores: {}, qcm: lireObjet(CLE_QCM), brouillons: lireObjet(CLE_BROUILLONS) };
    s.tentatives.forEach(function (t) {
      var p = t.bonnes / t.total;
      if (!(s.scores[t.serie] >= p)) s.scores[t.serie] = p;
    });
    return s;
  }

  // Les activités d'un dossier, dans l'ordre conseillé : séries du cours, QCM en entreprise, exercices.
  function activitesDuDossier(code, s) {
    function ligne(type, c, numero, nom, detail, best) {
      return { type: type, code: c, numero: numero, nom: nom, detail: detail, best: best, fait: best !== undefined, reussi: best >= REF.seuil,
        enCours: type === "exercice" ? !!s.brouillons[c] : sauvegardeValable(c, s.qcm[c]), lien: (type === "exercice" ? "#/exercice/" : "#/quiz/") + c };
    }
    return seriesDuDossier(code).map(function (c) {
      var lettre = c.split("-")[1];
      return ligne("serie", c, lettre, "Série " + lettre, series[c].length + " questions", s.etat[code].meilleur[c]);
    }).concat(qcmDuDossier(code).map(function (c) {
      return ligne("qcm", c, CAS[c].numero, CAS[c].entreprise, CAS[c].secteur + " · " + qcmEntreprises[c].length + " questions", s.scores[c]);
    }), exercicesDuDossier(code).map(function (c) {
      return ligne("exercice", c, exercices[c].numero, exercices[c].titre, exercices[c].entreprise, s.scores[c]);
    }));
  }
  function nomActivite(a) {
    return a.type === "serie" ? a.nom : (a.type === "qcm" ? "QCM " : "Exercice ") + a.numero + " · " + a.nom;
  }
  // La suite conseillée dans un dossier : une série pas encore réussie, puis ce qui n'a jamais été fait.
  function suiteDuDossier(code, s) {
    var liste = activitesDuDossier(code, s);
    return liste.filter(function (a) { return a.type === "serie" && !a.reussi; })[0] ||
      liste.filter(function (a) { return a.type !== "serie" && !a.fait; })[0] || null;
  }

  // Ce que l'accueil propose : reprendre un travail commencé, sinon la suite du dernier dossier travaillé.
  function prochaineEtape(s) {
    var commences = [];
    Object.keys(s.qcm).forEach(function (c) {
      var q = s.qcm[c];
      if (!sauvegardeValable(c, q)) return;
      commences.push({ date: q.date || "", titre: nomSerie(c), detail: "Question " + Math.min(q.reponses.length + 1, q.questions.length) + " sur " + q.questions.length, lien: "#/quiz/" + c });
    });
    Object.keys(s.brouillons).forEach(function (c) {
      if (exercices[c]) commences.push({ date: s.brouillons[c].date || "", titre: nomSerie(c), detail: "Tes réponses sont gardées.", lien: "#/exercice/" + c });
    });
    if (commences.length) {
      commences.sort(function (a, b) { return a.date < b.date ? 1 : -1; });
      return { surtitre: "Tu n'as pas fini", bouton: "Reprendre", etape: commences[0] };
    }
    var faits = s.tentatives.filter(function (t) { return t.mode !== "bac" && t.mode !== "erreurs" && t.reponses && t.reponses[0] && parId[t.reponses[0].id]; });
    var depart = faits.length ? parId[faits[faits.length - 1].reponses[0].id].dossier : DOSSIERS[0].code;
    var i0 = DOSSIERS.indexOf(dossiers[depart]);
    for (var i = 0; i < DOSSIERS.length; i++) {
      var d = DOSSIERS[(i0 + i) % DOSSIERS.length], a = suiteDuDossier(d.code, s);
      if (a) return { surtitre: faits.length ? "La suite" : "Pour commencer", bouton: a.fait ? "Refaire" : "Commencer",
        etape: { titre: "Dossier " + d.numero + " · " + nomActivite(a), detail: d.titre, lien: a.lien } };
    }
    return null;
  }

  // Dernière réponse connue à chaque question (toutes tentatives, y compris entraînement bac)
  function derniereReponseParQuestion() {
    var der = {};
    lire().tentatives.forEach(function (t) {
      (t.reponses || []).forEach(function (r) { der[r.id] = { ok: r.ok, date: t.date }; });
    });
    return der;
  }

  // Questions de QCM dont la dernière réponse est fausse (d'un dossier, ou de tous)
  function questionsRatees(code) {
    var der = derniereReponseParQuestion();
    return Object.keys(der).filter(function (id) {
      var q = parId[id];
      return !der[id].ok && q && q.choix && visible(q) && (!code || q.dossier === code);
    }).map(function (id) { return parId[id]; });
  }

  function notionsARevoir() {
    var der = derniereReponseParQuestion();
    var parDossier = {};
    Object.keys(der).forEach(function (id) {
      if (der[id].ok) return;
      var q = parId[id];
      if (!q || !visible(q)) return;
      var liste = (parDossier[q.dossier] = parDossier[q.dossier] || []);
      var cle = q.notion + "|" + q.source;
      var ex = exercices[q.serie];
      if (!liste.some(function (x) { return x.cle === cle; })) {
        liste.push({ cle: cle, notion: q.notion, source: q.source, explication: q.explication, exercice: ex ? ex.id : "",
          exemple: CAS[q.serie] ? "QCM " + CAS[q.serie].numero + " · " + CAS[q.serie].entreprise :
            ex ? "Exercice " + ex.numero + " · " + ex.titre : "" });
      }
    });
    return parDossier;
  }

  // ---------- Outils ----------
  // Espaces insécables : « : », « ? », « ! » ou « » » ne passent jamais seuls à la ligne.
  function esc(s) {
    return String(s).replace(/ (?=[:;?!»€%])/g, "\u00a0").replace(/« /g, "«\u00a0").replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function melanger(t) {
    var a = t.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var x = a[i]; a[i] = a[j]; a[j] = x;
    }
    return a;
  }
  function pluriel(n, un, plusieurs) { return n + " " + (n > 1 ? plusieurs : un); }
  function pct(p) { return Math.round(p * 100) + " %"; }
  function dateFr(iso) {
    var d = new Date(iso);
    return d.toLocaleDateString("fr-FR", { day: "numeric", month: "short", year: "numeric" }) +
      " · " + d.toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" });
  }
  function nomDossier(code) { return "Dossier " + dossiers[code].numero; }
  function nomSerie(code) {
    if (code === "BAC") return "Entraînement bac";
    var m = code.split("-");
    if (m[0] === "ERREURS") return "Mes erreurs" + (m[1] ? " · " + nomDossier(m[1]) : "");
    if (exercices[code]) return nomDossier(exercices[code].dossier) + " · Exercice " + exercices[code].numero + " · " + exercices[code].titre;
    if (/^E\d/.test(m[1])) return "Dossier " + m[0].slice(1) + " · Exercice " + parseInt(m[1].slice(1), 10);
    if (CAS[code]) return nomDossier(CAS[code].dossier) + " · QCM " + CAS[code].numero + " · " + CAS[code].entreprise;
    if (dossiers[m[0]]) return nomDossier(m[0]) + " · Série " + m[1];
    // Résultats enregistrés avant le classement par dossier
    if (estEntreprise(code)) return "Thème " + m[0].slice(1) + " · QCM " + parseInt(m[1], 10);
    return "Activité " + m[0] + " · Série " + m[1];
  }
  function badge(e) {
    if (e.valide) return '<span class="badge ok">Validé</span>';
    if (e.nbReussies === 1) return '<span class="badge moyen">1 série sur 2</span>';
    return '<span class="badge neutre">À travailler</span>';
  }
  function majOnglets(nom) {
    document.querySelectorAll(".onglets a").forEach(function (a) {
      var actif = a.getAttribute("data-onglet") === nom;
      a.classList.toggle("actif", actif);
      if (actif) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
    var n = questionsRatees().length, pastille = document.getElementById("pastille-revoir");
    pastille.textContent = n > 99 ? "99+" : n;
    pastille.hidden = !n;
  }
  // mode : "" ou « concentre » (QCM et exercices : la barre du bas disparaît sur téléphone)
  function rendre(html, onglet, mode) {
    document.body.className = mode || "";
    majOnglets(onglet);
    app.innerHTML = html;
    window.scrollTo(0, 0);
    app.focus({ preventScroll: true });
    // Boutons « Aller à » : l'adresse sert déjà au choix de l'écran, on défile donc à la main.
    app.querySelectorAll("[data-aller]").forEach(function (b) {
      b.addEventListener("click", function () {
        var cible = document.getElementById(b.getAttribute("data-aller"));
        cible.scrollIntoView({ block: "start" });
        cible.focus({ preventScroll: true });
      });
    });
  }
  function clic(id, action) { var b = document.getElementById(id); if (b) b.addEventListener("click", action); }

  // ---------- Écran : accueil ----------
  function ecranAccueil() {
    var s = lireSuivi();
    var total = dossiersAvecQcm.length;
    var nbValides = dossiersAvecQcm.filter(function (d) { return s.etat[d.code].valide; }).length;
    var nbErreurs = questionsRatees().length;

    var h = '<section class="carte hero">' +
      '<p class="surtitre">Bloc ' + esc(REF.bloc.code) + ' · ' + esc(REF.bloc.epreuve) + '</p>' +
      '<h1>' + esc(REF.bloc.intitule) + '</h1>' +
      '<div class="jauge" role="img" aria-label="' + nbValides + ' dossiers validés sur ' + total + '">' +
      '<div class="jauge-barre" style="width:' + (100 * nbValides / total) + '%"></div></div>' +
      '<p class="jauge-texte"><strong>' + nbValides + '</strong> dossier' + (nbValides > 1 ? 's validés' : ' validé') + ' sur ' + total + '</p>' +
      '</section>';

    h += astuceInstallation();
    var suite = prochaineEtape(s);
    if (suite) h += '<section class="carte suite"><div><p class="surtitre">' + suite.surtitre + '</p><h2>' + esc(suite.etape.titre) + '</h2>' +
      '<p>' + esc(suite.etape.detail) + '</p></div><a class="btn principal" href="' + esc(suite.etape.lien) + '">' + suite.bouton + '</a></section>';

    h += '<div class="raccourcis"><a class="raccourci" href="#/quiz/BAC"><strong>Entraînement bac</strong><span>' +
      Math.min(TAILLE_BAC, questionsPubliees.length) + ' questions au hasard, dans tous les dossiers</span></a>' +
      (nbErreurs ? '<a class="raccourci" href="#/quiz/ERREURS"><strong>Refaire mes erreurs</strong><span>' + pluriel(nbErreurs, "question à reprendre", "questions à reprendre") + '</span></a>' : '') + '</div>';

    h += '<nav class="puces" aria-label="Aller à une activité">' + REF.activites.map(function (a) {
      return '<button type="button" class="puce" data-aller="activite-' + esc(a.code) + '">Activité ' + esc(a.code) + '</button>';
    }).join("") + '</nav>';

    REF.activites.forEach(function (a) {
      h += '<section class="activite" id="activite-' + esc(a.code) + '" tabindex="-1"><div class="activite-titre"><p>Activité ' + esc(a.code) + '</p><h2>' + esc(a.intitule) + '</h2></div>' +
        '<ul class="dossiers">';
      DOSSIERS.filter(function (d) { return d.activite === a.code; }).forEach(function (d) {
        var texte = '<span class="dossier-num" aria-hidden="true">' + d.numero + '</span>' +
          '<span class="dossier-texte"><span class="dossier-nom">Dossier ' + d.numero + '</span>' +
          '<span class="dossier-titre">' + esc(d.titre) + '</span>';
        if (!nbQuestions(d.code)) {
          h += '<li><div class="dossier vide">' + texte + '<span class="dossier-info">Pas de questions pour ce dossier</span></span></div></li>';
          return;
        }
        var liste = activitesDuDossier(d.code, s);
        var faits = liste.filter(function (x) { return x.fait; }).length;
        var e = s.etat[d.code];
        h += '<li><a class="dossier' + (e.valide ? ' valide' : '') + '" href="#/dossier/' + d.code + '">' + texte +
          '<span class="dossier-info">' + (faits ? '<span class="mini-jauge" aria-hidden="true"><span style="width:' + (100 * faits / liste.length) + '%"></span></span>' +
            pluriel(faits, "entraînement fait", "entraînements faits") + ' sur ' + liste.length : liste.length + ' entraînements') +
          (e.nbReussies ? ' ' + badge(e) : '') + '</span></span><span class="chevron" aria-hidden="true">›</span></a></li>';
      });
      h += '</ul></section>';
    });

    h += '<p class="note-vie-privee">🔒 Tes résultats restent sur cet appareil. Rien n\'est envoyé sur Internet.</p>';
    rendre(h, "accueil");
    clic("fermer-astuce", function () {
      try { localStorage.setItem(CLE_ASTUCE, "1"); } catch (e) { /* l'astuce reviendra */ }
      document.getElementById("astuce").remove();
    });
  }

  // Sur iPhone et iPad, Safari ne propose pas de bouton d'installation : on explique le geste, une fois.
  function astuceInstallation() {
    var ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    var fermee = false;
    try { fermee = !!localStorage.getItem(CLE_ASTUCE); } catch (e) { /* stockage bloqué */ }
    if (!ios || navigator.standalone || fermee) return "";
    return '<section class="carte info" id="astuce"><h2>Installe l\'appli sur ton téléphone</h2>' +
      '<p>Dans Safari, touche <strong>Partager</strong>, puis <strong>Sur l\'écran d\'accueil</strong>. Fais-le avant de commencer : les résultats déjà faits dans Safari risquent de ne pas suivre.</p>' +
      '<button type="button" class="btn" id="fermer-astuce">J\'ai compris</button></section>';
  }

  function nbQuestions(code) {
    return seriesDuDossier(code).reduce(function (n, s) { return n + series[s].length; }, 0) +
      qcmDuDossier(code).reduce(function (n, s) { return n + qcmEntreprises[s].length; }, 0);
  }

  // ---------- Écran : un dossier ----------
  function ecranDossier(code) {
    var d = dossiers[code];
    if (!d || !nbQuestions(code)) {
      rendre('<section class="carte info"><h2>Dossier introuvable</h2><a class="btn" href="#/">Voir tous les dossiers</a></section>', "accueil");
      return;
    }
    var s = lireSuivi();
    var liste = activitesDuDossier(code, s);
    function deType(type) { return liste.filter(function (a) { return a.type === type; }); }
    var lesSeries = deType("serie"), qcm = deType("qcm"), exos = deType("exercice");
    var suite = liste.filter(function (a) { return a.enCours; })[0] || suiteDuDossier(code, s);

    var h = '<section class="carte"><a href="#/" class="lien-retour">← Tous les dossiers</a>' +
      '<p class="surtitre">Activité ' + esc(d.activite) + ' · ' + esc(activite(d.activite).intitule) + '</p>' +
      '<h1>Dossier ' + d.numero + ' · ' + esc(d.titre) + '</h1>' +
      '<p class="regle">Compétence ' + esc(d.competence) + ' : ' + esc(intitules[d.competence]) + '</p>' +
      '<div class="sommaire">' + [["cours", "Cours", lesSeries, "reussi"], ["qcm", "QCM", qcm, "fait"], ["exercices", "Exercices", exos, "fait"]].map(function (x) {
        if (!x[2].length) return "";
        var n = x[2].filter(function (a) { return a[x[3]]; }).length;
        return '<button type="button" class="sommaire-case' + (n === x[2].length ? ' complet' : '') + '" data-aller="' + x[0] + '"><span>' + x[1] + '</span><strong>' + n + ' / ' + x[2].length + '</strong></button>';
      }).join("") + '</div>' +
      (suite ? '<a class="btn principal large" href="' + suite.lien + '">' + (suite.enCours ? 'Reprendre : ' : suite.fait ? 'Refaire : ' : 'Commencer : ') + esc(suite.type === "serie" ? suite.nom : (suite.type === "qcm" ? "QCM " : "Exercice ") + suite.numero) + '</a>' :
        '<p class="vert"><strong>Tout est fait dans ce dossier, bravo !</strong></p>') + '</section>';

    if (lesSeries.length) {
      h += '<section class="carte" id="cours" tabindex="-1"><div class="titre-badge"><h2>Les questions du cours</h2>' + badge(s.etat[code]) + '</div>' +
        '<p class="regle">Le dossier est validé quand tu as au moins 80 % à la série A et à la série B.</p>' + lignes(lesSeries) + '</section>';
    }
    if (qcm.length) {
      h += '<section class="carte" id="qcm" tabindex="-1"><h2>' + qcm.length + ' QCM en entreprise</h2>' +
        '<p class="regle">Pour t\'entraîner' + (lesSeries.length ? ' : ils ne comptent pas pour valider le dossier' : '') + '. Les entreprises sont inventées, mais les méthodes, les calculs et les règles sont ceux de ton cours.</p>' +
        lignes(qcm) + '</section>';
    }
    if (exos.length) {
      h += '<section class="carte" id="exercices" tabindex="-1"><h2>' + exos.length + ' exercices à compléter</h2>' +
        '<p class="regle">Tu remplis toi-même les documents, comme à l\'épreuve. Prends une feuille et une calculatrice.' +
        (lesSeries.length ? ' Les exercices ne comptent pas pour valider le dossier.' : '') + '</p>';
      [1, 2, 3].forEach(function (n) {
        var duNiveau = exos.filter(function (a) { return exercices[a.code].niveau === n; });
        if (duNiveau.length) h += '<h3 class="niveau-titre">' + EXO.NIVEAUX[n] + '</h3>' + lignes(duNiveau);
      });
      h += '</section>';
    }

    var i = DOSSIERS.indexOf(d), avant = DOSSIERS[i - 1], apres = DOSSIERS[i + 1];
    h += '<nav class="voisins" aria-label="Dossiers voisins">' +
      (avant ? '<a class="btn" href="#/dossier/' + avant.code + '">← Dossier ' + avant.numero + '</a>' : '<span></span>') +
      (apres ? '<a class="btn" href="#/dossier/' + apres.code + '">Dossier ' + apres.numero + ' →</a>' : '<span></span>') + '</nav>';
    rendre(h, "accueil");
  }

  function lignes(liste) {
    return '<ul class="lignes">' + liste.map(function (a) {
      var etat = a.enCours ? '<span class="badge encours">En cours</span>' :
        a.fait ? '<span class="badge ' + (a.reussi ? 'ok' : 'moyen') + '"><span class="hors-ecran">Meilleur score : </span>' + pct(a.best) + '</span>' :
        '<span class="chevron" aria-hidden="true">›</span><span class="hors-ecran">Pas encore fait</span>';
      return '<li><a class="ligne" href="' + esc(a.lien) + '"><span class="ligne-num' + (a.reussi ? ' ok' : '') + '" aria-hidden="true">' + esc(a.numero) + '</span>' +
        '<span class="ligne-texte"><strong>' + (a.type === "serie" ? '' : '<span class="hors-ecran">' + (a.type === "qcm" ? "QCM " : "Exercice ") + a.numero + ' : </span>') + esc(a.nom) + '</strong>' +
        '<span class="discret">' + esc(a.detail) + '</span></span>' + etat + '</a></li>';
    }).join("") + '</ul>';
  }

  // ---------- Écran : exercice à compléter ----------
  // Les réponses en cours sont gardées sur l'appareil : l'élève peut quitter et reprendre.
  function ecranExercice(code) {
    var ex = exercices[code];
    if (!ex) {
      rendre('<section class="carte info"><h2>Exercice indisponible</h2><a class="btn" href="#/">Voir tous les dossiers</a></section>', "accueil");
      return;
    }
    var etat = lireObjet(CLE_BROUILLONS)[code] || { valeurs: {}, premier: null };
    afficherExercice(ex, etat, null, false);
  }

  function afficherExercice(ex, etat, resultat, corrige) {
    var reussi = resultat && resultat.bonnes === resultat.total;
    var fini = corrige || reussi;
    var docs = '<p>' + esc(ex.contexte) + '</p>' + EXO.documents(ex);
    var h = '<div class="exo-grille"><section class="carte exo-docs"><a href="#/dossier/' + ex.dossier + '" class="lien-retour">← Dossier ' + dossiers[ex.dossier].numero + '</a>' +
      '<p class="surtitre">Exercice ' + ex.numero + ' · ' + esc(EXO.NIVEAUX[ex.niveau]) + '</p><h1>' + esc(ex.titre) + '</h1>' +
      docs + '</section><section class="carte exo-travail">';
    if (resultat) {
      var p = etat.premier.bonnes / etat.premier.total;
      h += '<div id="bilan-exercice"><div class="score ' + (p >= REF.seuil ? 'ok' : 'ko') + '"><span class="score-chiffre">' + etat.premier.bonnes + ' / ' + etat.premier.total + '</span>' +
        '<span class="score-pct">' + pct(p) + '</span></div><p class="regle">C\'est ton score à la première vérification : c\'est lui qui est enregistré.</p>' +
        '<p>' + (reussi ? '<strong class="vert">Tout est juste, bravo !</strong>' :
          corrige ? 'Voici le corrigé : les bonnes réponses sont écrites sous tes erreurs.' :
          'Il reste ' + pluriel(resultat.total - resultat.bonnes, 'case', 'cases') + ' à corriger. Essaie encore avant de regarder le corrigé.') +
        '</p>' + (fini ? '' : '<button type="button" class="btn" id="premiere-erreur">Aller à la première erreur</button>') + '</div>';
    }
    h += EXO.parties(ex, { valeurs: etat.valeurs, resultat: resultat, corrige: fini }) + '<div class="actions">';
    if (!fini) {
      h += '<button class="btn principal" id="verifier">' + (resultat ? 'Vérifier à nouveau' : 'Vérifier mes réponses') + '</button>' +
        (resultat || etat.premier ? '<button class="btn" id="corrige">Voir le corrigé</button>' : '');
    } else {
      var liste = exercicesDuDossier(ex.dossier), suivant = liste[liste.indexOf(ex.id) + 1];
      h += (suivant ? '<a class="btn principal" href="#/exercice/' + suivant + '">Exercice suivant</a>' : '') +
        '<button class="btn" id="refaire-exercice">Refaire cet exercice</button>' +
        '<a class="btn" href="#/dossier/' + ex.dossier + '">Retour au dossier ' + dossiers[ex.dossier].numero + '</a>';
    }
    h += '</div></section></div>' +
      '<div class="barre-exo"><button type="button" class="btn" id="voir-docs">📄 Revoir les documents</button><span id="compteur-cases"></span></div>' +
      '<dialog class="feuille" id="docs" aria-labelledby="docs-titre"><div class="feuille-tete"><h2 id="docs-titre">Les documents</h2>' +
      '<button type="button" class="btn" id="fermer-docs">Fermer</button></div><div class="feuille-corps">' + docs + '</div></dialog>';
    rendre(h, "", "concentre");
    if (resultat) document.getElementById("bilan-exercice").scrollIntoView({ block: "center" });

    // Les documents s'ouvrent par-dessus l'exercice : l'élève ne perd pas sa place.
    var feuille = document.getElementById("docs");
    clic("voir-docs", function () {
      if (feuille.showModal) feuille.showModal(); else window.scrollTo(0, 0); // anciens navigateurs
    });
    clic("fermer-docs", function () { feuille.close(); });
    feuille.addEventListener("click", function (ev) { if (ev.target === feuille) feuille.close(); });
    clic("premiere-erreur", function () {
      var c = app.querySelector("[data-case].ko, [data-case].vide");
      c.scrollIntoView({ block: "center" });
      c.focus({ preventScroll: true });
    });
    var aRemplir = EXO.cases(ex).filter(function (x) { return x.c.r !== null; }).length;
    function compter() {
      var n = Object.keys(etat.valeurs).filter(function (k) { return String(etat.valeurs[k]).trim() !== ""; }).length;
      document.getElementById("compteur-cases").textContent = fini ? "" : Math.min(n, aRemplir) + " / " + aRemplir + " cases";
    }
    compter();

    var champs = Array.prototype.slice.call(app.querySelectorAll("[data-case]"));
    champs.forEach(function (champ, i) {
      champ.addEventListener(champ.tagName === "SELECT" ? "change" : "input", function () {
        etat.valeurs[champ.getAttribute("data-case")] = champ.value;
        garder(CLE_BROUILLONS, ex.id, etat);
        compter();
      });
      // Touche Entrée (« Suivant » sur le clavier du téléphone) : case suivante
      champ.setAttribute("enterkeyhint", "next");
      champ.addEventListener("keydown", function (ev) {
        if (ev.key !== "Enter" || champ.tagName === "SELECT") return;
        ev.preventDefault();
        (champs.slice(i + 1).filter(function (c) { return !c.readOnly && !c.disabled; })[0] || document.getElementById("verifier")).focus();
      });
    });
    clic("verifier", function () {
      var res = EXO.verifier(ex, etat.valeurs);
      if (res.vides && !etat.premier && !confirm("Il reste " + pluriel(res.vides, "case vide", "cases vides") + ". Une case vide compte comme fausse. Vérifier quand même ?")) return;
      if (!etat.premier) {
        etat.premier = { bonnes: res.bonnes, total: res.total };
        enregistrerExercice(ex, res);
      }
      garder(CLE_BROUILLONS, ex.id, res.bonnes === res.total ? null : etat);
      afficherExercice(ex, etat, res, false);
    });
    clic("corrige", function () {
      garder(CLE_BROUILLONS, ex.id, null);
      afficherExercice(ex, etat, EXO.verifier(ex, etat.valeurs), true);
    });
    clic("refaire-exercice", function () {
      garder(CLE_BROUILLONS, ex.id, null);
      ecranExercice(ex.id);
    });
  }

  function enregistrerExercice(ex, res) {
    var parCompetence = {};
    parCompetence[ex.competence] = { total: res.total, bonnes: res.bonnes };
    var d = lire();
    d.tentatives.push({
      date: new Date().toISOString(), mode: "exercice", serie: ex.id, total: res.total, bonnes: res.bonnes, parCompetence: parCompetence,
      reponses: res.parties.map(function (p, i) { return { id: ex.id + "-P" + (i + 1), ok: p.bonnes === p.total }; })
    });
    ecrire(d);
  }

  function blocSituation(code, ouvert) {
    var cas = CAS[code];
    var h = '<details class="situation" id="situation"' + (ouvert ? ' open' : '') + '>' +
      '<summary>📋 La situation · ' + esc(cas.entreprise) + '</summary>' +
      '<p>' + esc(cas.contexte) + '</p><dl class="donnees">';
    cas.donnees.forEach(function (d) {
      var val = Array.isArray(d[1])
        ? '<ul>' + d[1].map(function (x) { return '<li>' + esc(x) + '</li>'; }).join("") + '</ul>'
        : esc(d[1]);
      h += '<div><dt>' + esc(d[0]) + '</dt><dd>' + val + '</dd></div>';
    });
    return h + '</dl></details>';
  }

  // ---------- Écran : quiz ----------
  var quiz = null;

  function preparerQuiz(code) {
    var liste;
    if (/^ERREURS/.test(code)) {
      // Refaire ses erreurs : 20 questions au plus, dans l'ordre du livre ; celles d'une même entreprise se suivent
      var rang = function (q) { return DOSSIERS.indexOf(dossiers[q.dossier]); };
      liste = questionsRatees(code.split("-")[1]).sort(function (a, b) {
        return rang(a) - rang(b) || (a.serie < b.serie ? -1 : a.serie > b.serie ? 1 : a.id < b.id ? -1 : 1);
      }).slice(0, TAILLE_BAC);
    } else if (code === "BAC") {
      // Tirage proportionnel au nombre de questions publiées de chaque activité
      var parAct = {};
      questionsPubliees.forEach(function (q) {
        var a = dossiers[q.dossier].activite;
        (parAct[a] = parAct[a] || []).push(q);
      });
      var n = Math.min(TAILLE_BAC, questionsPubliees.length);
      var acts = Object.keys(parAct);
      var quotas = {}, attribue = 0;
      acts.forEach(function (a) {
        quotas[a] = Math.floor(n * parAct[a].length / questionsPubliees.length);
        attribue += quotas[a];
      });
      var reste = melanger(acts);
      for (var i = 0; attribue < n; i = (i + 1) % reste.length) {
        if (quotas[reste[i]] < parAct[reste[i]].length) { quotas[reste[i]]++; attribue++; }
      }
      liste = [];
      acts.forEach(function (a) { liste = liste.concat(melanger(parAct[a]).slice(0, quotas[a])); });
      liste = melanger(liste);
    } else if (estEntreprise(code)) {
      // QCM en entreprise : on garde l'ordre des questions, qui suivent la situation de l'entreprise
      if (!qcmEntreprises[code]) return null;
      liste = qcmEntreprises[code].slice();
    } else {
      if (!series[code]) return null;
      liste = melanger(series[code]);
    }
    return {
      code: code,
      situationOuverte: true,
      situationNouvelle: true,
      questions: liste.map(function (q) {
        var ordre = melanger([0, 1, 2, 3]);
        return { q: q, ordre: ordre };
      }),
      index: 0,
      reponses: [],
      repondu: false
    };
  }

  // Une sauvegarde est reprise seulement si toutes ses questions existent encore, à l'identique.
  function sauvegardeValable(code, x) {
    if (!x || !Array.isArray(x.questions) || !Array.isArray(x.reponses) || !x.reponses.length) return false;
    var attendu = series[code] || qcmEntreprises[code];
    if (attendu ? attendu.length !== x.questions.length : !/^(BAC|ERREURS)/.test(code)) return false;
    return x.questions.every(function (y) { var q = parId[y.id]; return q && q.choix && visible(q); });
  }
  function sauverQuiz() {
    garder(CLE_QCM, quiz.code, { reponses: quiz.reponses, questions: quiz.questions.map(function (x) { return { id: x.q.id, ordre: x.ordre }; }) });
  }
  function reprendreQuiz(code) {
    var x = lireObjet(CLE_QCM)[code];
    if (!sauvegardeValable(code, x)) return null;
    return { code: code, situationOuverte: true, situationNouvelle: true, reprise: true, repondu: false, reponses: x.reponses, index: x.reponses.length,
      questions: x.questions.map(function (y) { return { q: parId[y.id], ordre: y.ordre }; }) };
  }

  function ecranQuiz(code) {
    if (!quiz || quiz.code !== code || quiz.termine) {
      quiz = reprendreQuiz(code) || preparerQuiz(code);
      if (!quiz || quiz.questions.length === 0) {
        quiz = null;
        if (/^ERREURS/.test(code)) rendre('<section class="carte info"><h2>Aucune erreur à refaire</h2><p>Toutes tes dernières réponses sont justes.</p><a class="btn" href="#/">Voir les dossiers</a></section>', "revoir");
        else rendre('<section class="carte info"><h2>Série indisponible</h2><p>Cette série n\'est pas disponible.</p><a class="btn" href="#/">Retour à l\'accueil</a></section>', "accueil");
        return;
      }
    }
    if (quiz.index >= quiz.questions.length) return terminerQuiz();
    afficherQuestion();
  }

  function afficherQuestion() {
    var item = quiz.questions[quiz.index];
    var q = item.q;
    var n = quiz.questions.length;
    var melange = quiz.code === "BAC" || /^ERREURS/.test(quiz.code); // questions de plusieurs dossiers
    var sortie = quiz.code === "BAC" ? '#/' : melange ? '#/revoir' : '#/dossier/' + q.dossier;
    var h = '<section class="carte quiz">' +
      '<div class="quiz-tete"><a href="' + sortie + '" class="lien-quitter" id="quitter">✕ Quitter</a>' +
      '<span class="quiz-titre">' + esc(nomSerie(quiz.code)) + '</span>' +
      '<span class="quiz-compteur">' + (quiz.index + 1) + ' / ' + n + '</span></div>' +
      '<div class="progression"><div style="width:' + (100 * quiz.index / n) + '%"></div></div>' +
      (quiz.reprise ? '<p class="reprise">On reprend là où tu en étais. <button type="button" class="lien" id="recommencer">Recommencer au début</button></p>' : '') +
      (CAS[q.serie] ? blocSituation(q.serie, quiz.situationOuverte) : '') +
      // La notion n'est donnée qu'après la réponse : elle contient parfois la solution.
      (melange ? '<p class="surtitre">' + nomDossier(q.dossier) + '</p>' : '') +
      '<h2 class="question">' + esc(q.question) + '</h2><div class="choix" role="group" aria-label="Réponses">';
    item.ordre.forEach(function (k, pos) {
      h += '<button class="choix-btn" data-k="' + k + '"><span class="lettre">' + "ABCD"[pos] + '</span><span>' + esc(q.choix[k]) + '</span></button>';
    });
    h += '</div><div id="retour" aria-live="polite"></div></section>';
    rendre(h, "", "concentre");
    quiz.repondu = false;
    quiz.reprise = false;
    clic("recommencer", function () { garder(CLE_QCM, quiz.code, null); var c = quiz.code; quiz = null; ecranQuiz(c); });
    var situation = document.getElementById("situation");
    if (situation) situation.addEventListener("toggle", function () { quiz.situationOuverte = situation.open; });
    app.querySelectorAll(".choix-btn").forEach(function (b) {
      b.addEventListener("click", function () { repondre(parseInt(b.getAttribute("data-k"), 10)); });
    });
    // Rien à confirmer : les réponses sont déjà gardées, l'élève reprendra au même endroit.
    clic("quitter", function () { quiz = null; });
  }

  function repondre(k) {
    if (quiz.repondu) return;
    quiz.repondu = true;
    var q = quiz.questions[quiz.index].q;
    var ok = k === q.bonne;
    quiz.reponses.push({ id: q.id, ok: ok, choix: k });
    sauverQuiz();
    app.querySelectorAll(".choix-btn").forEach(function (b) {
      var bk = parseInt(b.getAttribute("data-k"), 10);
      b.disabled = true;
      if (bk === q.bonne) b.classList.add("bonne");
      else if (bk === k) b.classList.add("fausse");
    });
    var dernier = quiz.index === quiz.questions.length - 1;
    var retour = document.getElementById("retour");
    retour.innerHTML =
      '<div class="retour ' + (ok ? 'ok' : 'ko') + '">' +
      '<p class="retour-titre">' + (ok ? '✔ Bonne réponse' : '✘ Ce n\'est pas ça') + '</p>' +
      (ok ? '' : '<p><strong>Bonne réponse :</strong> ' + esc(q.choix[q.bonne]) + '</p>') +
      '<p>' + esc(q.explication) + '</p>' +
      '<p class="source">📘 ' + esc(q.notion) + ' · ' + esc(q.source) + '</p></div>' +
      '<button class="btn principal" id="suivant">' + (dernier ? 'Voir mon score' : 'Question suivante') + '</button>';
    var suivant = document.getElementById("suivant");
    suivant.focus({ preventScroll: true });
    retour.firstChild.scrollIntoView({ block: "nearest" });
    suivant.addEventListener("click", function () {
      if (dernier) return terminerQuiz();
      quiz.index++;
      // La situation est ouverte à la première question d'une entreprise, puis repliée : la question reste visible.
      // Si l'élève la rouvre, elle reste ouverte.
      var change = quiz.questions[quiz.index].q.serie !== q.serie;
      if (change) quiz.situationOuverte = true;
      else if (quiz.situationNouvelle) quiz.situationOuverte = false;
      quiz.situationNouvelle = change;
      afficherQuestion();
    });
  }

  function terminerQuiz() {
    var avant = etatDossiers();
    var parCompetence = {};
    var bonnes = 0;
    quiz.reponses.forEach(function (r) {
      var c = parId[r.id].competence;
      var e = (parCompetence[c] = parCompetence[c] || { total: 0, bonnes: 0 });
      e.total++;
      if (r.ok) { e.bonnes++; bonnes++; }
    });
    var t = {
      date: new Date().toISOString(),
      mode: quiz.code === "BAC" ? "bac" : /^ERREURS/.test(quiz.code) ? "erreurs" : (estEntreprise(quiz.code) ? "theme" : "serie"),
      serie: quiz.code,
      total: quiz.reponses.length,
      bonnes: bonnes,
      parCompetence: parCompetence,
      reponses: quiz.reponses
    };
    var d = lire();
    d.tentatives.push(t);
    ecrire(d);
    garder(CLE_QCM, quiz.code, null);
    quiz.termine = true;
    afficherBilan(t, avant);
  }

  function afficherBilan(t, avant) {
    var s = lireSuivi(), apres = s.etat;
    var p = t.bonnes / t.total, reussi = p >= REF.seuil;
    var melange = t.mode === "bac" || t.mode === "erreurs";
    var dossier = parId[t.reponses[0].id].dossier;
    var restantes = questionsRatees(t.serie.split("-")[1] && t.mode === "erreurs" ? t.serie.split("-")[1] : "").length;

    var h = '<section class="carte bilan">' +
      '<p class="surtitre">' + esc(nomSerie(t.serie)) + '</p>' +
      '<div class="score ' + (reussi ? 'ok' : 'ko') + '"><span class="score-chiffre">' + t.bonnes + ' / ' + t.total + '</span>' +
      '<span class="score-pct">' + pct(p) + '</span></div>';
    if (t.mode === "erreurs") {
      h += '<p>' + (t.bonnes ? pluriel(t.bonnes, 'erreur corrigée', 'erreurs corrigées') + '. ' : '') +
        (restantes ? 'Il reste ' + pluriel(restantes, 'question', 'questions') + ' à reprendre.' : '<strong class="vert">Tu n\'as plus aucune erreur à refaire, bravo !</strong>') + '</p>';
    } else {
      h += '<p>' + (reussi ? 'Bravo, tu atteins les 80 % !' : 'Il faut 80 % pour réussir. Lis tes erreurs ci-dessous, puis recommence.') + '</p>';
    }
    if (t.mode === "serie") {
      h += apres[dossier].valide ? '<p><strong class="vert">' + (avant[dossier].valide ? '✔ Dossier ' : '🎉 Bravo, tu viens de valider le dossier ') + dossiers[dossier].numero + (avant[dossier].valide ? ' validé' : '') + '</strong></p>' :
        reussi ? '<p>Encore une série à réussir pour valider le dossier ' + dossiers[dossier].numero + '.</p>' : '';
    } else if (t.mode !== "erreurs") {
      h += '<p class="regle">' + (t.mode === "bac" ? 'L\'entraînement bac ne compte pas pour valider les dossiers.' : 'Les QCM en entreprise ne comptent pas pour valider le dossier.') +
        (t.bonnes < t.total ? ' Tes erreurs s\'ajoutent à « À revoir ».' : '') + '</p>';
    }

    // Boutons : la suite logique d'abord
    var actions = [];
    function lien(href, texte, id) { actions.push('<a class="btn' + (actions.length ? '' : ' principal') + '" href="' + esc(href) + '"' + (id ? ' id="' + id + '"' : '') + '>' + esc(texte) + '</a>'); }
    if (t.mode === "erreurs") {
      if (restantes) lien("#/quiz/" + t.serie, "Refaire les erreurs restantes", "refaire");
      lien("#/", "Voir les dossiers");
    } else if (t.mode === "bac") {
      if (t.bonnes < t.total) lien("#/quiz/ERREURS", "Refaire mes erreurs");
      lien("#/quiz/BAC", "Nouveau tirage", "refaire");
      lien("#/", "Accueil");
    } else {
      var liste = activitesDuDossier(dossier, s), codes = liste.map(function (a) { return a.code; });
      var suite = t.mode === "serie" ? suiteDuDossier(dossier, s) : liste[codes.indexOf(t.serie) + 1];
      var refaire = t.mode === "serie" ? "Refaire la série" : "Refaire ce QCM";
      if (!reussi) lien("#/quiz/" + t.serie, refaire, "refaire");
      if (suite && suite.code !== t.serie) lien(suite.lien, suite.type === "serie" ? "Passer à la " + suite.nom.toLowerCase().replace(/.$/, suite.numero) : "Continuer : " + nomActivite(suite));
      if (reussi) lien("#/quiz/" + t.serie, refaire, "refaire");
      lien("#/dossier/" + dossier, "Retour au dossier " + dossiers[dossier].numero);
    }
    h += '<div class="actions">' + actions.join("") + '</div></section>';

    if (melange) {
      var parDossier = {};
      t.reponses.forEach(function (r) {
        var c = parId[r.id].dossier;
        var x = (parDossier[c] = parDossier[c] || { total: 0, bonnes: 0 });
        x.total++;
        if (r.ok) x.bonnes++;
      });
      h += '<section class="carte"><h2>Par dossier</h2><ul class="competences">';
      DOSSIERS.forEach(function (d) {
        var r = parDossier[d.code];
        if (r) h += '<li><a href="#/dossier/' + d.code + '"><span class="code">Dossier ' + d.numero + '</span> ' + esc(d.titre) + '</a>' +
          '<span class="badge ' + (r.bonnes / r.total >= REF.seuil ? 'ok' : 'ko') + '">' + r.bonnes + '/' + r.total + '</span></li>';
      });
      h += '</ul></section>';
    }

    var erreurs = t.reponses.filter(function (r) { return !r.ok; });
    if (erreurs.length) {
      h += '<section class="carte"><h2>' + (erreurs.length > 1 ? 'Tes ' + erreurs.length + ' erreurs' : 'Ton erreur') + '</h2><ul class="revoir">';
      erreurs.forEach(function (r) {
        var q = parId[r.id];
        h += '<li><p class="notion">' + (melange ? '<span class="code">' + nomDossier(q.dossier) + '</span> ' : '') + esc(q.question) + '</p>' +
          (r.choix === undefined ? '' : '<p class="ta-reponse">✘ Ta réponse : ' + esc(q.choix[r.choix]) + '</p>') +
          '<p class="bonne-reponse">✔ Bonne réponse : ' + esc(q.choix[q.bonne]) + '</p>' +
          '<p>' + esc(q.explication) + '</p><p class="source">📘 ' + esc(q.notion) + ' · ' + esc(q.source) + '</p></li>';
      });
      h += '</ul></section>';
    }
    rendre(h, "");
    // Le lien pointe vers l'adresse actuelle : on relance le quiz à la main.
    clic("refaire", function (ev) {
      ev.preventDefault();
      quiz = null;
      ecranQuiz(t.serie);
    });
  }

  // ---------- Écran : à revoir ----------
  function ecranRevoir() {
    var parDossier = notionsARevoir();
    var nb = questionsRatees().length;
    var liste = DOSSIERS.filter(function (d) { return parDossier[d.code]; });
    var h = '<section class="carte"><h1>À revoir</h1>' +
      '<p class="regle">Ce sont les notions de tes dernières erreurs. Quand tu réponds juste, la notion disparaît de la liste.</p>' +
      (nb ? '<a class="btn principal large" href="#/quiz/ERREURS">Refaire mes erreurs (' + pluriel(Math.min(nb, TAILLE_BAC), 'question', 'questions') + (nb > TAILLE_BAC ? ' sur ' + nb : '') + ')</a>' : '') + '</section>';
    if (!liste.length) {
      h += '<section class="carte info"><p>Rien à revoir pour l\'instant. ' +
        (lire().tentatives.length ? 'Bravo !' : 'Tes erreurs s\'afficheront ici après ton premier QCM.') + '</p><a class="btn" href="#/">Choisir un dossier</a></section>';
    }
    liste.forEach(function (d) {
      var n = questionsRatees(d.code).length;
      h += '<section class="carte"><p class="surtitre">Activité ' + esc(d.activite) + ' · Dossier ' + d.numero + '</p><h2>' + esc(d.titre) + '</h2><div class="notions">';
      parDossier[d.code].forEach(function (x) {
        h += '<details><summary>' + esc(x.notion) + '</summary>' +
          (x.exemple ? '<p class="discret">Erreur faite dans : ' + esc(x.exemple) + '</p>' : '') +
          '<p>' + esc(x.explication) + '</p><p class="source">📘 ' + esc(x.source) + '</p>' +
          (x.exercice ? '<p><a href="#/exercice/' + x.exercice + '">Refaire cet exercice</a></p>' : '') + '</details>';
      });
      h += '</div><div class="actions">' + (n ? '<a class="btn" href="#/quiz/ERREURS-' + d.code + '">Refaire ' + (n > 1 ? 'ces ' + Math.min(n, TAILLE_BAC) + ' questions' : 'cette question') + '</a>' : '') +
        '<a class="btn" href="#/dossier/' + d.code + '">Ouvrir le dossier ' + d.numero + '</a></div></section>';
    });
    rendre(h, "revoir");
  }

  // ---------- Écran : historique ----------
  function ecranHistorique(tout) {
    var s = lireSuivi(), d = s.tentatives.slice().reverse();
    var h = '<section class="carte"><h1>Mes résultats</h1>';
    if (d.length) {
      var compte = { serie: 0, qcm: 0, exercice: 0 }, faits = { serie: 0, qcm: 0, exercice: 0 };
      DOSSIERS.forEach(function (x) {
        activitesDuDossier(x.code, s).forEach(function (a) { compte[a.type]++; if (a.type === "serie" ? a.reussi : a.fait) faits[a.type]++; });
      });
      h += '<div class="chiffres">' + [["Dossiers validés", dossiersAvecQcm.filter(function (x) { return s.etat[x.code].valide; }).length, dossiersAvecQcm.length],
        ["Séries réussies", faits.serie, compte.serie], ["QCM faits", faits.qcm, compte.qcm], ["Exercices faits", faits.exercice, compte.exercice]].map(function (x) {
        return '<div><span>' + x[0] + '</span><strong>' + x[1] + '</strong><span> sur ' + x[2] + '</span></div>';
      }).join("") + '</div>';
    }
    h += '<p class="regle">🔒 Tes résultats sont enregistrés seulement sur cet appareil. Personne d\'autre ne les voit.</p></section>';
    if (!d.length) {
      h += '<section class="carte info"><p>Rien de fait pour l\'instant. Tes scores s\'afficheront ici.</p><a class="btn" href="#/">Choisir un dossier</a></section>';
    } else {
      h += '<section class="carte"><h2>Historique</h2><ul class="historique">';
      (tout ? d : d.slice(0, 15)).forEach(function (t) {
        var p = t.bonnes / t.total;
        // Les séries de l'ancien classement n'existent plus : pas de lien.
        var lien = exercices[t.serie] ? "#/exercice/" + t.serie : series[t.serie] || qcmEntreprises[t.serie] ? "#/quiz/" + t.serie : "";
        h += '<li><div>' + (lien ? '<a href="' + esc(lien) + '">' : '') + '<strong>' + esc(nomSerie(t.serie)) + '</strong>' + (lien ? '</a>' : '') + '<br><span class="discret">' + esc(dateFr(t.date)) + '</span></div>' +
          '<span class="badge ' + (p >= REF.seuil ? 'ok' : 'moyen') + '">' + t.bonnes + '/' + t.total + ' · ' + pct(p) + '</span></li>';
      });
      h += '</ul>' + (!tout && d.length > 15 ? '<button type="button" class="btn large" id="tout-voir">Voir les ' + d.length + ' résultats</button>' : '') + '</section>' +
        '<section class="carte"><h2>Tout effacer</h2><p>Supprime tous tes résultats de cet appareil. C\'est définitif.</p>' +
        '<button class="btn danger" id="effacer">Effacer mes résultats</button></section>';
    }
    rendre(h, "historique");
    clic("tout-voir", function () { ecranHistorique(true); });
    clic("effacer", function () {
      if (confirm("Effacer définitivement tous tes résultats sur cet appareil ?")) {
        [CLE, CLE_BROUILLONS, CLE_QCM].forEach(function (c) { localStorage.removeItem(c); });
        ecranHistorique();
      }
    });
  }

  // ---------- Routeur ----------
  function router() {
    var h = location.hash.replace(/^#/, "") || "/";
    var m = h.match(/^\/quiz\/([A-Z0-9.\-]+)$/);
    if (m) return ecranQuiz(m[1]);
    quiz = null;
    var e = h.match(/^\/exercice\/(D\d+-E\d+)$/);
    if (e) return ecranExercice(e[1]);
    var d = h.match(/^\/dossier\/(D\d+)$/);
    if (d) return ecranDossier(d[1]);
    if (h === "/revoir") return ecranRevoir();
    if (h === "/historique") return ecranHistorique();
    return ecranAccueil();
  }
  // En revenant sur l'accueil ou un dossier, l'élève retrouve l'endroit où il était.
  var places = {}, adresse = location.hash;
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  window.addEventListener("hashchange", function () {
    places[adresse] = window.scrollY;
    adresse = location.hash;
    router();
    if (/^(#\/?|#\/dossier\/D\d+)?$/.test(adresse) && places[adresse]) window.scrollTo(0, places[adresse]);
  });
  document.querySelectorAll(".onglets a, .marque").forEach(function (a) {
    a.addEventListener("click", function () {
      delete places[a.getAttribute("href")];
      if (a.getAttribute("href") === location.hash) window.scrollTo(0, 0);
    });
  });
  router();

  // ---------- Installation (PWA) ----------
  var invite = null;
  var btnInstaller = document.getElementById("btn-installer");
  window.addEventListener("beforeinstallprompt", function (e) {
    e.preventDefault();
    invite = e;
    btnInstaller.hidden = false;
  });
  btnInstaller.addEventListener("click", function () {
    if (!invite) return;
    invite.prompt();
    invite.userChoice.then(function () { invite = null; btnInstaller.hidden = true; });
  });
  window.addEventListener("appinstalled", function () { btnInstaller.hidden = true; });

  if ("serviceWorker" in navigator && location.protocol !== "file:") {
    navigator.serviceWorker.register("sw.js").catch(function () { /* hors ligne indisponible */ });
  }
})();
