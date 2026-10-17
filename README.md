# AzerothAdmin with quality-of-life additions

[AzerothAdmin](https://github.com/superstyro/AzerothAdmin) v24, the in-game GM panel for AzerothCore 3.3.5a, with a few quality-of-life additions. It was set up for a Conquest of Azeroth (Ascension-based) server but works on any 3.3.5a AzerothCore server.

> **Provided as-is, not maintained.** This is a personal setup shared in case it's useful. Issues and pull requests may not get a reply. For the addon itself, see the [original project](https://github.com/superstyro/AzerothAdmin).

All credit for AzerothAdmin goes to SuperStyro and the AzerothAdmin / TrinityAdmin / MangAdmin teams.

## Install

1. Close the game.
2. Download this repository (Code → Download ZIP).
3. Copy **both** folders into `<your client>\Interface\AddOns\`:
   - `AzerothAdmin`
   - `AzerothAdmin_Models` (game object model data, loaded on demand)
4. Start the game and type `/aa`.

## What's added

Everything is on the **Misc** tab, and lives in one new file (`AzerothAdmin\Modules\CoAQoL.lua`). The only change to the original files is that file's line in `AzerothAdmin.toc`.

- **Movable windows that stay put.** Drag the main window by its top bar or the tab strip above it, and the lookup popup by its top bar. The position is remembered between sessions and kept on screen.
- **The side mini menu drags with a plain click and drag** (no Left Ctrl needed). A drag that ends on its logo doesn't toggle the menu.
  - **Lock window positions:** stops accidental drags of all of them.
  - **Reset position:** puts the windows back in the centre.
- **Window Scale** slider, 50–150%, for the main window and the popup. The new scale applies when you let go of the slider.
- **Color presets:** Default, Zygor, Midnight, Horde, Alliance, Ascension, Forest and Slate. A preset fills the background, frame and button color swatches; click **Update Changes** to apply it, just like hand-picked colors. The linkifier color is left alone.
- **Save my colors:** stores your current colors as a **My colors** entry in the preset list.

Settings are saved in AzerothAdmin's own profile (`AzerothAdminDb`).

## License

GPLv3, like AzerothAdmin. See `AzerothAdmin/LICENSE`.
