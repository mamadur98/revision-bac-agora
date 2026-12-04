/* Révision Bac AGOrA — appli élève
   - Aucune IA, aucune connexion : les questions sont dans data/questions.js.
   - Toutes les questions sont publiées, sauf celles retirées par le professeur (statut « retiree »).
   - Les résultats restent sur l'appareil (localStorage), rien n'est envoyé. */
(function () {
  "use strict";

  var REF = window.REFERENTIEL;
  var TOUTES = window.QUESTIONS || [];
  var CLE = "agora-revision-resultats-v1";
  var TAILLE_BAC = 20;
  var app = document.getElementById("app");

  // ---------- Données de référence ----------
  var competences = {};      // code -> { code, intitule, activite, cours }
  var ordreCompetences = [];
  REF.activites.forEach(function (a) {
    a.competences.forEach(function (c) {
      competences[c.code] = { code: c.code, intitule: c.intitule, activite: a.code, cours: c.cours };
      ordreCompetences.push(c.code);
    });
  });

  // QCM par thème (data/themes.js) : 10 QCM par compétence, chacun sur une entreprise fictive.
  var CAS = window.CAS_THEMES || {};
  var QUESTIONS_THEMES = window.QUESTIONS_THEMES || [];

  var parId = {};
  TOUTES.forEach(function (q) { parId[q.id] = q; });
  QUESTIONS_THEMES.forEach(function (q) { parId[q.id] = q; });

  // QCM de thème publiés : questions non retirées, dans l'ordre du QCM (elles suivent la situation)
  var qcmThemes = {};
  QUESTIONS_THEMES.forEach(function (q) {
    if (q.statut === "retiree" || !CAS[q.serie]) return;
    (qcmThemes[q.serie] = qcmThemes[q.serie] || []).push(q);
  });
  function qcmDuTheme(codeComp) {
    return Object.keys(qcmThemes).filter(function (s) { return s.indexOf("T" + codeComp + "-") === 0; }).sort();
  }
  function estTheme(code) { return /^T\d/.test(code); }

  // Séries : toutes les questions sont publiées, sauf celles que le professeur a retirées (statut « retiree »).
  // Les autres statuts (a_relire, relue, a_corriger) servent seulement au suivi de la relecture côté professeur.
  var series = {};
  TOUTES.forEach(function (q) {
    (series[q.serie] = series[q.serie] || []).push(q);
  });
  var seriesPubliees = {};
  Object.keys(series).forEach(function (code) {
    var visibles = series[code].filter(function (q) { return q.statut !== "retiree"; });
    if (visibles.length) seriesPubliees[code] = visibles;
  });
  var questionsPubliees = TOUTES.filter(function (q) { return seriesPubliees[q.serie]; });

  function seriesDeActivite(codeActivite) {
    return Object.keys(series).filter(function (s) { return s.indexOf(codeActivite + "-") === 0; }).sort();
  }
  function lettreSerie(code) { return code.split("-")[1]; }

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

  // ---------- Calculs ----------
  // Pour chaque compétence : les séries (hors entraînement bac) où l'élève a eu ≥ 80 % sur ses questions
  function etatCompetences() {
    var d = lire();
    var etat = {};
    ordreCompetences.forEach(function (c) { etat[c] = { seriesReussies: {}, meilleur: {} }; });
    d.tentatives.forEach(function (t) {
      if (t.mode !== "serie") return;
      Object.keys(t.parCompetence).forEach(function (c) {
        if (!etat[c]) return;
        var r = t.parCompetence[c];
        var taux = r.total ? r.bonnes / r.total : 0;
        var e = etat[c];
        e.meilleur[t.serie] = Math.max(e.meilleur[t.serie] || 0, taux);
        if (taux >= REF.seuil) e.seriesReussies[t.serie] = true;
      });
    });
    ordreCompetences.forEach(function (c) {
      var n = Object.keys(etat[c].seriesReussies).length;
      etat[c].nbReussies = n;
      etat[c].validee = n >= REF.seriesRequises;
    });
    return etat;
  }

  function meilleurScoreSerie(code, tentatives) {
    var best = null;
    (tentatives || lire().tentatives).forEach(function (t) {
      if (t.mode !== "bac" && t.serie === code) {
        var p = t.bonnes / t.total;
        if (best === null || p > best) best = p;
      }
    });
    return best;
  }

  // Dernière réponse connue à chaque question (toutes tentatives, y compris entraînement bac)
  function derniereReponseParQuestion() {
    var der = {};
    lire().tentatives.forEach(function (t) {
      (t.reponses || []).forEach(function (r) { der[r.id] = { ok: r.ok, date: t.date }; });
    });
    return der;
  }

  function notionsARevoir() {
    var der = derniereReponseParQuestion();
    var parComp = {};
    Object.keys(der).forEach(function (id) {
      if (der[id].ok) return;
      var q = parId[id];
      if (!q) return;
      var liste = (parComp[q.competence] = parComp[q.competence] || []);
      var cle = q.notion + "|" + q.source;
      if (!liste.some(function (x) { return x.cle === cle; })) {
        liste.push({ cle: cle, notion: q.notion, source: q.source, explication: q.explication,
          exemple: estTheme(q.serie) ? nomSerie(q.serie) : "" });
      }
    });
    return parComp;
  }

  // ---------- Outils ----------
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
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
  function pct(p) { return Math.round(p * 100) + " %"; }
  function dateFr(iso) {
    var d = new Date(iso);
    return d.toLocaleDateString("fr-FR", { day: "numeric", month: "short", year: "numeric" }) +
      " · " + d.toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" });
  }
  function nomSerie(code) {
    if (code === "BAC") return "Entraînement bac";
    if (estTheme(code)) {
      var morceaux = code.slice(1).split("-");
      return "Thème " + morceaux[0] + " · QCM " + parseInt(morceaux[1], 10) + (CAS[code] ? " · " + CAS[code].entreprise : "");
    }
    return "Activité " + code.split("-")[0] + " · Série " + lettreSerie(code);
  }
  function badge(e) {
    if (e.validee) return '<span class="badge ok">Validée</span>';
    if (e.nbReussies === 1) return '<span class="badge moyen">1 série sur 2</span>';
    return '<span class="badge neutre">À travailler</span>';
  }
  function majOnglets(nom) {
    document.querySelectorAll(".onglets a").forEach(function (a) {
      a.classList.toggle("actif", a.getAttribute("data-onglet") === nom);
    });
  }
  function rendre(html, onglet) {
    majOnglets(onglet);
    app.innerHTML = html;
    window.scrollTo(0, 0);
    app.focus({ preventScroll: true });
  }

  // ---------- Écran : accueil ----------
  function ecranAccueil() {
    var etat = etatCompetences();
    var nbValidees = ordreCompetences.filter(function (c) { return etat[c].validee; }).length;
    var total = ordreCompetences.length;
    var aucune = questionsPubliees.length === 0;

    var h = '<section class="carte hero">' +
      '<p class="surtitre">Bloc ' + esc(REF.bloc.code) + ' · ' + esc(REF.bloc.epreuve) + '</p>' +
      '<h1>' + esc(REF.bloc.intitule) + '</h1>' +
      '<div class="jauge" role="img" aria-label="' + nbValidees + ' compétences validées sur ' + total + '">' +
      '<div class="jauge-barre" style="width:' + (100 * nbValidees / total) + '%"></div></div>' +
      '<p class="jauge-texte"><strong>' + nbValidees + '</strong> compétence' + (nbValidees > 1 ? 's' : '') +
      ' validée' + (nbValidees > 1 ? 's' : '') + ' sur ' + total + '</p>' +
      '<p class="regle">Une compétence est validée quand tu obtiens au moins 80 % sur ses questions dans deux séries différentes.</p>' +
      '</section>';

    if (aucune) {
      h += '<section class="carte info"><h2>Pas encore de QCM</h2><p>Ton professeur n\'a pas encore publié de série. Reviens plus tard !</p></section>';
    } else {
      var nbBac = Math.min(TAILLE_BAC, questionsPubliees.length);
      h += '<section class="carte bac">' +
        '<div><h2>Entraînement bac</h2><p>' + nbBac + ' questions tirées au hasard dans toutes les séries publiées du Bloc 2, pour t\'entraîner à l\'épreuve. Un nouveau tirage à chaque fois.</p></div>' +
        '<a class="btn principal" href="#/quiz/BAC">Commencer</a></section>';
    }
    if (Object.keys(qcmThemes).length) {
      h += '<section class="carte theme-appel">' +
        '<div><h2>S\'entraîner à un thème</h2><p>Choisis une compétence et travaille-la à fond : 10 QCM de 10 questions par thème, chacun sur une entreprise.</p></div>' +
        '<a class="btn principal" href="#/themes">Choisir un thème</a></section>';
    }

    REF.activites.forEach(function (a) {
      h += '<section class="carte activite"><p class="surtitre">Activité ' + esc(a.code) + '</p><h2>' + esc(a.intitule) + '</h2>';
      var codes = seriesDeActivite(a.code);
      h += '<div class="series">';
      codes.forEach(function (s) {
        var pub = !!seriesPubliees[s];
        var best = meilleurScoreSerie(s);
        if (pub) {
          h += '<a class="serie" href="#/quiz/' + esc(s) + '">' +
            '<span class="serie-nom">Série ' + esc(lettreSerie(s)) + '</span>' +
            '<span class="serie-info">' + seriesPubliees[s].length + ' questions</span>' +
            '<span class="serie-score">' + (best === null ? 'Pas encore faite' : 'Meilleur : ' + pct(best)) + '</span></a>';
        } else {
          h += '<div class="serie verrou" aria-disabled="true"><span class="serie-nom">Série ' + esc(lettreSerie(s)) + '</span>' +
            '<span class="serie-info">Bientôt disponible</span></div>';
        }
      });
      h += '</div><ul class="competences">';
      a.competences.forEach(function (c) {
        h += '<li><div><span class="code">' + esc(c.code) + '</span> ' + esc(c.intitule) + '</div>' + badge(etat[c.code]) + '</li>';
      });
      h += '</ul></section>';
    });

    h += '<p class="note-vie-privee">🔒 Tes résultats restent sur cet appareil. Rien n\'est envoyé sur Internet.</p>';
    rendre(h, "accueil");
  }

  // ---------- Écrans : s'entraîner à un thème ----------
  var NOTE_FICTIVES = 'Les entreprises de ces QCM sont inventées pour t\'entraîner. Les méthodes, les calculs et les règles sont ceux de ton cours : chaque correction te dit où les revoir.';

  function ecranThemes() {
    var tentatives = lire().tentatives;
    var h = '<section class="carte"><h1>S\'entraîner à un thème</h1>' +
      '<p>Choisis la compétence que tu veux travailler. Chaque thème contient 10 QCM de 10 questions, chacun sur une entreprise différente.</p>' +
      '<p class="regle">' + NOTE_FICTIVES + '</p></section>';
    REF.activites.forEach(function (a) {
      h += '<section class="carte"><p class="surtitre">Activité ' + esc(a.code) + '</p><h2>' + esc(a.intitule) + '</h2><div class="liste-themes">';
      a.competences.forEach(function (c) {
        var qcm = qcmDuTheme(c.code);
        if (!qcm.length) return;
        var faits = qcm.filter(function (s) { return meilleurScoreSerie(s, tentatives) !== null; }).length;
        h += '<a class="theme-lien" href="#/theme/' + esc(c.code) + '">' +
          '<span class="theme-texte"><span class="code">' + esc(c.code) + '</span> ' + esc(c.intitule) + '</span>' +
          '<span class="theme-info">' + qcm.length + ' QCM · ' + (faits ? faits + ' fait' + (faits > 1 ? 's' : '') : 'aucun fait') + '</span></a>';
      });
      h += '</div></section>';
    });
    rendre(h, "themes");
  }

  function ecranTheme(codeComp) {
    var comp = competences[codeComp];
    var qcm = qcmDuTheme(codeComp);
    if (!comp || !qcm.length) {
      rendre('<section class="carte info"><h2>Thème introuvable</h2><a class="btn" href="#/themes">Voir tous les thèmes</a></section>', "themes");
      return;
    }
    var tentatives = lire().tentatives;
    var h = '<section class="carte"><a href="#/themes" class="lien-retour">← Tous les thèmes</a>' +
      '<p class="surtitre">Thème ' + esc(codeComp) + ' · Activité ' + esc(comp.activite) + '</p>' +
      '<h1>' + esc(comp.intitule) + '</h1>' +
      '<p class="regle">' + NOTE_FICTIVES + '</p>' +
      '<p class="regle">Ces QCM servent à t\'entraîner : ils ne comptent pas pour valider la compétence (ce sont les séries A et B de l\'accueil qui comptent). Tes erreurs s\'ajoutent à « À revoir ».</p></section>' +
      '<div class="series series-theme">';
    qcm.forEach(function (s) {
      var cas = CAS[s];
      var best = meilleurScoreSerie(s, tentatives);
      h += '<a class="serie" href="#/quiz/' + esc(s) + '">' +
        '<span class="serie-nom">QCM ' + cas.numero + '</span>' +
        '<span class="serie-entreprise">' + esc(cas.entreprise) + '</span>' +
        '<span class="serie-info">' + esc(cas.secteur) + ' · ' + qcmThemes[s].length + ' questions</span>' +
        '<span class="serie-score">' + (best === null ? 'Pas encore fait' : 'Meilleur : ' + pct(best)) + '</span></a>';
    });
    h += '</div>';
    rendre(h, "themes");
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
    if (code === "BAC") {
      // Tirage proportionnel au nombre de questions publiées de chaque activité
      var parAct = {};
      questionsPubliees.forEach(function (q) {
        var a = competences[q.competence].activite;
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
    } else if (estTheme(code)) {
      // QCM de thème : on garde l'ordre des questions, qui suivent la situation de l'entreprise
      if (!qcmThemes[code]) return null;
      liste = qcmThemes[code].slice();
    } else {
      if (!seriesPubliees[code]) return null;
      liste = melanger(seriesPubliees[code]);
    }
    return {
      code: code,
      situationOuverte: true,
      questions: liste.map(function (q) {
        var ordre = melanger([0, 1, 2, 3]);
        return { q: q, ordre: ordre };
      }),
      index: 0,
      reponses: [],
      repondu: false
    };
  }

  function ecranQuiz(code) {
    if (!quiz || quiz.code !== code || quiz.termine) {
      quiz = preparerQuiz(code);
      if (!quiz || quiz.questions.length === 0) {
        rendre('<section class="carte info"><h2>Série indisponible</h2><p>Cette série n\'est pas disponible.</p><a class="btn" href="#/">Retour à l\'accueil</a></section>', "accueil");
        return;
      }
    }
    afficherQuestion();
  }

  function afficherQuestion() {
    var item = quiz.questions[quiz.index];
    var q = item.q;
    var n = quiz.questions.length;
    var comp = competences[q.competence];
    var theme = estTheme(quiz.code);
    var sortie = theme ? '#/theme/' + esc(q.competence) : '#/';
    var h = '<section class="carte quiz">' +
      '<div class="quiz-tete"><a href="' + sortie + '" class="lien-quitter" id="quitter">✕ Quitter</a>' +
      '<span class="quiz-titre">' + esc(nomSerie(quiz.code)) + '</span>' +
      '<span class="quiz-compteur">' + (quiz.index + 1) + ' / ' + n + '</span></div>' +
      '<div class="progression"><div style="width:' + (100 * quiz.index / n) + '%"></div></div>' +
      (theme ? blocSituation(quiz.code, quiz.situationOuverte) : '') +
      '<p class="surtitre">Compétence ' + esc(comp.code) + ' · ' + esc(q.notion) + '</p>' +
      '<h2 class="question">' + esc(q.question) + '</h2><div class="choix" role="group" aria-label="Réponses">';
    item.ordre.forEach(function (k, pos) {
      h += '<button class="choix-btn" data-k="' + k + '"><span class="lettre">' + "ABCD"[pos] + '</span><span>' + esc(q.choix[k]) + '</span></button>';
    });
    h += '</div><div id="retour" aria-live="polite"></div></section>';
    rendre(h, "");
    quiz.repondu = false;
    var situation = document.getElementById("situation");
    if (situation) situation.addEventListener("toggle", function () { quiz.situationOuverte = situation.open; });
    app.querySelectorAll(".choix-btn").forEach(function (b) {
      b.addEventListener("click", function () { repondre(parseInt(b.getAttribute("data-k"), 10)); });
    });
    document.getElementById("quitter").addEventListener("click", function (ev) {
      if (quiz.reponses.length > 0 && !confirm("Quitter la série ? Tes réponses ne seront pas enregistrées.")) ev.preventDefault();
      else quiz = null;
    });
  }

  function repondre(k) {
    if (quiz.repondu) return;
    quiz.repondu = true;
    var q = quiz.questions[quiz.index].q;
    var ok = k === q.bonne;
    quiz.reponses.push({ id: q.id, ok: ok });
    app.querySelectorAll(".choix-btn").forEach(function (b) {
      var bk = parseInt(b.getAttribute("data-k"), 10);
      b.disabled = true;
      if (bk === q.bonne) b.classList.add("bonne");
      else if (bk === k) b.classList.add("fausse");
    });
    var dernier = quiz.index === quiz.questions.length - 1;
    document.getElementById("retour").innerHTML =
      '<div class="retour ' + (ok ? 'ok' : 'ko') + '">' +
      '<p class="retour-titre">' + (ok ? '✔ Bonne réponse' : '✘ Ce n\'est pas ça') + '</p>' +
      (ok ? '' : '<p><strong>Bonne réponse :</strong> ' + esc(q.choix[q.bonne]) + '</p>') +
      '<p>' + esc(q.explication) + '</p>' +
      '<p class="source">📘 À revoir dans : ' + esc(q.source) + '</p></div>' +
      '<button class="btn principal" id="suivant">' + (dernier ? 'Voir mon score' : 'Question suivante') + '</button>';
    var suivant = document.getElementById("suivant");
    suivant.focus();
    suivant.addEventListener("click", function () {
      if (dernier) terminerQuiz();
      else { quiz.index++; afficherQuestion(); }
    });
  }

  function terminerQuiz() {
    var avant = etatCompetences();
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
      mode: quiz.code === "BAC" ? "bac" : (estTheme(quiz.code) ? "theme" : "serie"),
      serie: quiz.code,
      total: quiz.reponses.length,
      bonnes: bonnes,
      parCompetence: parCompetence,
      reponses: quiz.reponses
    };
    var d = lire();
    d.tentatives.push(t);
    ecrire(d);
    quiz.termine = true;
    afficherBilan(t, avant);
  }

  function afficherBilan(t, avant) {
    var apres = etatCompetences();
    var p = t.bonnes / t.total;
    var h = '<section class="carte bilan">' +
      '<p class="surtitre">' + esc(nomSerie(t.serie)) + '</p>' +
      '<div class="score ' + (p >= REF.seuil ? 'ok' : 'ko') + '"><span class="score-chiffre">' + t.bonnes + ' / ' + t.total + '</span>' +
      '<span class="score-pct">' + pct(p) + '</span></div>' +
      '<p>' + (p >= REF.seuil ? 'Bravo, tu atteins les 80 % !' : 'Il faut 80 % pour réussir. Revois les notions ci-dessous puis recommence.') + '</p>';
    if (t.mode === "bac") h += '<p class="regle">L\'entraînement bac ne compte pas pour valider les compétences, mais tes erreurs s\'ajoutent à « À revoir ».</p>';
    if (t.mode === "theme") h += '<p class="regle">Les QCM de thème servent à t\'entraîner : ils ne comptent pas pour valider la compétence, mais tes erreurs s\'ajoutent à « À revoir ».</p>';
    h += '</section>';

    h += '<section class="carte"><h2>Par compétence</h2><ul class="competences">';
    ordreCompetences.forEach(function (c) {
      var r = t.parCompetence[c];
      if (!r) return;
      var ok = r.bonnes / r.total >= REF.seuil;
      var nouvelle = apres[c].validee && !avant[c].validee;
      h += '<li><div><span class="code">' + esc(c) + '</span> ' + esc(competences[c].intitule) +
        (nouvelle ? '<br><strong class="vert">🎉 Compétence validée !</strong>' : '') + '</div>' +
        '<span class="badge ' + (ok ? 'ok' : 'ko') + '">' + r.bonnes + '/' + r.total + '</span></li>';
    });
    h += '</ul></section>';

    var erreurs = t.reponses.filter(function (r) { return !r.ok; }).map(function (r) { return parId[r.id]; });
    if (erreurs.length) {
      h += '<section class="carte"><h2>Notions à revoir</h2><ul class="revoir">';
      var vu = {};
      erreurs.forEach(function (q) {
        var cle = q.notion + "|" + q.source;
        if (vu[cle]) return;
        vu[cle] = true;
        h += '<li><p class="notion"><span class="code">' + esc(q.competence) + '</span> ' + esc(q.notion) + '</p>' +
          '<p class="source">📘 ' + esc(q.source) + '</p></li>';
      });
      h += '</ul></section>';
    }

    if (t.mode === "theme") {
      var comp = parId[t.reponses[0].id].competence;
      var liste = qcmDuTheme(comp);
      var suivant = liste[liste.indexOf(t.serie) + 1];
      h += '<div class="actions">' +
        (suivant ? '<a class="btn principal" href="#/quiz/' + esc(suivant) + '">QCM suivant : ' + esc(CAS[suivant].entreprise) + '</a>' : '') +
        '<a class="btn' + (suivant ? '' : ' principal') + '" href="#/quiz/' + esc(t.serie) + '" id="refaire">Refaire ce QCM</a>' +
        '<a class="btn" href="#/theme/' + esc(comp) + '">Les 10 QCM du thème</a></div>';
    } else {
      h += '<div class="actions">' +
        (t.mode === "bac" ? '<a class="btn principal" href="#/quiz/BAC" id="refaire">Nouveau tirage</a>'
          : '<a class="btn principal" href="#/quiz/' + esc(t.serie) + '" id="refaire">Refaire la série</a>') +
        '<a class="btn" href="#/">Accueil</a></div>';
    }
    rendre(h, "");
    // Le lien pointe vers l'adresse actuelle : on relance le quiz à la main.
    document.getElementById("refaire").addEventListener("click", function (ev) {
      ev.preventDefault();
      quiz = null;
      ecranQuiz(t.serie);
    });
  }

  // ---------- Écran : à revoir ----------
  function ecranRevoir() {
    var parComp = notionsARevoir();
    var codes = ordreCompetences.filter(function (c) { return parComp[c]; });
    var h = '<section class="carte"><h1>Notions à revoir</h1>' +
      '<p class="regle">Ce sont les notions de tes dernières erreurs. Quand tu réponds juste à la question la fois suivante, la notion disparaît de la liste.</p></section>';
    if (!codes.length) {
      h += '<section class="carte info"><p>Rien à revoir pour l\'instant. ' +
        (lire().tentatives.length ? 'Bravo !' : 'Fais une série pour commencer.') + '</p></section>';
    }
    codes.forEach(function (c) {
      h += '<section class="carte"><p class="surtitre">Compétence ' + esc(c) + '</p><h2>' + esc(competences[c].intitule) + '</h2><ul class="revoir">';
      parComp[c].forEach(function (x) {
        h += '<li><p class="notion">' + esc(x.notion) + '</p>' +
          (x.exemple ? '<p class="discret">Erreur faite dans : ' + esc(x.exemple) + '</p>' : '') +
          '<p>' + esc(x.explication) + '</p><p class="source">📘 ' + esc(x.source) + '</p></li>';
      });
      h += '</ul></section>';
    });
    rendre(h, "revoir");
  }

  // ---------- Écran : historique ----------
  function ecranHistorique() {
    var d = lire();
    var h = '<section class="carte"><h1>Mes résultats</h1>' +
      '<p class="regle">🔒 Ils sont enregistrés seulement sur cet appareil, dans ce navigateur. Personne d\'autre ne les voit.</p></section>';
    if (!d.tentatives.length) {
      h += '<section class="carte info"><p>Aucune série faite pour l\'instant.</p></section>';
    } else {
      h += '<section class="carte"><ul class="historique">';
      d.tentatives.slice().reverse().forEach(function (t) {
        var p = t.bonnes / t.total;
        h += '<li><div><strong>' + esc(nomSerie(t.serie)) + '</strong><br><span class="discret">' + esc(dateFr(t.date)) + '</span></div>' +
          '<span class="badge ' + (p >= REF.seuil ? 'ok' : 'ko') + '">' + t.bonnes + '/' + t.total + ' · ' + pct(p) + '</span></li>';
      });
      h += '</ul></section>' +
        '<section class="carte"><h2>Tout effacer</h2><p>Supprime tous tes résultats de cet appareil. C\'est définitif.</p>' +
        '<button class="btn danger" id="effacer">Effacer mes résultats</button></section>';
    }
    rendre(h, "historique");
    var b = document.getElementById("effacer");
    if (b) b.addEventListener("click", function () {
      if (confirm("Effacer définitivement tous tes résultats sur cet appareil ?")) {
        localStorage.removeItem(CLE);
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
    var t = h.match(/^\/theme\/([0-9.]+)$/);
    if (t) return ecranTheme(t[1]);
    if (h === "/themes") return ecranThemes();
    if (h === "/revoir") return ecranRevoir();
    if (h === "/historique") return ecranHistorique();
    return ecranAccueil();
  }
  window.addEventListener("hashchange", router);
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
