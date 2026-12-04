# Révision Bac AGOrA — mode d'emploi

Appli de révision du **Bloc 2** (épreuve E2) pour les élèves de Terminale Bac Pro AGOrA.
Elle s'installe sur téléphone et sur ordinateur, et fonctionne **sans connexion** une fois ouverte.
Elle n'utilise **aucune IA**. Les résultats des élèves **restent sur leur appareil**, et rien n'est envoyé.

## Ce qu'il y a dedans

| Série | Questions | Compétences |
|---|---|---|
| Activité 2.1 · Séries A et B | 25 chacune | 2.1.1 à 2.1.5 (5 questions par compétence) |
| Activité 2.2 · Séries A et B | 30 chacune | 2.2.1 à 2.2.6 (5 questions par compétence) |
| Activité 2.3 · Séries A et B | 20 chacune | 2.3.1 et 2.3.2 (10 questions par compétence) |
| Entraînement bac | 20 | Tirage au hasard dans les séries publiées, nouveau à chaque fois |

Au total, 150 questions. Chacune donne sa compétence, une explication et sa **source** dans vos cours (fiche élève, dossier élève, diaporama, fiche professeur ou référentiel).

**Validation** : une compétence est validée quand l'élève obtient **au moins 80 %** sur ses questions dans **deux séries différentes** (A et B).
L'entraînement bac ne compte pas pour la validation, mais ses erreurs s'ajoutent à la liste « À revoir ».

**Choix de contenu à signaler** :

- La valorisation des stocks (CMUP, PEPS) n'est pas incluse, car le Dossier 2 manque.
- La TVA au réel simplifié (CA12, acomptes) suit votre cours D11, comme vous l'avez demandé.

## Valider les QCM avant publication

1. Ouvrez `prof/index.html` (double-clic).
2. Pour chaque question, cliquez sur **Valider** ou **À corriger**, en ajoutant une remarque si besoin. Vos choix sont gardés dans ce navigateur.
3. Une série n'est visible par les élèves que si **toutes** ses questions sont validées.
4. Cliquez sur **Télécharger le fichier à publier**. Vous obtenez `questions.js` dans vos Téléchargements.
5. Remplacez `data/questions.js` par ce fichier, ou demandez à Claude de le faire et de corriger les questions marquées « À corriger ».

## Les fichiers

- `index.html`, `app.js`, `style.css` : l'appli élève.
- `data/questions.js` : les QCM. `data/referentiel.js` : les compétences.
- `prof/` : la page de validation. **Ne la mettez pas en ligne pour les élèves.**
- `manifest.webmanifest`, `sw.js`, `icons/` : l'installation et le fonctionnement hors ligne.

## Mise en ligne

Pour que les élèves installent l'appli sur leur téléphone, elle doit être en ligne à une adresse **https**, par exemple avec GitHub Pages ou Netlify (gratuits).
On met en ligne tout le dossier **sauf `prof/`**.
Après une nouvelle publication de `questions.js`, les élèves reçoivent les nouvelles séries dès qu'ils rouvrent l'appli avec une connexion.

**Installer sur téléphone** :

- Android (Chrome) : bouton « Installer l'appli » en haut de l'écran, ou menu ⋮ puis « Installer l'application ».
- iPhone (Safari) : bouton Partager, puis « Sur l'écran d'accueil ».
