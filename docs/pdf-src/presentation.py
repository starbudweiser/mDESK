"""mDESK, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Retrouvez les icônes du Bureau et les fenêtres à leur place, sur chaque combinaison d'écrans de votre Mac.",
         "Put desktop icons and windows back where they were, for each display setup of your Mac."))
d.toc()

# 1 ------------------------------------------------------------------------------------------------------------------------------
d.opener("1", ("Pourquoi mDESK", "Why mDESK"),
         ("Un écran débranché ou rebranché, et les icônes se tassent pendant que les fenêtres s'empilent. mDESK garde en mémoire la disposition que vous aviez.",
          "Unplug or plug back a display and your icons bunch up while windows pile on top of each other. mDESK remembers the layout you had."),
         "screens.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mDESK", "What mDESK does")) +
      cards([("Icônes du Bureau", "Enregistre la position de chaque icône par rapport à son écran, puis replace seulement celles qui ont bougé. Les icônes peuvent aussi être masquées.",
              "Desktop icons", "Saves where each icon sits relative to its display, then moves back only the ones that changed. Icons can also be hidden."),
             ("Fenêtres", "Replace les fenêtres ouvertes du Finder et des applications. Vous pouvez traiter une seule application ou en exclure une.",
              "Windows", "Moves open Finder and application windows back. You can handle one application alone or leave one out."),
             ("Plusieurs arrangements", "Gardez une disposition par usage ou par combinaison d'écrans, sous le nom de votre choix.",
              "Several arrangements", "Keep one layout per use or per display setup, under the name you choose."),
             ("À la demande", "Rien n'est restauré tout seul au départ. La restauration au changement d'écrans, au réveil ou au lancement s'active dans le menu.",
              "On demand", "Nothing restores by itself at first. Restoring on display change, wake or launch is turned on from the menu.")]) +
      note(("mDESK reprend les idées de Desktop Icon Manager et de Stay, sans lien avec leurs auteurs.",
            "mDESK takes its ideas from Desktop Icon Manager and Stay and is not affiliated with their authors.")),
      ("Présentation", "Overview"))

# 2 ------------------------------------------------------------------------------------------------------------------------------
d.opener("2", ("Comment ça marche", "How it works"),
         ("Tout passe par une icône dans la barre des menus.",
          "Everything goes through one icon in the menu bar."),
         "save.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Ranger.</b> Placez vos icônes et vos fenêtres comme vous les voulez.", "<b>Arrange.</b> Put your icons and windows where you want them."),
             ("<b>Mémoriser.</b> Dans le menu, choisissez « Tout mémoriser ».", "<b>Save.</b> In the menu, choose “Save everything”."),
             ("<b>Travailler.</b> Branchez, débranchez, déplacez.", "<b>Work.</b> Plug, unplug and move things around."),
             ("<b>Restaurer.</b> « Tout restaurer » remet la disposition de l'arrangement actif.", "<b>Restore.</b> “Restore everything” brings back the active arrangement.")]) +
      note(("Au premier usage, macOS demande deux autorisations : Automatisation, pour piloter le Finder, et contrôle du Mac, pour déplacer les fenêtres.",
            "On first use macOS asks for two permissions: Automation, to control the Finder, and control of the Mac, to move windows.")),
      ("Fonctionnement", "How it works"))

d.add(title(("Menu", "Menu"), ("Tout au même endroit", "Everything in one place")) +
      shot_side("menu",
                "<p>Le menu affiche le nombre d'écrans et le dernier résultat, puis le nom de l'arrangement actif.</p><p>Viennent ensuite les icônes, les fenêtres, les commandes globales et les réglages.</p><p><i>La capture montre l'interface en anglais.</i></p>",
                "<p>The menu shows the number of displays and the last result, then the name of the active arrangement.</p><p>Icons, windows, global commands and settings follow.</p>", width="50mm"),
      ("Fonctionnement", "How it works"))

# 3 ------------------------------------------------------------------------------------------------------------------------------
d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites de mDESK.",
          "Technical facts and the limits of mDESK."),
         "brief.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.4 · licence MIT"], ["Version", "1.0.4 · MIT license"]),
             (["Système", "macOS 14 Sonoma ou plus récent · Apple Silicon"], ["System", "macOS 14 Sonoma or later · Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien, d'après la langue du Mac"], ["Languages", "French, English, Spanish, Italian, following the Mac"]),
             (["Données", "un fichier JSON sur votre Mac, avec une copie de sauvegarde"], ["Data", "a JSON file on your Mac, with a backup copy"]),
             (["Mises à jour", "recherche quotidienne sur GitHub, installation automatique désactivable"], ["Updates", "daily check on GitHub, automatic install can be turned off"])]) +
      h3(("Les limites", "Limits")) +
      bullets([("Une fenêtre Finder fermée n'est jamais rouverte, une application fermée n'est jamais lancée.", "A closed Finder window is never reopened and a closed application is never launched."),
               ("Les fenêtres en plein écran sont laissées telles quelles.", "Full screen windows are left alone."),
               ("Les fenêtres réduites dans le Dock ne sont pas mémorisées.", "Windows minimized to the Dock are not saved.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mDESK fait partie du DESKTOP MAC TOOLKIT.", "mDESK is part of the DESKTOP MAC TOOLKIT.") +
      text(["mDESK est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mDESK</b>."],
           ["mDESK is released under the <b>MIT license</b>, as is and without warranty. Source code is at <b>github.com/starbudweiser/mDESK</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> : c'est facultatif et aucune fonction n'en dépend. github.com/sponsors/starbudweiser",
            "<b>♥ Support the project</b>: it is optional and no feature depends on it. github.com/sponsors/starbudweiser")) +
      stats([("4", ("langues", "languages")), ("14", ("version minimale de macOS", "minimum macOS version")), ("1.0.4", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
