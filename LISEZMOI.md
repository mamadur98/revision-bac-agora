# Révision Bac AGOrA — mode d'emploi

Appli de révision du **Bloc 2** (épreuve E2) pour les élèves de Terminale Bac Pro AGOrA.
Elle s'installe sur téléphone et sur ordinateur, et fonctionne **sans connexion** une fois ouverte.
Elle n'utilise **aucune IA**. Les résultats des élèves **restent sur leur appareil**, et rien n'est envoyé.

**Adresse de l'appli** : https://mamadur98.github.io/revision-bac-agora/

## Ce qu'il y a dedans

L'appli suit **l'ordre du livre** : l'activité, puis ses dossiers (les chapitres). Toutes les questions sont rangées dans leur dossier.

| Activité | Dossiers |
|---|---|
| 2.1 | 1 à 6 |
| 2.2 | 7 à 14 |
| 2.3 | 15 et 16 |

Dans chaque dossier, l'élève trouve (le Dossier 2 a seulement les QCM en entreprise) :

- **Les questions du cours**, en deux séries A et B : 5 questions par série (10 pour les dossiers 15 et 16). Au total, 170 questions ;
- **10 QCM en entreprise**, de 10 questions chacun : 1 600 questions au total. Chaque QCM se passe dans une entreprise fictive, dont la situation est affichée au-dessus des questions.
- **Des exercices à compléter**, plus longs que les QCM : l'élève remplit lui-même un document (fiche de stock, rapprochement bancaire, CA3, budget…). Il y en a 10 dans chacun des 16 dossiers, soit 160 exercices : 3 faciles avec la méthode affichée, 4 moyens avec un coup de pouce, 3 de niveau bac sans aide.

Les entreprises et les chiffres sont **inventés**, mais les méthodes, les calculs et les règles viennent **de vos cours**. Chaque question donne la bonne réponse, une explication et sa **source**.

**Validation d'un dossier** : l'élève doit obtenir **au moins 80 %** à la série A **et** à la série B du dossier.
Les QCM en entreprise, les exercices et l'entraînement bac (20 questions au hasard) ne comptent pas pour la validation, mais leurs erreurs s'ajoutent à la liste « À revoir ».

**Pour ne pas se perdre** :

- L'accueil propose la suite : reprendre un travail commencé, sinon la prochaine série, le prochain QCM ou le prochain exercice.
- Un QCM ou un exercice quitté en cours est gardé sur l'appareil : l'élève reprend au même endroit.
- « Refaire mes erreurs » (accueil et onglet « À revoir ») repose les questions ratées, 20 au plus à la fois. Une question réussie sort de la liste. Cela ne compte pas pour valider un dossier.
- Pendant un exercice, le bouton « Revoir les documents » les affiche par-dessus la page (sur ordinateur, ils restent à côté).
- La notion d'une question s'affiche après la réponse, car son nom donnait parfois la solution.

**Score d'un exercice** : c'est celui de la première vérification. L'élève peut ensuite corriger ses cases rouges, vérifier à nouveau, puis voir le corrigé. S'il se trompe dans un calcul mais calcule bien la suite à partir de son résultat, la suite compte comme juste (« ✔ report »). S'il quitte, ses réponses sont gardées sur son appareil.

**Choix de contenu** :

- Le Dossier 2 (coût d'achat, CMUP, PEPS) suit votre diaporama en ligne « Combien vaut notre stock ? ». Le dossier du livre « Organiser et suivre un projet » n'est pas dans l'appli, car son cours manque.
- Des exercices des Dossiers 1, 2, 7 et 8 s'inspirent de la forme des ateliers du CERPEG (https://j4.cerpeg.fr) : fiches de stock, rapprochement bancaire, lettrage. Les énoncés sont nouveaux ; les autres exercices viennent de vos cours. Le « stock théorique » du CERPEG (stock réel + commandes attendues − ventes à livrer) n'est pas utilisé : il n'est pas dans votre cours.
- La TVA au réel simplifié (CA12, acomptes) suit votre cours D11, comme vous l'avez demandé.

## Relire les questions, avec des collègues

Toutes les questions sont publiées (questions du cours et QCM en entreprise). La relecture se fait au fur et à mesure, avant le 4 janvier.

1. Ouvrez `prof/index.html` (double-clic), sur votre Mac.
2. Choisissez dans le menu **Questions** un dossier entier, ses questions du cours, ou un seul QCM en entreprise (sa situation s'affiche au-dessus de ses questions). Pour chaque question, choisissez :
   - **Relue, OK** : la question est juste ;
   - **À corriger** + une remarque : elle reste visible en attendant la correction ;
   - **Retirer** : elle est cachée aux élèves dès la prochaine mise à jour.
3. Vos choix sont gardés dans ce navigateur. Utilisez toujours le même navigateur sur le même ordinateur.
4. Pour une mise à jour, cliquez sur **Télécharger le fichier de relecture**. Le fichier `relecture-qcm.js` arrive dans vos Téléchargements (il contient vos choix pour toutes les questions).
5. Dites à Claude : « J'ai relu, le fichier est dans mes Téléchargements. » Il corrige les questions signalées et remet l'appli en ligne.

Si un collègue relit sur son propre ordinateur, il fait la même chose et vous envoie son fichier `relecture-qcm.js`.

## Les fichiers

- `index.html`, `app.js`, `exercices.js`, `style.css` : l'appli élève.
- `data/questions.js` : les séries A et B. `data/themes.js` : les QCM en entreprise. `data/exercices.js` : les exercices à compléter. `data/referentiel.js` : les activités et les dossiers.
- `outils/qcm_themes/` : le programme qui fabrique `data/themes.js` (un fichier par dossier). Les calculs y sont faits et vérifiés automatiquement. Pour corriger une question d'entreprise, c'est ce programme qu'on modifie, puis on relance `python3 outils/qcm_themes/construire.py` : les statuts et remarques de relecture déjà enregistrés sont conservés.
- `outils/exercices/` : le programme qui fabrique `data/exercices.js`, sur le même principe (`python3 outils/exercices/construire.py`).
- `prof/` : la page de relecture. Elle reste sur votre Mac, **elle n'est pas en ligne**.
- `manifest.webmanifest`, `sw.js`, `icons/` : l'installation et le fonctionnement hors ligne.

## Mises à jour

Le code est sur GitHub : https://github.com/mamadur98/revision-bac-agora (dépôt public : les questions et leurs réponses y sont lisibles).
Après une mise à jour, les élèves la reçoivent la prochaine fois qu'ils ouvrent l'appli avec une connexion.

**Installer sur téléphone** :

- Android (Chrome) : bouton « Installer l'appli » en haut de l'écran, ou menu ⋮ puis « Installer l'application ».
- iPhone (Safari) : bouton Partager, puis « Sur l'écran d'accueil ».
