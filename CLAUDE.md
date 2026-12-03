# CLAUDE.md

Context for Claude Code sessions in this repo.

## What this repo is

**A landing page, not an app.** The Tildagon app store discovers one app per repository
(it reads `tildagon.toml` from the repo root), so each published app lives in its own repo
and this one just indexes them. See `README.md` for the app table and the publishing
steps — follow those, don't restate them.

Practically, that means **most work here is editing `README.md`**. If you're asked to
change an app, the change belongs in that app's own repo, not this one.

## Badge internals worth knowing

Apps run on Tildagon OS ([emfcamp/badge-2024-software](https://github.com/emfcamp/badge-2024-software)).
Clone it rather than guessing at the API — it isn't vendored here:

```bash
git clone --depth 1 https://github.com/emfcamp/badge-2024-software
```

Things that constrain app code, checked against that source:

* **The display is 240×240 and round.** Corners of the square framebuffer are drawn but
  never visible. `drivers/gc9a01/display.c` holds one static RGB565 framebuffer; every app
  goes through `display.get_ctx()` and `display.end_frame(ctx)`.
* **Graphics is `ctx`** (Øyvind Kolås) — an immediate-mode 2D vector library with an
  HTML5-canvas-shaped API, reached through the `uctx` MicroPython binding in
  `drivers/gc9a01/mp_uctx.c`. There is no framebuf or sprite engine.
* **One font** is compiled in (`EMFCampFont`); a comment in `ctx_config.h` notes the
  partition is full. Images are stb_image, **PNG/GIF/JPEG only**, 32 textures max.
* **`components/st3m/st3m_gfx.h` lies.** It advertises pixel-doubling, an OSD layer,
  palette modes, `smart_redraw` and an `st3m_gfx_fb()` accessor. `st3m_gfx.c` is 283 lines
  implementing five functions and none of that — it's inherited from the flow3r badge.
  **Always check the `.c` before believing that header.**
* Hexpansion ports give 3V3 at ~600 mA, a private I2C bus, four fast GPIO (`hs_1..hs_4`,
  direct to the ESP32-S3) and five slow ones behind an I/O expander.

`tildagon.badge.emfcamp.org` is frequently unreachable from sandboxed environments. Use the
repos instead — they can't drift from the hardware anyway.

## Moved out: the RP2350 HDMI hexpansion

A design plan for an RP2350-based HDMI hexpansion was developed here and **moved to its own
project** in commit `804746e`. It is no longer part of this repo.

If you need it, the last version lives in this repo's history at `cb2855c`:

```bash
git show cb2855c:hardware/rp2350-hdmi-hexpansion/README.md
git show cb2855c:hardware/rp2350-hdmi-hexpansion/bom.csv
```

Don't re-add it here, and don't develop it here — work on it in whichever project now owns
it. Two things to carry across if you do work on it: its prices were **modelled estimates,
never quotes**, and its confidence levels and open questions were deliberate — don't firm
up hedged language without new evidence.

## Conventions

* Markdown wraps at ~90 columns; tables may exceed it.
* App `.mpy` build artifacts are committed on purpose (see `.gitignore`) so apps can be
  flashed without `mpy-cross`.
* MIT licensed.
