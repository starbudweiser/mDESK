"""mDESK, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-guide.jpg")
d.cover(("Installer mDESK, mémoriser une disposition, la restaurer et régler l'automatisme.",
         "Install mDESK, save a layout, restore it and set up automatic restoring."))
d.toc()

# 1 ------------------------------------------------------------------------------------------------------------------------------
d.chapter("1", ("Installation et autorisations", "Installation and permissions"))
d.add(title(("Installation", "Installation"), ("Premiers pas", "Getting started")) +
      steps([("Téléchargez la dernière version sur <b>github.com/starbudweiser/mDESK/releases</b>.", "Download the latest release from <b>github.com/starbudweiser/mDESK/releases</b>."),
             ("Décompressez l'archive et placez <b>mDESK.app</b> dans Applications.", "Unzip it and move <b>mDESK.app</b> to Applications."),
             ("Ouvrez l'appli. Son icône apparaît dans la barre des menus, sans icône dans le Dock.", "Open the app. Its icon appears in the menu bar, with no Dock icon."),
             ("Accordez les autorisations quand macOS les demande.", "Grant the permissions when macOS asks.")]) +
      table((["Autorisation", "À quoi elle sert"], ["Permission", "What it is for"]),
            [(["Automatisation (Finder)", "lire et placer les icônes et les fenêtres du Finder"], ["Automation (Finder)", "read and place icons and Finder windows"]),
             (["Contrôle du Mac", "lire et déplacer les fenêtres des autres applications"], ["Control of the Mac", "read and move other applications' windows"])]) +
      note(("Tant que le contrôle du Mac manque, le menu propose « Autoriser le contrôle du Mac… », qui donne les étapes. Les deux autorisations se règlent dans Réglages Système, Confidentialité et sécurité.",
            "While control of the Mac is missing, the menu offers “Allow control of the Mac…”, which gives the steps. Both permissions are in System Settings, Privacy & Security.")),
      ("Installation", "Installation"))

# 2 ------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Le menu", "The menu"), ("Un clic sur l'icône de la barre des menus ouvre tout ce que mDESK sait faire.",
                                      "One click on the menu bar icon opens everything mDESK can do."),
         "screens.jpg", ("Menu", "Menu"))
d.add(title(("Menu", "Menu"), ("Lire le menu", "Reading the menu")) +
      shot_side("menu",
                "<p><b>En haut</b> : nombre d'écrans branchés, « mémorisés » si un arrangement correspond à cette combinaison, et résultat de la dernière action.</p><p><b>Au milieu</b> : les icônes du Bureau, puis les fenêtres.</p><p><b>En dessous</b> : les commandes qui portent sur tout, les arrangements et les réglages.</p><p>Quand le menu est ouvert : <kbd>⌘R</kbd> tout restaurer, <kbd>⌘M</kbd> tout mémoriser, <kbd>⌘N</kbd> nouvel arrangement, <kbd>⌘H</kbd> masquer les icônes.</p><p><i>La capture montre l'interface en anglais.</i></p>",
                "<p><b>Top</b>: the number of connected displays, “saved” when an arrangement matches this setup, and the result of the last action.</p><p><b>Middle</b>: desktop icons, then windows.</p><p><b>Below</b>: commands that act on everything, arrangements and settings.</p><p>While the menu is open: <kbd>⌘R</kbd> restore everything, <kbd>⌘M</kbd> save everything, <kbd>⌘N</kbd> new arrangement, <kbd>⌘H</kbd> hide icons.</p>", width="50mm"),
      ("Menu", "Menu"))

# 3 ------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("Icônes du Bureau", "Desktop icons"), ("Mémoriser, restaurer et masquer les icônes.", "Save, restore and hide icons."),
         "save.jpg", ("Icônes", "Icons"), right=True)
d.add(title(("Icônes", "Icons"), ("Trois commandes", "Three commands")) +
      table((["Commande", "Effet"], ["Command", "Effect"]),
            [(["Mémoriser les icônes", "enregistre la position des icônes et des disques du Bureau, écran par écran"], ["Save icons", "records where icons and disks sit on the Desktop, display by display"]),
             (["Restaurer les icônes", "replace les icônes qui ne sont plus à leur place"], ["Restore icons", "moves back the icons that are out of place"]),
             (["Masquer les icônes du Bureau", "les recouvre d'une copie du fond d'écran, sous les fenêtres"], ["Hide desktop icons", "covers them with a copy of the wallpaper, below your windows"])]) +
      bullets([("La position est gardée en proportion de l'écran : une icône en bas à droite y reste, même si la résolution change.", "Positions are kept in proportion to the display: an icon at the bottom right stays there even if the resolution changes."),
               ("Une icône absente au moment d'une mémorisation garde son ancienne place. Pour l'oublier, maintenez <kbd>⌥</kbd> et choisissez « Tout mémoriser et oublier les absents ».", "An icon missing when you save keeps its previous spot. To forget it, hold <kbd>⌥</kbd> and choose “Save everything and forget missing items”."),
               ("Si l'écran d'origine est débranché, l'icône va sur l'écran principal.", "If the original display is unplugged, the icon goes to the main display.")]) +
      note(("Pour placer les icônes, mDESK passe le rangement du Bureau sur « aucun tri ». Le masquage, lui, ne change aucun réglage du Finder.",
            "To place icons, mDESK switches Desktop arrangement to no sorting. Hiding icons changes no Finder setting.")),
      ("Icônes", "Icons"))

# 4 ------------------------------------------------------------------------------------------------------------------------------
d.opener("4", ("Fenêtres", "Windows"), ("Les fenêtres du Finder et celles des applications.", "Finder windows and application windows."),
         "windows.jpg", ("Fenêtres", "Windows"))
d.add(title(("Fenêtres", "Windows"), ("Toutes, ou application par application", "All of them, or one app at a time")) +
      text(["« Mémoriser toutes les fenêtres » et « Restaurer toutes les fenêtres » portent sur le Finder et sur les applications ouvertes. Le sous-menu <b>Applications</b> liste celles qui tournent :"],
           ["“Save all windows” and “Restore all windows” cover the Finder and the open applications. The <b>Applications</b> submenu lists those running:"], tags=True) +
      table((["Commande", "Effet"], ["Command", "Effect"]),
            [(["Mémoriser ses fenêtres", "remplace ce qui était enregistré pour cette application seulement"], ["Save its windows", "replaces what was saved for this application only"]),
             (["Restaurer ses fenêtres", "apparaît quand des fenêtres sont enregistrées"], ["Restore its windows", "appears when windows are saved"]),
             (["Ne pas déplacer", "exclut l'application des commandes globales"], ["Do not move", "leaves the application out of global commands"])]) +
      bullets([("Les fenêtres sont reconnues à leur titre, puis à leur ordre.", "Windows are matched by title, then by order."),
               ("Seules les fenêtres ordinaires de l'espace courant sont prises en compte.", "Only standard windows in the current Space are taken into account."),
               ("Une application ou une fenêtre Finder fermée n'est pas rouverte.", "A closed application or Finder window is not reopened."),
               ("Les fenêtres en plein écran restent en place.", "Full screen windows stay as they are."),
               ("Dans une fenêtre Finder en présentation par icônes (500 éléments au plus), les icônes sont aussi replacées.", "In a Finder window in icon view (up to 500 items), the icons are placed back too.")]),
      ("Fenêtres", "Windows"))

# 5 ------------------------------------------------------------------------------------------------------------------------------
d.chapter("5", ("Arrangements", "Arrangements"))
d.add(title(("Arrangements", "Arrangements"), ("Une disposition par situation", "One layout per situation")) +
      text(["Un arrangement réunit les icônes et les fenêtres mémorisées, avec la combinaison d'écrans du moment. La première mémorisation en crée un, daté. « Nouvel arrangement… » en crée un autre sous le nom que vous tapez (60 caractères au plus) et le rend actif."],
           ["An arrangement holds the saved icons and windows together with the display setup at that moment. The first save creates one, named after the date. “New arrangement…” creates another one under the name you type (60 characters at most) and makes it active."], tags=True) +
      text(["Dans <b>Arrangements</b>, chaque entrée affiche son nombre d'icônes et de fenêtres et propose :"],
           ["Under <b>Arrangements</b>, each entry shows its icon and window counts and offers:"]) +
      bullets([("tout restaurer, ou seulement les icônes ou les fenêtres ;", "restore everything, or only icons or windows;"),
               ("mémoriser la disposition actuelle dans cet arrangement ;", "save the current layout into this arrangement;"),
               ("le définir comme actif, le renommer ou le supprimer.", "set it as active, rename it or delete it.")]) +
      note(("La suppression demande une confirmation. L'état précédent reste dans le fichier arrangements.json.bak jusqu'à l'enregistrement suivant.",
            "Deleting asks for confirmation. The previous state stays in arrangements.json.bak until the next save.")),
      ("Arrangements", "Arrangements"))

# 6 ------------------------------------------------------------------------------------------------------------------------------
d.opener("6", ("Automatisme et réglages", "Automation and settings"), ("Restaurer tout seul, ouvrir avec la session, rester à jour.", "Restore by itself, open at login, stay up to date."),
         "brief.jpg", ("Réglages", "Settings"), right=True)
d.add(title(("Réglages", "Settings"), ("Restauration automatique", "Automatic restore")) +
      table((["Option (désactivée au départ)", "Déclenchement"], ["Option (off at first)", "Trigger"]),
            [(["Quand les écrans changent", "écran branché, débranché ou modifié"], ["When displays change", "a display is plugged, unplugged or changed"]),
             (["Au réveil et au déverrouillage", "sortie de veille ou session déverrouillée"], ["On wake and unlock", "after sleep or when the session unlocks"]),
             (["À l'ouverture de mDESK", "quelques secondes après le lancement"], ["When mDESK opens", "a few seconds after launch"])]) +
      text(["mDESK prend l'arrangement actif s'il correspond aux écrans branchés, sinon le plus récent qui correspond, sinon l'arrangement actif.",
            "« Ouvrir à l'ouverture de session » lance mDESK avec votre session."],
           ["mDESK uses the active arrangement if it matches the connected displays, otherwise the most recent matching one, otherwise the active one.",
            "“Open at login” starts mDESK with your session."], tags=True),
      ("Réglages", "Settings"))

d.add(title(("Mises à jour", "Updates"), ("Rester à jour", "Staying up to date")) +
      shot("update", ("La fenêtre de mise à jour (le numéro 1.0.5 est un exemple). Elle apparaît quand l'installation automatique est désactivée.",
                      "The update window (version 1.0.5 is an example). It appears when automatic install is turned off."), width="92mm") +
      text(["mDESK cherche une nouvelle version une fois par jour sur GitHub. Avant de l'installer, il vérifie l'empreinte du fichier, la signature Developer ID et le numéro de version. Il n'installe rien pendant une restauration.",
            "« Installer automatiquement les mises à jour » est coché au départ ; « Rechercher les mises à jour… » lance une recherche."],
           ["mDESK looks for a new version on GitHub once a day. Before installing it, it checks the file checksum, the Developer ID signature and the version number. It installs nothing during a restore.",
            "“Install updates automatically” is on at first; “Check for updates…” runs a check."], tags=True),
      ("Mises à jour", "Updates"))

# 7 ------------------------------------------------------------------------------------------------------------------------------
d.chapter("7", ("Données et dépannage", "Data and troubleshooting"))
d.add(title(("Dépannage", "Troubleshooting"), ("Quand quelque chose ne bouge pas", "When something does not move")) +
      table((["Message ou symptôme", "Que faire"], ["Message or symptom", "What to do"]),
            [(["mDESK n'est pas autorisé à piloter le Finder", "Réglages Système, Confidentialité et sécurité, Automatisation"], ["mDESK is not allowed to control the Finder", "System Settings, Privacy & Security, Automation"]),
             (["Contrôle du Mac non autorisé", "menu « Autoriser le contrôle du Mac… »"], ["Control of the Mac not allowed", "menu “Allow control of the Mac…”"]),
             (["Une fenêtre refuse d'être déplacée", "son nom figure dans le message, l'application impose sa position"], ["A window refuses to move", "the message names it; the application keeps its own position"]),
             (["Lecture seule : données non chargées", "le fichier vient d'une version plus récente ou n'a pas pu être lu ; il n'est pas écrasé"], ["Read-only: data not loaded", "the file comes from a newer version or could not be read; it is not overwritten"])]) +
      text(["Les données sont dans <code>~/Library/Application Support/mDESK/arrangements.json</code> (« Ouvrir le dossier des données »). Un fichier illisible est mis de côté sous un autre nom et un nouveau est créé."],
           ["Data lives in <code>~/Library/Application Support/mDESK/arrangements.json</code> (“Open the data folder”). An unreadable file is set aside under another name and a new one is created."], tags=True),
      ("Dépannage", "Troubleshooting"))

d.add(title(("À propos", "About"), ("La fenêtre À propos", "The About window")) +
      shot("about", ("Version, auteurs et licence.", "Version, authors and license."), width="68mm") +
      identity("mDESK · DESKTOP MAC TOOLKIT", "mDESK · DESKTOP MAC TOOLKIT"),
      ("À propos", "About"))
