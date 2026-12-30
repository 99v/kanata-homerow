# kanata-homerow

> **Environment-agnostic, cross-platform home-row keyboard layout for [Kanata](https://github.com).**
> Identical muscle memory from browsers and Wayland compositors (`Niri` / `Sway`) down to raw Linux `TTY`, Windows, and macOS.


> **Interactive Browser Trainer:** Try the zero-install [homerow-runner](https://github.com/99v/homerow-runner) OS simulator to practice these layers directly in your browser.

---

## Core Philosophy

Most keyboard-driven setups bind shortcuts to a specific window manager or application. By moving navigation, editing, and system modifiers down to the OS input layer via **Kanata**, your hands never leave the home row — whether you are browsing the web, tiling windows, editing code, or troubleshooting in a bare `TTY`.

---

## Progressive Profiles (`layouts/`)

Start with Level 0 and step up as your muscle memory adapts:
* **`layouts/00-caps-esc.kbd`** — Minimal entry point: `CapsLock <-> Esc` only.
* **`layouts/01-core.kbd`** — Core home-row modifiers (`Caps -> Esc/extra`, `Space -> Space/Super`, `' -> '/RCtrl`) + `HJKL` / `ASDF` / `UIOP`.
* **`layouts/02-numpad.kbd`** — Core + right-hand numpad (`Caps + E` -> `7890 / 456 / 123`).
* **`layouts/03-extended.kbd`** — Extended ergonomics: adds `caps-word` (hold `LShift`/`RShift`), wheel scroll (`W`/`S` in `extra`), and anti-misfire `Space -> Super` (`tap-hold-release-keys`).
* **`layouts/kanata.kbd`** — Default full-featured layout.

---

## Layer Architecture

### 1. `main` Layer (Home-Row Modifiers & Dual-Role Keys)
* **`CapsLock` (`@esc`):** Tap for `Esc` · Hold for **`extra` layer** (left pinky).
* **`Space` (`@mod`):** Tap for `Space` · Hold for **`Super` (`LMet`)** (thumb).
* **`'` (`@'`):** Tap for `'` · Hold for **`RCtrl`** (right pinky).
* **`LMet` (`@off`):** Toggle **`disabled` layer** (raw passthrough for gaming / VMs).

### 2. `extra` Layer (Hold `CapsLock`)
Everything needed for navigation and text editing stays directly under your resting fingers:

```text
  Q     W    [E:num]   R     T   │   Y    [U:Home] [I:End]  [O:PgUp] [P:PgDn]
[Caps] [A:Ctrl] [S:Spc] [D:Del] [F:Bspc] G │ [H:←]   [J:↓]    [K:↑]    [L:→]     ;
                                 │
                       [ Space: LShift ]  (hold thumb to select text)
```

### 3. `numpad` Layer (Hold `CapsLock` + `E`)
Instant right-hand numpad without moving off the home row:

```text
  . . . . . │ .  [7] [8] [9] [0]
  . . . [Bspc] │ .  [4] [5] [6]  .
  . . . . . │ .  [1] [2] [3]  .
```

---

## Quick Start (Cross-Platform)

### Linux / Windows / macOS
Validate and run the core layout directly with Kanata:

```bash
kanata --cfg layouts/kanata.kbd --check
kanata --cfg layouts/kanata.kbd
```

### Declarative NixOS Integration
Pull this repository into your `flake.nix` as a non-flake input (`flake = false`) and reference `layouts/kanata.kbd` directly in `services.kanata` — see [`integrations/nixos/default.nix`](integrations/nixos/default.nix).

---

## Repository Structure

<!-- AUTO:TREE -->
```text
kanata-homerow/
└── .envrc
└── .gitignore
└── AGENTS.md
└── CLAUDE.md
└── README.md
├── docs/
│   └── context-dump.md
│   └── glossary.md
│   └── todo.md
└── flake.lock
└── flake.nix
├── integrations/
│   ├── nixos/
│   │   └── default.nix
├── layouts/
│   └── 00-caps-esc.kbd
│   └── 01-core.kbd
│   └── 02-numpad.kbd
│   └── 03-extended.kbd
│   ├── common/
│   │   └── defcfg.kbd
│   │   └── defsrc.kbd
│   └── kanata.kbd
├── scripts/
│   └── build-dump.py
│   └── check-all.sh
│   └── pre-commit
│   └── sync-docs.py
```
<!-- /AUTO:TREE -->
