# Tildagon Apps

Apps and hexpansions for the
[EMF Tildagon badge](https://tildagon.badge.emfcamp.org/) by
[Brian Corteil](https://github.com/Corteil).

[Hexpansions](#hexpansions) · [Apps](#apps) ·
[Other badge projects](#other-badge-projects) ·
[Desktop tools](#desktop-tools-and-companion-apps) ·
[Merged contributions](#merged-contributions)

## Hexpansions

| Space Unicorn | HDMI-hextension (prototype) |
|:---:|:---:|
| <a href="https://github.com/Corteil/tildagon-space-unicorn-hexpansion"><img src="images/space-unicorn/board.png" width="400" alt="Render of the front of the Space Unicorn circuit board"></a> | <a href="https://github.com/Corteil/tildagon-HDMI-hextension"><img src="images/hdmi-hextension/board.png" width="400" alt="3D render of the HDMI-hextension circuit board design"></a> |
| Design render | Design render of the custom PCB |

| Hexpansion | What it is | State | Badge software |
|---|---|---|---|
| [Space Unicorn](https://github.com/Corteil/tildagon-space-unicorn-hexpansion) | ATtiny85 driving WS2812 LEDs over I2C | ATtiny85 code, KiCad design and renders; [registered](https://github.com/emfcamp/hexpansion-firmwares/tree/main/0x1969/0x5355) | Firmware: [Space Unicorn app](https://github.com/Corteil/tildagon-space-unicorn) |
| [HDMI-hextension](https://github.com/Corteil/tildagon-HDMI-hextension) | RP2350 mirrors the badge screen to HDMI | **Prototype:** works on dev boards; custom PCB in design | [HDMI Manager](https://github.com/Corteil/tildagon-hdmi-manager) (not released yet) |

## Apps

Install the released apps from the badge's **App store**.

| App | What it does | Needs | Links |
|---|---|---|---|
| **Games** | | | |
| Ace Commander | Wireframe space trading and combat, inspired by BBC Micro Elite | Stock badge | [Store](https://apps.badge.emfcamp.org/apps/03030323) · [Source](https://github.com/Corteil/ace_commander) |
| **Media** | | | |
| Gallery | Browse pictures as thumbnails, full screen or as a slideshow | SD hexpansion; HDMI optional | [Store](https://apps.badge.emfcamp.org/apps/11404002) · [Source](https://github.com/Corteil/Tildagon-gallery) |
| Audio Player | MP3 and WAV player with album art | SD hexpansion, I2S amps | Not released yet · [Source](https://github.com/Corteil/tildagon-audio-player) |
| **Hardware tools** | | | |
| GPS Info | GPS status and a sky map of the satellites in view | GPS hexpansion | [Store](https://apps.badge.emfcamp.org/apps/31112111) · [Source](https://github.com/Corteil/tildagon-gps-info) |
| Pin Tester | Inspect and drive hexpansion port pins | Stock badge | [Store](https://apps.badge.emfcamp.org/apps/33102011) · [Source](https://github.com/Corteil/Pin_Tester) |
| ESP-NOW Link | Lets a computer talk to badges over ESP-NOW | Computer over USB | Not released yet · [Source](https://github.com/Corteil/tildagon-espnow-link) |
| HDMI Manager | Status and control for the HDMI-hextension | HDMI-hextension, patched firmware | Not released yet · [Source](https://github.com/Corteil/tildagon-hdmi-manager) |
| SWD-Probe | Program and debug RP2040 and RP2350 boards | Proto hexpansion | Not released yet · [Source](https://github.com/Corteil/tildagon-SWD-Probe) |
| **Utilities** | | | |
| GPS Clock | Retro GPS watch with sun/moon, tide and compass faces | GPS hexpansion | [Store](https://apps.badge.emfcamp.org/apps/04323241) · [Source](https://github.com/Corteil/tildagon-gps-clock) |
| File Explorer | Browse and manage files on flash and SD card | Stock badge; SD optional | [Store](https://apps.badge.emfcamp.org/apps/44123041) · [Source](https://github.com/Corteil/file_explorer) |
| Screengrab | Save screenshots from any app, with a web gallery | [Patched firmware](https://github.com/emfcamp/badge-2024-software/pull/454) | [Store](https://apps.badge.emfcamp.org/apps/12003013) · [Source](https://github.com/Corteil/tildagon-screengrab) |

## Other badge projects

| Project | What it is | State |
|---|---|---|
| [brain-slug](https://github.com/Corteil/tildagon-brain-slug) | A 2022 TiDAL badge as a second processor over USB | Draft, untested |
| [Spaceagon display tap](https://github.com/Corteil/tildagon-spaceagon-display-tap) | An RP2350 reads the 2026 badge's display bus | Experiment |

## Desktop tools and companion apps

| Tool | What it does | Works with |
|---|---|---|
| [badge-screengrab](https://github.com/Corteil/tildagon-badge-screengrab) | Screen capture over USB | Badge with patched firmware |
| [Pin Tester Companion](https://github.com/Corteil/tildagon-pin-tester-companion) | GUI and command line for pin testing | Pin Tester app |
| [mpexplorer](https://github.com/Corteil/mpexplorer) | File explorer over USB | MicroPython boards, including badges |

| Screen captured with badge-screengrab | mpexplorer |
|:---:|:---:|
| <a href="https://github.com/Corteil/tildagon-badge-screengrab"><img src="images/badge-screengrab/example.png" width="200" alt="Badge screen showing the App store menu"></a> | <a href="https://github.com/Corteil/mpexplorer"><img src="images/mpexplorer/main.png" width="560" alt="mpexplorer showing files on a Pico 2 and a Tildagon side by side"></a> |

## Merged contributions

| Contribution | Merged into | Date |
|---|---|---|
| GPS: expose recent raw NMEA sentences to apps | [emfcamp/hexpansion-firmwares](https://github.com/emfcamp/hexpansion-firmwares/commit/d60ba32) | 22 June 2026 |
| Expose recent raw NMEA sentences | [mbooth101/emf-speedometer](https://github.com/mbooth101/emf-speedometer/commit/01e668b) | 21 June 2026 |
| Expose recent raw NMEA sentences | [TechCabin/EMFBadge-Hexpansions-GPS](https://github.com/TechCabin/EMFBadge-Hexpansions-GPS/commit/a8f5ab6) | 21 June 2026 |

## Publishing

Notes on getting an app into the store are in
[docs/publishing.md](docs/publishing.md).

## Credits

Built on the EMF Tildagon ecosystem:

* [emfcamp/badge-2024-software](https://github.com/emfcamp/badge-2024-software) — Tildagon OS.
* [mbooth101/emf-speedometer](https://github.com/mbooth101/emf-speedometer) — GPS Hexpansion firmware and app patterns.
* [TechCabin/EMFBadge-Hexpansions-GPS](https://github.com/TechCabin/EMFBadge-Hexpansions-GPS) — GPS Hexpansion hardware.

## License

MIT — see [LICENSE](LICENSE).
