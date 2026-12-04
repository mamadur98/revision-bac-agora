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

**Choix de contenu** :

- La valorisation des stocks (CMUP, PEPS) n'est pas incluse, car le Dossier 2 manque.
- La TVA au réel simplifié (CA12, acomptes) suit votre cours D11, comme vous l'avez demandé.

## Relire les questions, avec des collègues

Toutes les questions sont publiées. La relecture se fait au fur et à mesure, avant le 4 janvier.

1. Ouvrez `prof/index.html` (double-clic), sur votre Mac.
2. Pour chaque question, choisissez :
   - **Relue, OK** : la question est juste ;
   - **À corriger** + une remarque : elle reste visible en attendant la correction ;
   - **Retirer** : elle est cachée aux élèves dès la prochaine mise à jour.
3. Vos choix sont gardés dans ce navigateur. Utilisez toujours le même navigateur sur le même ordinateur.
4. Pour une mise à jour, cliquez sur **Télécharger le fichier de relecture**. Le fichier `questions.js` arrive dans vos Téléchargements.
5. Dites à Claude : « J'ai relu, le fichier est dans mes Téléchargements. » Il corrige les questions signalées et remet l'appli en ligne.

Si un collègue relit sur son propre ordinateur, il fait la même chose et vous envoie son fichier `questions.js`.

## Les fichiers

- `index.html`, `app.js`, `style.css` : l'appli élève.
- `data/questions.js` : les QCM. `data/referentiel.js` : les compétences.
- `prof/` : la page de relecture. Elle reste sur votre Mac, **elle n'est pas en ligne**.
- `manifest.webmanifest`, `sw.js`, `icons/` : l'installation et le fonctionnement hors ligne.

## Mises à jour

Le code est sur GitHub : https://github.com/mamadur98/revision-bac-agora (dépôt public : les questions et leurs réponses y sont lisibles).
Après une mise à jour, les élèves la reçoivent la prochaine fois qu'ils ouvrent l'appli avec une connexion.

**Installer sur téléphone** :

- Android (Chrome) : bouton « Installer l'appli » en haut de l'écran, ou menu ⋮ puis « Installer l'application ».
- iPhone (Safari) : bouton Partager, puis « Sur l'écran d'accueil ».
