# mDESK : guide utilisateur

Version 1.0.4 · macOS 14 ou plus récent (Apple Silicon) · DESKTOP MAC TOOLKIT

## Présentation

mDESK est une appli de barre de menus qui mémorise la place des icônes du Bureau et des fenêtres, puis les remet en place. Elle tient compte de la combinaison d'écrans branchés. Elle reprend les idées de Desktop Icon Manager et de Stay, sans lien avec leurs auteurs.

## Installation

1. Téléchargez la [dernière version](https://github.com/starbudweiser/mDESK/releases/latest).
2. Décompressez l'archive et placez **mDESK.app** dans Applications.
3. Ouvrez l'appli. Son icône apparaît dans la barre des menus, sans icône dans le Dock.

macOS demande deux autorisations au premier usage :

| Autorisation | À quoi elle sert |
| --- | --- |
| Automatisation (Finder) | lire et placer les icônes et les fenêtres du Finder |
| Contrôle du Mac | lire et déplacer les fenêtres des autres applications |

Tant que la seconde manque, le menu propose « Autoriser le contrôle du Mac… ».

### Autoriser le contrôle du Mac

Avec macOS 27.3 ou plus récent, un petit panneau affiche les étapes. Cliquez sur « Ouvrir Réglages Système » : le volet « Ignorer les protections du système et des apps » s'ouvre et le panneau reste à côté.

1. Cliquez sur +, puis sur mDESK sous « Demande récente ».
2. Choisissez « Ignorer les protections système ». « Choisir des apps » ne suffit pas : mDESK déplace les fenêtres de toutes les applis.
3. Validez chaque avertissement rouge, puis cliquez sur « Permettre d'ignorer les protections du système et des apps ».
4. Entrez votre mot de passe si macOS le demande.

Avant macOS 27.3, activez mDESK dans Réglages Système > Confidentialité et sécurité > Accessibilité. Une autorisation donnée avant la mise à jour vers macOS 27.3 reste valable.

## Le menu

![Menu de mDESK (interface en anglais)](img/menu-fr.png)

En haut du menu : le nombre d'écrans (« mémorisés » si un arrangement correspond à cette combinaison), le résultat de la dernière action et le nom de l'arrangement actif. Viennent ensuite les icônes, les fenêtres, les commandes globales et les réglages.

Raccourcis quand le menu est ouvert : ⌘R tout restaurer, ⌘M tout mémoriser, ⌘N nouvel arrangement, ⌘H masquer les icônes.

## Icônes du Bureau

- **Mémoriser les icônes** enregistre la position des icônes et des disques, écran par écran, en proportion de l'écran.
- **Restaurer les icônes** replace celles qui ne sont plus à leur place. Si l'écran d'origine est débranché, l'icône va sur l'écran principal. Pour les placer, mDESK passe le rangement du Bureau sur « aucun tri ».
- **Masquer les icônes du Bureau** les recouvre d'une copie du fond d'écran, sous les fenêtres, sans changer de réglage du Finder.

Une icône absente au moment d'une mémorisation garde son ancienne place. Pour l'oublier, maintenez ⌥ et choisissez « Tout mémoriser et oublier les absents ».

## Fenêtres

« Mémoriser toutes les fenêtres » et « Restaurer toutes les fenêtres » portent sur le Finder et sur les applications ouvertes. Dans le sous-menu **Applications**, chaque application a ses propres commandes : mémoriser ses fenêtres, les restaurer, ou « Ne pas déplacer » pour l'exclure des commandes globales.

- Les fenêtres sont reconnues à leur titre, puis à leur ordre.
- Seules les fenêtres ordinaires de l'espace courant sont prises en compte ; les fenêtres réduites ne sont pas mémorisées.
- Une application ou une fenêtre Finder fermée n'est pas rouverte.
- Les fenêtres en plein écran restent en place.
- Dans une fenêtre Finder en présentation par icônes (500 éléments au plus), les icônes sont aussi replacées.

## Arrangements

Un arrangement réunit les icônes et les fenêtres mémorisées, avec la combinaison d'écrans du moment. La première mémorisation en crée un, daté. « Nouvel arrangement… » en crée un autre sous le nom que vous tapez (60 caractères au plus) et le rend actif.

Dans **Arrangements**, vous pouvez restaurer tout ou partie d'un arrangement, y mémoriser la disposition actuelle, le définir comme actif, le renommer ou le supprimer. La suppression demande une confirmation ; l'état précédent reste dans `arrangements.json.bak` jusqu'à l'enregistrement suivant.

## Restauration automatique

Les trois options sont désactivées au départ : quand les écrans changent, au réveil et au déverrouillage, à l'ouverture de mDESK. L'appli prend l'arrangement actif s'il correspond aux écrans branchés, sinon le plus récent qui correspond, sinon l'arrangement actif.

« Ouvrir à l'ouverture de session » lance mDESK avec votre session.

## Mises à jour

mDESK cherche une nouvelle version une fois par jour sur GitHub. Avant de l'installer, il vérifie l'empreinte du fichier, la signature Developer ID et le numéro de version, et il n'installe rien pendant une restauration. « Installer automatiquement les mises à jour » est coché au départ. « Rechercher les mises à jour… » lance une recherche.

## Dépannage

| Message ou symptôme | Que faire |
| --- | --- |
| mDESK n'est pas autorisé à piloter le Finder | Réglages Système, Confidentialité et sécurité, Automatisation |
| Contrôle du Mac non autorisé | menu « Autoriser le contrôle du Mac… » |
| Une fenêtre refuse d'être déplacée | son nom figure dans le message ; l'application impose sa position |
| Lecture seule : données non chargées | le fichier vient d'une version plus récente ou n'a pas pu être lu ; il n'est pas écrasé |

## Données, langues, licence

Les données sont dans `~/Library/Application Support/mDESK/arrangements.json` (menu « Ouvrir le dossier des données »). Un fichier illisible est mis de côté et un nouveau est créé.

L'interface est en français, anglais, espagnol ou italien, d'après la langue du Mac (anglais sinon). Licence MIT, © 2026 Starbudweiser. Questions et bugs : [Issues GitHub](https://github.com/starbudweiser/mDESK/issues).
