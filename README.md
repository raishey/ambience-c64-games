# C64 Games Ambiences

Twenty-eight dark Sailfish OS ambiences inspired by iconic Commodore 64 games: Impossible Mission, The Last Ninja, Boulder Dash, Bruce Lee, Bubble Bobble, Turrican, Beach-Head Air Attack and Fortress, Fort Apocalypse, Archon, Pitstop, Raid over Moscow, Karateka, and Commando, each in both the classic 1983 C64 graphics and a modern retro version.

This is a standalone, architecture-independent (`noarch`) Sailfish OS ambience
pack for the **Commodore Callback 8020**. Starting with Callback Scenes 0.5.0,
the [Callback Scenes](https://github.com/raishey/callback-scenes) app no longer
ships scenes, and scene packs are installed separately.

## Included ambiences (28)

| Ambience | Slug | Accent (highlight) color |
|---|---|---|
| Impossible Mission | `c64-impossible-mission` | `#00E5FF` |
| Impossible Mission (C64) | `c64-impossible-mission-classic` | `#7CD3CD` |
| The Last Ninja | `c64-last-ninja` | `#FF3B30` |
| The Last Ninja (C64) | `c64-last-ninja-classic` | `#AFF8A6` |
| Boulder Dash | `c64-boulder-dash` | `#EEDFCA` |
| Boulder Dash (C64) | `c64-boulder-dash-classic` | `#FFFF8F` |
| Bruce Lee | `c64-bruce-lee` | `#F3C343` |
| Bruce Lee (C64) | `c64-bruce-lee-classic` | `#FFFF8C` |
| Bubble Bobble | `c64-bubble-bobble` | `#38D9FF` |
| Bubble Bobble (C64) | `c64-bubble-bobble-classic` | `#E3E76E` |
| Turrican | `c64-turrican` | `#FF6B00` |
| Turrican (C64) | `c64-turrican-classic` | `#3C39A9` |
| Beach-Head: Air Attack (C64) | `c64-beach-head-aa-classic` | `#84C5CC` |
| Beach-Head: Fortress (C64) | `c64-beach-head-fortress-classic` | `#D5DF7C` |
| Beach-Head: Air Attack | `c64-beach-head-aa-modern` | `#00E5FF` |
| Beach-Head: Fortress | `c64-beach-head-fortress-modern` | `#FF9F1C` |
| Fort Apocalypse | `c64-fort-apocalypse` | `#B79BE0` |
| Fort Apocalypse (C64) | `c64-fort-apocalypse-classic` | `#A397FF` |
| Archon | `c64-archon` | `#F2D685` |
| Archon (C64) | `c64-archon-classic` | `#E3E76E` |
| Pitstop | `c64-pitstop` | `#D9BE6C` |
| Pitstop (C64) | `c64-pitstop-classic` | `#D0DC71` |
| Raid over Moscow | `c64-raid-over-moscow` | `#D0BE68` |
| Raid over Moscow (C64) | `c64-raid-over-moscow-classic` | `#3931A5` |
| Karateka | `c64-karateka` | `#D7CDD6` |
| Karateka (C64) | `c64-karateka-classic` | `#7F7DF4` |
| Commando | `c64-commando` | `#3C39A9` |
| Commando (C64) | `c64-commando-classic` | `#838383` |

![Preview](preview-sheet.png)

The wallpapers are 2048x2048 JPEGs with the 3:4 artwork scaled to 1536x2048 and centered, with the left and right edges extended so the full artwork shows uncropped on the 480x640 display. The classic Impossible Mission, Last Ninja, Beach-Head, Boulder Dash, Bruce Lee, Bubble Bobble, Turrican, Fort Apocalypse, Archon, Pitstop, Raid over Moscow, Karateka and Commando captures are also scaled with nearest-neighbour sampling, centered on solid side strips in the colour of their dark surround.

## Compatibility

- **Sailfish OS Ambiences:** the pack installs each ambience bundle to
  `/usr/share/ambience/<slug>/`, where the standard Sailfish OS Ambiences
  switcher (Settings / ambience menu) finds it. The package restarts
  `ambienced.service` after install and removal so new ambiences appear
  immediately.
- **Callback Scenes:** [Callback Scenes](https://github.com/raishey/callback-scenes)
  discovers installed ambiences at runtime, so these scenes show up in its list
  and can be used in scheduled switches.
- **Requires Callback Scenes 0.5.0 or later** if Callback Scenes is installed:
  versions 0.3.1 through 0.4.4 bundle their own `/usr/share/ambience/`
  directories. Update Callback Scenes first, then install the pack.
- The pack is pure data and self-contained (no extra dependencies).

## Installation

### CallRack

Open [CallRack](https://github.com/72ka/CallRack), go to the **Ambiences**
category and install **C64 Games Ambiences** (once the pack is listed there). The package ships a hidden marker
(`/usr/share/applications/ambience-c64-games.desktop`, `NoDisplay=true`) with
`X-CallRack-Version=1.11.0`, so CallRack can detect the installed version
and offer updates without adding a home-screen icon.

### Manual install over SSH

Download `ambience-c64-games-1.11.0-1.noarch.rpm` from the
[latest release](https://github.com/raishey/ambience-c64-games/releases/latest), copy it to
the device and install it:

```bash
scp ambience-c64-games-1.11.0-1.noarch.rpm defaultuser@<device-ip>:/tmp/
ssh defaultuser@<device-ip> "pkcon -y install-local /tmp/ambience-c64-games-1.11.0-1.noarch.rpm"
# or, as root on the device:
#   devel-su rpm -Uvh /tmp/ambience-c64-games-1.11.0-1.noarch.rpm
```

Remove it with `pkcon -y remove ambience-c64-games`.

## Build from source

```bash
TOP=$(mktemp -d)
rpmbuild -bb --define "_topdir $TOP" --buildroot "$TOP/BUILDROOT" --build-in-place rpm/ambience-c64-games.spec
ls $TOP/RPMS/noarch/    # ambience-c64-games-1.11.0-1.noarch.rpm
```

`generate_c64_games_pack.py` regenerates the wallpapers, `.ambience` metadata and preview sheet
(needs Pillow and NumPy).

## Repository layout

```
LICENSE                     MIT License
README.md                   this file
ambience-c64-games.desktop  hidden CallRack version marker (installed to /usr/share/applications/)
rpm/ambience-c64-games.spec noarch RPM spec
ambiences/<slug>/           <slug>.ambience + images/<slug>.jpg (2048x2048)
generate_c64_games_pack.py
preview-sheet.png           contact sheet of the 28 ambiences
store-screenshots/          480x640 CallRack store previews (not installed by the RPM)
```

## License

Copyright (c) 2026 Steve Hebert. Licensed under the [MIT License](LICENSE).
