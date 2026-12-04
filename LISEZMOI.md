# Révision Bac AGOrA — mode d'emploi

Appli de révision du **Bloc 2** (épreuve E2) pour les élèves de Terminale Bac Pro AGOrA.
Elle s'installe sur téléphone et sur ordinateur, et fonctionne **sans connexion** une fois ouverte.
Elle n'utilise **aucune IA**. Les résultats des élèves **restent sur leur appareil**, et rien n'est envoyé.

**Adresse de l'appli** : https://mamadur98.github.io/revision-bac-agora/

## Ce qu'il y a dedans

| Série | Questions | Compétences |
|---|---|---|
| Activité 2.1 · Séries A et B | 25 chacune | 2.1.1 à 2.1.5 (5 questions par compétence) |
| Activité 2.2 · Séries A et B | 30 chacune | 2.2.1 à 2.2.6 (5 questions par compétence) |
| Activité 2.3 · Séries A et B | 20 chacune | 2.3.1 et 2.3.2 (10 questions par compétence) |
| Entraînement bac | 20 | Tirage au hasard dans toutes les séries, nouveau à chaque fois |

Au total, 150 questions, **toutes en ligne**. Chacune donne sa compétence, la bonne réponse, une explication et sa **source** dans vos cours (fiche élève, dossier élève, diaporama, fiche professeur ou référentiel).

**Validation d'une compétence** : l'élève doit obtenir **au moins 80 %** sur les questions de cette compétence dans **deux séries différentes** (A et B).
L'entraînement bac ne compte pas pour la validation, mais ses erreurs s'ajoutent à la liste « À revoir ».

## S'entraîner à un thème

Le bouton **« S'entraîner à un thème »** (accueil, ou onglet **Thèmes** en bas) permet à l'élève de choisir une compétence et de la travailler à fond :

- **13 thèmes** (2.1.1 à 2.3.2), **10 QCM par thème**, **10 questions par QCM** : **1 300 questions** en tout ;
- chaque QCM se passe dans **une entreprise fictive** (Vélos Rivière, Biscuiterie Lacombe, Garage Montel…). La situation et ses données sont affichées au-dessus de chaque question ;
- les entreprises et les chiffres sont **inventés**, mais les méthodes, les calculs et les règles viennent **de vos cours**. Chaque question cite sa source ;
- ces QCM servent à **s'entraîner** : ils **ne comptent pas** pour valider les compétences (seules les séries A et B comptent). Les erreurs s'ajoutent à « À revoir ».

**Choix de contenu** :

- La valorisation des stocks (CMUP, PEPS) n'est pas incluse, car le Dossier 2 manque.
- La TVA au réel simplifié (CA12, acomptes) suit votre cours D11, comme vous l'avez demandé.

## Relire les questions, avec des collègues

Toutes les questions sont publiées (séries A et B, et QCM par thème). La relecture se fait au fur et à mesure, avant le 4 janvier.

1. Ouvrez `prof/index.html` (double-clic), sur votre Mac.
2. Choisissez dans le menu **Questions** les séries A et B, ou un thème, ou un seul QCM (sa situation s'affiche au-dessus de ses questions). Pour chaque question, choisissez :
   - **Relue, OK** : la question est juste ;
   - **À corriger** + une remarque : elle reste visible en attendant la correction ;
   - **Retirer** : elle est cachée aux élèves dès la prochaine mise à jour.
3. Vos choix sont gardés dans ce navigateur. Utilisez toujours le même navigateur sur le même ordinateur.
4. Pour une mise à jour, cliquez sur **Télécharger le fichier de relecture**. Le fichier `relecture-qcm.js` arrive dans vos Téléchargements (il contient vos choix pour toutes les questions).
5. Dites à Claude : « J'ai relu, le fichier est dans mes Téléchargements. » Il corrige les questions signalées et remet l'appli en ligne.

Si un collègue relit sur son propre ordinateur, il fait la même chose et vous envoie son fichier `relecture-qcm.js`.

## Les fichiers

- `index.html`, `app.js`, `style.css` : l'appli élève.
- `data/questions.js` : les séries A et B. `data/themes.js` : les QCM par thème. `data/referentiel.js` : les compétences.
- `outils/qcm_themes/` : le programme qui fabrique `data/themes.js` (un fichier par thème). Les calculs y sont faits et vérifiés automatiquement. Pour corriger une question de thème, c'est ce programme qu'on modifie, puis on relance `python3 outils/qcm_themes/construire.py` : les statuts et remarques de relecture déjà enregistrés sont conservés.
- `prof/` : la page de relecture. Elle reste sur votre Mac, **elle n'est pas en ligne**.
- `manifest.webmanifest`, `sw.js`, `icons/` : l'installation et le fonctionnement hors ligne.

## Mises à jour

Le code est sur GitHub : https://github.com/mamadur98/revision-bac-agora (dépôt public : les questions et leurs réponses y sont lisibles).
Après une mise à jour, les élèves la reçoivent la prochaine fois qu'ils ouvrent l'appli avec une connexion.

**Installer sur téléphone** :

- Android (Chrome) : bouton « Installer l'appli » en haut de l'écran, ou menu ⋮ puis « Installer l'application ».
- iPhone (Safari) : bouton Partager, puis « Sur l'écran d'accueil ».
