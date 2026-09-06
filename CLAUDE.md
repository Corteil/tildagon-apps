# CLAUDE.md

Context for Claude Code sessions in this repo.

## What this repo is

Two unrelated things live here:

1. **An index of Tildagon badge apps** (`README.md`). The Tildagon app store discovers
   one app per repository, so the actual apps live in their own repos and this is a
   landing page linking to them. Publishing rules are in `README.md` — don't restate
   them, follow them.
2. **A hardware design plan** under `hardware/rp2350-hdmi-hexpansion/` — an RP2350-based
   hexpansion that puts the badge's screen on HDMI. Pre-schematic: `README.md` (the plan)
   and `bom.csv`. **No KiCad files exist yet.** Nothing has been built.

Currently on branch `claude/rp2350-hdmi-hexpanson-6lloj9`, PR
[#1](https://github.com/Corteil/tildagon-apps/pull/1).

## Reference sources — not vendored, clone them

Nearly every fact in the hardware plan is derived from these. They are **not** in this
repo. If you need to check something, clone them rather than reasoning from memory:

```bash
git clone --depth 1 https://github.com/emfcamp/badge-2024-hardware
git clone --depth 1 https://github.com/emfcamp/badge-2024-software
```

* **badge-2024-hardware** — KiCad projects. `hexpansion/` has the outline template and the
  20-pad edge connector footprint (start layout from this). `tildagon-base/sfps.kicad_sch`
  has the port power switch; `tildagon-base.kicad_pcb` has the connector positions.
* **badge-2024-software** — Tildagon OS. `drivers/gc9a01/display.c` is the framebuffer and
  blit path; `components/ctx/` is the graphics library; `modules/system/hexpansion/` is the
  EEPROM handling.

## Working rules for the hardware plan

**Verify against source, not documentation.** Three times in this project the
documentation or a header said something the code contradicted:

* `tildagon.badge.emfcamp.org` is frequently unreachable from sandboxed environments.
  Use the repos instead — they can't drift from the hardware anyway.
* `components/st3m/st3m_gfx.h` advertises pixel-doubling, an OSD layer, palette modes,
  `smart_redraw` and an `st3m_gfx_fb()` accessor. **`st3m_gfx.c` implements almost none of
  it** (283 lines, five functions). It is inherited from the flow3r badge. Always check the
  `.c` before believing that header.
* Several datasheets in `badge-2024-hardware/datasheets/` are **scanned images** with no
  extractable text — notably the MT9700. Don't claim to have read one without checking.

**Prices in `bom.csv` and §7 are modelled estimates, not quotes.** They were derived from
published rate cards because `jlcpcb.com` was unreachable. Never present them as quotes,
and re-check before anyone spends money.

**The plan states its own uncertainty — preserve that.** Confidence levels, "needs
measurement", and the four items under "What the bench cannot tell you" in §8 are load
bearing. If you resolve one, update it; don't quietly firm up language that was hedged on
purpose.

**Cross-references are by section number** (§3.1, §4.5, risk 12). If you renumber or
reorder, grep for stale references — this has bitten before.

## Test hardware on hand

| Board | Variant | PSRAM | Notes |
|-------|---------|-------|-------|
| Adafruit Feather RP2350 + HSTX | **RP2350A** — the design's silicon | none (footprint unpopulated) | The design-representative bench |
| Adafruit Metro RP2350 | RP2350B | 8 MB | PSRAM, microSD and 16 MB flash bench |

Plus the Adafruit 22-pin FPC HSTX→DVI adapter, which fits both. §8 Phase 0 says which
tests run on which board and why.

## Open external dependencies

Both are on other people's schedules and gate real work — chase them before bench work:

* **VID/PID** assignment from the badge team (risk 15).
* **`display.get_fb()`** upstream in `badge-2024-software` (risk 4, High). Mirroring — the
  primary product mode — does not exist without it.

## Conventions

* Markdown in the plan wraps at ~90 columns. Tables are fine over that.
* `bom.csv` is the authority for BOM totals; the table in §6 quotes it. If you change one,
  change both and re-check the arithmetic.
* Don't add KiCad files without being asked — Phase 1 hasn't started, and the placement
  study in §4.4 should come first.
