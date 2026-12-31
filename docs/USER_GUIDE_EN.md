# mDESK: user guide

Version 1.0.4 · macOS 14 or later (Apple Silicon) · DESKTOP MAC TOOLKIT

## Overview

mDESK is a menu bar app that remembers where desktop icons and windows sit, then puts them back. It takes the connected display setup into account. It takes its ideas from Desktop Icon Manager and Stay and is not affiliated with their authors.

## Installation

1. Download the [latest release](https://github.com/starbudweiser/mDESK/releases/latest).
2. Unzip it and move **mDESK.app** to Applications.
3. Open the app. Its icon appears in the menu bar, with no Dock icon.

macOS asks for two permissions on first use:

| Permission | What it is for |
| --- | --- |
| Automation (Finder) | read and place icons and Finder windows |
| Control of the Mac | read and move other applications' windows |

While the second one is missing, the menu offers "Allow control of the Mac…".

### Allow control of the Mac

On macOS 27.3 or later, a small panel shows the steps. Click "Open System Settings": the "System & App Protection Override" pane opens and the panel stays beside it.

1. Click +, then mDESK under "Recently Requested".
2. Choose "Override System Protections". "Choose Apps" is not enough: mDESK moves the windows of every app.
3. Accept each red warning, then click "Allow System & App Protection Override".
4. Enter your password if macOS asks for it.

Before macOS 27.3, turn mDESK on in System Settings > Privacy & Security > Accessibility. A permission given before updating to macOS 27.3 stays valid.

## The menu

![The mDESK menu](img/menu-en.png)

The top of the menu shows the number of displays ("saved" when an arrangement matches this setup), the result of the last action and the name of the active arrangement. Icons, windows, global commands and settings follow.

Shortcuts while the menu is open: ⌘R restore everything, ⌘M save everything, ⌘N new arrangement, ⌘H hide icons.

## Desktop icons

- **Save icons** records the position of icons and disks, display by display, in proportion to the display.
- **Restore icons** moves back the ones that are out of place. If the original display is unplugged, the icon goes to the main display. To place them, mDESK switches Desktop arrangement to no sorting.
- **Hide desktop icons** covers them with a copy of the wallpaper, below your windows, without changing any Finder setting.

An icon missing when you save keeps its previous spot. To forget it, hold ⌥ and choose "Save everything and forget missing items".

## Windows

"Save all windows" and "Restore all windows" cover the Finder and the open applications. In the **Applications** submenu, each application has its own commands: save its windows, restore them, or "Do not move" to leave it out of global commands.

- Windows are matched by title, then by order.
- Only standard windows in the current Space are taken into account; minimized windows are not saved.
- A closed application or Finder window is not reopened.
- Full screen windows stay as they are.
- In a Finder window in icon view (up to 500 items), the icons are placed back too.

## Arrangements

An arrangement holds the saved icons and windows together with the display setup at that moment. The first save creates one, named after the date. "New arrangement…" creates another one under the name you type (60 characters at most) and makes it active.

Under **Arrangements** you can restore all or part of an arrangement, save the current layout into it, set it as active, rename it or delete it. Deleting asks for confirmation; the previous state stays in `arrangements.json.bak` until the next save.

## Automatic restore

The three options are off at first: when displays change, on wake and unlock, and when mDESK opens. The app uses the active arrangement if it matches the connected displays, otherwise the most recent matching one, otherwise the active one.

"Open at login" starts mDESK with your session.

## Updates

mDESK looks for a new version on GitHub once a day. Before installing it, it checks the file checksum, the Developer ID signature and the version number, and it installs nothing during a restore. "Install updates automatically" is on at first. "Check for updates…" runs a check.

## Troubleshooting

| Message or symptom | What to do |
| --- | --- |
| mDESK is not allowed to control the Finder | System Settings, Privacy & Security, Automation |
| Control of the Mac not allowed | menu "Allow control of the Mac…" |
| A window refuses to move | the message names it; the application keeps its own position |
| Read-only: data not loaded | the file comes from a newer version or could not be read; it is not overwritten |

## Data, languages, license

Data lives in `~/Library/Application Support/mDESK/arrangements.json` (menu "Open the data folder"). An unreadable file is set aside and a new one is created.

The interface is in English, French, Spanish or Italian, following the language of the Mac (English otherwise). MIT license, © 2026 Starbudweiser. Questions and bugs: [GitHub Issues](https://github.com/starbudweiser/mDESK/issues).
