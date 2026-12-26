/* Exercices à compléter : affichage, vérification et corrigé.
   Utilisé par l'appli élève (app.js) et par la page de relecture (prof/index.html).
   Les exercices eux-mêmes sont dans data/exercices.js (fichier généré).

   Une case à remplir est un objet :
     { t: "n", r: 320 }              nombre (r: null = case à laisser vide)
     { t: "c", r: "Oui", o: [...] }  liste de choix
     { t: "x", r: "texte" }          texte à taper
   « suite » : [clé, écart] = la valeur se déduit d'une autre case ; si l'élève s'est trompé avant
   mais enchaîne bien, la case est comptée juste (erreur de report).
   « lin » : [[coefficient, clé], ...] et « cste » = même principe pour un calcul à partir de plusieurs cases
   (exemple : TTC = 1 × HT + 1 × TVA). */
(function () {
  "use strict";

  function brut(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  // Même chose, avec des espaces insécables devant « : », « ? », « ! », « » »… (pas dans les réponses à choisir)
  function esc(s) { return brut(String(s).replace(/ (?=[:;?!»€%])/g, "\u00a0").replace(/« /g, "«\u00a0")); }
  function estCase(c) { return c !== null && typeof c === "object"; }
  function nombre(s) {
    var t = String(s).replace(/[\s\u00a0\u202f€%]/g, "").replace(/[−–]/g, "-").replace(",", ".");
    return /^[+-]?\d+(\.\d+)?$/.test(t) ? parseFloat(t) : NaN;
  }
  function texte(s) { return String(s).trim().toLowerCase().replace(/\s+/g, " ").replace(/[’‘]/g, "'"); }
  function reponseAffichee(c) {
    if (c.r === null) return c.t === "x" ? "" : "(vide)";
    if (c.t !== "n") return c.r;
    return (c.r % 1 && !c.d ? c.r.toFixed(2) : String(c.r)).replace("-", "−").replace(".", ",").replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f");
  }

  // Toutes les cases d'un exercice : [{ id, partie, c }]
  function cases(ex) {
    var liste = [];
    ex.parties.forEach(function (p, i) {
      p.lignes.forEach(function (l, j) {
        l.forEach(function (c, k) {
          if (estCase(c)) liste.push({ id: "P" + (i + 1) + "-" + j + "-" + k, partie: i, c: c });
        });
      });
    });
    return liste;
  }

  // Renvoie { etats: {id: ok|report|ko|vide}, bonnes, total, vides, parties: [{bonnes, total}] }
  function verifier(ex, valeurs) {
    var liste = cases(ex), etats = {}, parCle = {};
    var res = { etats: etats, bonnes: 0, total: 0, vides: 0, parties: ex.parties.map(function () { return { bonnes: 0, total: 0 }; }) };
    liste.forEach(function (x) { if (x.c.k) parCle[x.c.k] = x; });
    liste.forEach(function (x) {
      var c = x.c, v = valeurs[x.id] === undefined ? "" : String(valeurs[x.id]), vide = v.trim() === "", e;
      if (c.r === null) e = vide || nombre(v) === 0 ? "" : "ko";
      else if (vide) e = "vide";
      else if (c.t === "n") {
        e = Math.abs(nombre(v) - c.r) < (c.d ? 0.051 : 0.005) ? "ok" : "ko";
        if (e === "ko" && c.suite) {
          var avant = nombre(valeurs[parCle[c.suite[0]].id] || "");
          if (Math.abs(avant + c.suite[1] - nombre(v)) < 0.005) e = "report";
        }
        if (e === "ko" && c.lin) {
          var calcul = c.lin.reduce(function (t, x) { return t + x[0] * nombre(valeurs[parCle[x[1]].id] || ""); }, c.cste || 0);
          if (Math.abs(calcul - nombre(v)) < (c.d ? 0.051 : 0.0051)) e = "report";
        }
      } else e = [c.r].concat(c.alt || []).some(function (r) { return texte(v) === texte(r); }) ? "ok" : "ko";
      if (!e) return;
      etats[x.id] = e;
      var bon = e === "ok" || e === "report" ? 1 : 0;
      if (e === "vide") res.vides++;
      res.total++; res.bonnes += bon;
      res.parties[x.partie].total++; res.parties[x.partie].bonnes += bon;
    });
    return res;
  }

  function tableau(colonnes, lignes, cellule, empile) {
    var h = '<div class="tableau-defile"><table class="tableau' + (empile ? ' empile' : '') + '">';
    if (colonnes) h += '<thead><tr>' + colonnes.map(function (c) { return '<th scope="col">' + esc(c) + '</th>'; }).join("") + '</tr></thead>';
    return h + '<tbody>' + lignes.map(function (l, j) {
      return '<tr>' + l.map(function (c, k) {
        var nom = colonnes ? colonnes[k] : "";
        return '<td data-col="' + esc(nom) + '">' + cellule(c, j, k, nom, l) + '</td>';
      }).join("") + '</tr>';
    }).join("") + '</tbody></table></div>';
  }

  function documents(ex) {
    return (ex.documents || []).map(function (d) {
      var h = '<div class="document"><h3>' + esc(d.titre) + '</h3>';
      if (d.champs) h += '<dl class="champs">' + d.champs.map(function (c) {
        return '<div><dt>' + esc(c[0]) + '</dt><dd>' + esc(c[1]) + '</dd></div>';
      }).join("") + '</dl>';
      if (d.texte) h += d.texte.map(function (p) { return '<p>' + esc(p) + '</p>'; }).join("");
      if (d.liste) h += '<ul>' + d.liste.map(function (p) { return '<li>' + esc(p) + '</li>'; }).join("") + '</ul>';
      if (d.lignes) h += tableau(d.colonnes, d.lignes, function (c) { return esc(c); }, d.empile);
      return h + '</div>';
    }).join("");
  }

  function champ(c, id, valeur, etat, corrige, nom, signe_) {
    var fixe = corrige || etat === "ok";
    var attrs = ' id="' + id + '" data-case="' + id + '" aria-label="' + esc(nom) + '"' + (etat ? ' class="' + etat + '"' : '');
    var h;
    if (c.t === "c") {
      h = '<select' + attrs + (fixe ? ' disabled' : '') + '><option value="">…</option>' + c.o.map(function (o) {
        return '<option' + (valeur === o ? ' selected' : '') + '>' + brut(o) + '</option>';
      }).join("") + '</select>';
    } else {
      h = '<input type="text" autocomplete="off" autocapitalize="off" spellcheck="false"' + (c.t === "n" ? (signe_ ? ' data-n' : ' inputmode="decimal" data-n') : c.court === 2 ? ' data-x' : c.court ? ' data-n' : '') + attrs +
        ' value="' + esc(valeur) + '"' + (fixe ? ' readonly' : '') + '>';
    }
    var signe = { ok: "✔", ko: "✘", report: "✔ report", vide: "à remplir" }[etat];
    if (signe) h += '<span class="signe ' + etat + '">' + signe + '</span>';
    if (corrige && (etat === "ko" || etat === "vide" || etat === "report")) h += '<span class="attendu">→ ' + esc(reponseAffichee(c) || "(vide)") + '</span>';
    return h;
  }

  // options : valeurs, resultat (de verifier), corrige (true = réponses affichées), prof (true = corrigé seul)
  function parties(ex, options) {
    var valeurs = options.valeurs || {}, res = options.resultat, corrige = options.corrige, prof = options.prof;
    return ex.parties.map(function (p, i) {
      var h = '<section class="partie" id="partie-' + (i + 1) + '"><h3>' + (i + 1) + '. ' + esc(p.titre) + '</h3><p>' + esc(p.consigne) + '</p>';
      if (ex.niveau < 3 || corrige || prof) h += '<details class="coup-de-pouce"' + (ex.niveau === 1 || prof ? ' open' : '') + '><summary>💡 ' +
        (ex.niveau === 1 ? 'La méthode' : ex.niveau === 2 ? 'Un coup de pouce ?' : 'La règle du cours') + '</summary><p>' + esc(p.aide) + '</p></details>';
      // Le clavier « décimal » des téléphones n'a pas de signe moins : clavier complet si une réponse est négative.
      var negatif = p.lignes.some(function (l) { return l.some(function (c) { return estCase(c) && c.t === "n" && c.r < 0; }); });
      h += tableau(p.colonnes, p.lignes, function (c, j, k, col, ligne) {
        if (!estCase(c)) return esc(c);
        if (prof) return '<strong class="reponse">' + esc(reponseAffichee(c)) + '</strong>';
        var id = "P" + (i + 1) + "-" + j + "-" + k;
        var debut = estCase(ligne[0]) ? "ligne " + (j + 1) : ligne[0];
        return champ(c, id, valeurs[id] || "", res ? res.etats[id] : "", corrige, p.titre + ", " + col + ", " + debut, negatif);
      }, p.empile);
      if (res) {
        var s = res.parties[i];
        h += '<p class="bilan-partie ' + (s.bonnes === s.total ? 'ok' : 'ko') + '">' + s.bonnes + ' / ' + s.total +
          (s.bonnes === s.total ? ' : partie réussie' : corrige ? '' : ' : corrige les cases en rouge, puis vérifie à nouveau') + '</p>';
      }
      if (corrige || prof) h += '<div class="explication"><p><strong>Explication</strong></p><ul>' +
        p.explication.map(function (e) { return '<li>' + esc(e) + '</li>'; }).join("") +
        '</ul><p class="source">📘 À revoir dans : ' + esc(p.source) + '</p></div>';
      return h + '</section>';
    }).join("");
  }

  window.EXO = {
    NIVEAUX: { 1: "Facile, avec de l'aide", 2: "Moyen", 3: "Niveau bac" },
    cases: cases, verifier: verifier, documents: documents, parties: parties, reponse: reponseAffichee
  };
})();
