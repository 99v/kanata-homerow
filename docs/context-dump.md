# Repository Context Dump

> Auto-generated on commit.

## Repository Tree
```text
.envrc
.gitignore
AGENTS.md
CLAUDE.md
README.md
docs/context-dump.md
docs/glossary.md
docs/todo.md
flake.lock
flake.nix
integrations/nixos/default.nix
layouts/00-caps-esc.kbd
layouts/01-core.kbd
layouts/02-numpad.kbd
layouts/03-extended.kbd
layouts/common/defcfg.kbd
layouts/common/defsrc.kbd
layouts/kanata.kbd
scripts/build-dump.py
scripts/check-all.sh
scripts/pre-commit
scripts/sync-docs.py
```

## `.envrc`
```text
use flake

```

## `.gitignore`
```text
result
.direnv/
__pycache__/
*.log
*.tmp
dist/
.aipack
CONTEXT_BUNDLE.md

```

## `AGENTS.md`
```md
# Project Context & Rules (kanata-homerow)

## 1. Environment & Domain Rules
- **Host:** NixOS (`x86_64-linux`), Flakes + Lix, **No Home Manager**.
- **Dependencies:** Strictly declarative via `flake.nix` + `.envrc` (`use flake`).
- Keep the core layouts/kanata.kbd strictly OS-agnostic and display-server agnostic: do NOT hardcode Linux-only device paths (/dev/input/by-path/*) or WM-specific commands inside the portable core layout.
- Always validate every change to any .kbd file using 'kanata --cfg <file> --check' before committing.
- Maintain single-source-of-truth parity between layouts/kanata.kbd layers (main, extra, numpad, disabled), the interactive HTML/CSS finger demo in demo/, and ASCII diagrams in README.md.
- Write all public documentation (README.md, demo/, code comments) and AGENTS.md in clean technical English; keep personal notes in docs/glossary.md in Russian.
- Isolate NixOS declarative integration snippets in integrations/nixos/ and reference this repository as a 'flake = false' input in ~/.dotfiles without Home Manager.

## 2. Repository Tree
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

## 3. Commit & Output Style
- **Commits:** Conventional Commits (`feat(lab): ...`, `docs(notes): ...`).
- **Output:** Concise, copy-pasteable `bash`/`python3` commands first.

```

## `CLAUDE.md`
```md
# Project Context & Rules (kanata-homerow)

## 1. Environment & Domain Rules
- **Host:** NixOS (`x86_64-linux`), Flakes + Lix, **No Home Manager**.
- **Dependencies:** Strictly declarative via `flake.nix` + `.envrc` (`use flake`).
- Keep the core layouts/kanata.kbd strictly OS-agnostic and display-server agnostic: do NOT hardcode Linux-only device paths (/dev/input/by-path/*) or WM-specific commands inside the portable core layout.
- Always validate every change to any .kbd file using 'kanata --cfg <file> --check' before committing.
- Maintain single-source-of-truth parity between layouts/kanata.kbd layers (main, extra, numpad, disabled), the interactive HTML/CSS finger demo in demo/, and ASCII diagrams in README.md.
- Write all public documentation (README.md, demo/, code comments) and AGENTS.md in clean technical English; keep personal notes in docs/glossary.md in Russian.
- Isolate NixOS declarative integration snippets in integrations/nixos/ and reference this repository as a 'flake = false' input in ~/.dotfiles without Home Manager.

## 2. Repository Tree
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

## 3. Commit & Output Style
- **Commits:** Conventional Commits (`feat(lab): ...`, `docs(notes): ...`).
- **Output:** Concise, copy-pasteable `bash`/`python3` commands first.

```

## `README.md`
```md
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

```

## `docs/glossary.md`
```md
# Глоссарий (kanata-homerow)

- **kanata** — Кроссплатформенный демон переназначения клавиш на уровне ядра/ОС (evdev в Linux, Interception/LLHook в Windows, Karabiner DriverKit в macOS).
- **main** — Базовый слой раскладки: CapsLock работает как Esc при тапе и удерживает слой extra; Space — пробел при тапе и Super (lmet) при удержании; апостроф (') — символ при тапе и RCtrl при удержании.
- **extra** — Навигационный слой при удержании CapsLock: HJKL — стрелки, UIOP — Home/End/PgUp/PgDn, ASDF — LCtrl/Space/Del/Backspace, пробел — LShift для выделения текста, E — переход в слой numpad.
- **numpad** — Цифровой блок под правой рукой (UIOP -> 7890, JKL -> 456, M,. -> 123) с сохранением Backspace на F.
- **disabled** — Слой полного отключения ремаппинга (raw passthrough), переключаемый по LMet для игр и виртуальных машин.

```

## `docs/todo.md`
```md
# План задачи: Модульная архитектура kanata-homerow и интерактивные стенды

- [x] **Этап 1. Подготовка и базовый каркас**
  - [x] Развернуть изолированный OS-agnostic репозиторий `kanata-homerow` и интро-демо (`demo/index.html`).
  - [x] Добавить первый атомарный модуль `layouts/00-caps-esc.kbd` (CapsLock -> Esc без перегруза).
- [x] **Этап 2. Ступенчатая архитектура модулей и интерактивный симулятор ОС**
  - [x] Вынести общие примитивы (`defcfg`, `defsrc`, `disabled`) в `layouts/common/` и разделить уровни на `01-core.kbd`, `02-numpad.kbd` и `03-extended.kbd` (`caps-word`, скролл колесом в `extra`, `require-prior-idle` для `Space -> Super`).
  - [x] Вынести интерактивный браузерный симулятор ОС в отдельный репозиторий `homerow-runner` (`M0..M3`, 4 сцены ОС, телеметрия пробега пальцев).
  - [x] Добавить скрипт `scripts/check-all.sh` для пакетной проверки всех `.kbd`-профилей через `kanata --check`.
- [ ] **Этап 3. Проверка, публикация и промо**
  - [ ] Провалидировать рендер симулятора через headless `chromium` и записать короткое демо-видео (`.mp4`) для GitHub и Reddit.

```

## `flake.nix`
```nix
{
  description = "Cross-platform, environment-agnostic home-row keyboard layout for Kanata (works identically across GUI apps, Wayland compositors, raw TTY, Linux, Windows, and macOS)";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
    in {
      devShells.x86_64-linux.default = pkgs.mkShell {
        packages = with pkgs; [
          python312
          kanata
          jq
          python3
        ];
      };
    };
}

```

## `integrations/nixos/default.nix`
```nix
# Declarative NixOS integration snippet (no Home Manager required)
# 1. Add this repo to flake.nix inputs:
#    kanata-homerow = { url = "github:99v/kanata-homerow"; flake = false; };
# 2. Point services.kanata configFile to "${inputs.kanata-homerow}/layouts/kanata.kbd"

{ config, lib, inputs, ... }:

{
  services.kanata = {
    enable = true;
    keyboards.keys = {
      devices = [ "/dev/input/by-path/platform-i8042-serio-0-event-kbd" ];
      configFile = "${inputs.kanata-homerow}/layouts/kanata.kbd";
      extraArgs = [ "-q" ];
    };
  };

  systemd.services."kanata-keys".serviceConfig = {
    Type = lib.mkForce "simple";
    CPUSchedulingPolicy = "idle";
  };
}

```

## `layouts/00-caps-esc.kbd`
```kbd
;; Level 0: Minimal entry-point module for Kanata
;; Maps CapsLock -> Esc (and Esc -> CapsLock) without extra layers or modifiers.
;; Ideal first step to feel home-row ergonomics in browsers, editors, WMs, and raw TTY.

(defcfg
  process-unmapped-keys yes
)

(defsrc
  esc  caps
)

(deflayer main
  caps esc
)

```

## `layouts/01-core.kbd`
```kbd
;; Level 1: Core Home-Row Layout (Navigation + Editing + Dual-Role Modifiers)
(include common/defcfg.kbd)
(include common/defsrc.kbd)

(defalias
  esc (tap-hold-release 200 200 esc (layer-toggle extra))
  mod (multi f13 (tap-hold-release 200 200 spc lmet))
  '   (multi f13 (tap-hold-release 200 200 ' rctl))
  off (layer-switch disabled)
  on  (layer-switch main)
)

(deflayer main
  caps
  grv  1    2    3    4    5    6    7    8    9    0    -    =    bspc
  tab  q    w    e    r    t    y    u    i    o    p    [    ]    \
  @esc a    s    d    f    g    h    j    k    l    ;    @'   ret
  lsft z    x    c    v    b    n    m    ,    .    /    rsft
  lctl @off lalt           @mod           ralt cmps rctl
)

(deflayer extra
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    home end  pgup pgdn _    _    _    _
  _    lctl spc  del  bspc _    left down up   rght _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _              lsft           _    _    _
)

(deflayer disabled
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    @on  _              _              _    _    _
)

```

## `layouts/02-numpad.kbd`
```kbd
;; Level 2: Core Home-Row + Right-Hand Numpad (Caps + E)
(include common/defcfg.kbd)
(include common/defsrc.kbd)

(defalias
  esc (tap-hold-release 200 200 esc (layer-toggle extra))
  mod (multi f13 (tap-hold-release 200 200 spc lmet))
  '   (multi f13 (tap-hold-release 200 200 ' rctl))
  num (layer-toggle numpad)
  off (layer-switch disabled)
  on  (layer-switch main)
)

(deflayer main
  caps
  grv  1    2    3    4    5    6    7    8    9    0    -    =    bspc
  tab  q    w    e    r    t    y    u    i    o    p    [    ]    \
  @esc a    s    d    f    g    h    j    k    l    ;    @'   ret
  lsft z    x    c    v    b    n    m    ,    .    /    rsft
  lctl @off lalt           @mod           ralt cmps rctl
)

(deflayer extra
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    @num _    _    home end  pgup pgdn _    _    _    _
  _    lctl spc  del  bspc _    left down up   rght _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _              lsft           _    _    _
)

(deflayer numpad
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    7    8    9    0    _    _    _
  _    _    _    _    bspc _    _    4    5    6    _    _    _
  _    _    _    _    _    _    _    1    2    3    _    _
  _    _    _              lsft           _    _    _
)

(deflayer disabled
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    @on  _              _              _    _    _
)

```

## `layouts/03-extended.kbd`
```kbd
;; Level 3: Extended Ergonomics (Core + Numpad + Caps-Word + Wheel Scroll + Anti-Misfire Space)
(include common/defcfg.kbd)
(include common/defsrc.kbd)

(defalias
  esc (tap-hold-release 200 200 esc (layer-toggle extra))
  mod (multi f13 (tap-hold-release-keys 200 200 spc lmet (a s d f g h j k l q w e r t y u i o p z x c v b n m)))
  '   (multi f13 (tap-hold-release 200 200 ' rctl))
  num (layer-toggle numpad)
  cw  (caps-word 2000)
  mwu (mwheel-up 50 120)
  mwd (mwheel-down 50 120)
  off (layer-switch disabled)
  on  (layer-switch main)
)

(deflayer main
  caps
  grv  1    2    3    4    5    6    7    8    9    0    -    =    bspc
  tab  q    w    e    r    t    y    u    i    o    p    [    ]    \
  @esc a    s    d    f    g    h    j    k    l    ;    @'   ret
  (tap-hold-release 200 200 lsft @cw) z x c v b n m , . / (tap-hold-release 200 200 rsft @cw)
  lctl @off lalt           @mod           ralt cmps rctl
)

(deflayer extra
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    @mwu @num _    _    home end  pgup pgdn _    _    _    _
  _    lctl @mwd del  bspc _    left down up   rght _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _              lsft           _    _    _
)

(deflayer numpad
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    7    8    9    0    _    _    _
  _    _    _    _    bspc _    _    4    5    6    _    _    _
  _    _    _    _    _    _    _    1    2    3    _    _
  _    _    _              lsft           _    _    _
)

(deflayer disabled
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    @on  _              _              _    _    _
)

```

## `layouts/common/defcfg.kbd`
```kbd
(defcfg
  ;; Keep defcfg strictly OS-agnostic and display-server agnostic.
  process-unmapped-keys yes
)

```

## `layouts/common/defsrc.kbd`
```kbd
(defsrc
  esc
  grv  1    2    3    4    5    6    7    8    9    0    -    =    bspc
  tab  q    w    e    r    t    y    u    i    o    p    [    ]    \
  caps a    s    d    f    g    h    j    k    l    ;    '    ret
  lsft z    x    c    v    b    n    m    ,    .    /    rsft
  lctl lmet lalt           spc            ralt cmps rctl
)

```

## `layouts/kanata.kbd`
```kbd
;; Cross-platform, environment-agnostic home-row layout for Kanata
;; Works identically across GUI apps, Wayland/X11 compositors, raw TTY, Linux, Windows, and macOS.

(defcfg
  ;; Keep defcfg OS-agnostic. Specify device paths (e.g. linux-dev) via CLI flags or service config.
  process-unmapped-keys yes
)

(defsrc
  esc
  grv  1    2    3    4    5    6    7    8    9    0    -    =    bspc
  tab  q    w    e    r    t    y    u    i    o    p    [    ]    \
  caps a    s    d    f    g    h    j    k    l    ;    '    ret
  lsft z    x    c    v    b    n    m    ,    .    /    rsft
  lctl lmet lalt           spc            ralt cmps rctl
)

(defalias
  esc (tap-hold-release 200 200 esc (layer-toggle extra))
  mod (multi f13 (tap-hold-release 200 200 spc lmet))
  '   (multi f13 (tap-hold-release 200 200 ' rctl))
  num (layer-toggle numpad)
  off (layer-switch disabled)
  on  (layer-switch main)
)

(deflayer main
  caps
  grv  1    2    3    4    5    6    7    8    9    0    -    =    bspc
  tab  q    w    e    r    t    y    u    i    o    p    [    ]    \
  @esc a    s    d    f    g    h    j    k    l    ;    @'   ret
  lsft z    x    c    v    b    n    m    ,    .    /    rsft
  lctl @off lalt           @mod           ralt cmps rctl
)

(deflayer extra
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    @num _    _    home end  pgup pgdn _    _    _    _
  _    lctl spc  del  bspc _    left down up   rght _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _              lsft           _    _    _
)

(deflayer numpad
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    7    8    9    0    _    _    _
  _    _    _    _    bspc _    _    4    5    6    _    _    _
  _    _    _    _    _    _    _    1    2    3    _    _
  _    _    _              lsft           _    _    _
)

(deflayer disabled
  _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _    _
  _    _    _    _    _    _    _    _    _    _    _    _
  _    @on  _              _              _    _    _
)

```

## `scripts/build-dump.py`
```py
#!/usr/bin/env python3
from pathlib import Path
import subprocess

out = Path("docs/context-dump.md")
out.parent.mkdir(parents=True, exist_ok=True)
files = sorted(subprocess.check_output(["git", "ls-files"], text=True).splitlines())

buf = [
    "# Repository Context Dump\n\n> Auto-generated on commit.\n\n",
    "## Repository Tree\n```text\n" + "\n".join(files) + "\n```\n\n",
]
for f in files:
    if f in ("flake.lock", "docs/context-dump.md"):
        continue
    p = Path(f)
    if p.is_file():
        ext = p.suffix.lstrip(".") or "text"
        buf.append(f"## `{f}`\n```{ext}\n{p.read_text()}\n```\n\n")

out.write_text("".join(buf))

```

## `scripts/check-all.sh`
```sh
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

for cfg in layouts/00-caps-esc.kbd layouts/01-core.kbd layouts/02-numpad.kbd layouts/03-extended.kbd layouts/kanata.kbd; do
  echo "Checking $cfg..."
  kanata --cfg "$cfg" --check
done
echo "All layouts valid!"

```

## `scripts/pre-commit`
```text
#!/usr/bin/env python3
import shutil, subprocess

if shutil.which("gitleaks"):
    subprocess.run(["gitleaks", "protect", "--staged", "--no-banner", "--redact"], check=True)
subprocess.run(["python3", "scripts/sync-docs.py"], check=True)
subprocess.run(["python3", "scripts/build-dump.py"], check=True)
subprocess.run(["git", "add", "README.md", "AGENTS.md", "docs/context-dump.md"], check=True)
if shutil.which("gitleaks"):
    subprocess.run(["gitleaks", "protect", "--staged", "--no-banner", "--redact"], check=True)

```

## `scripts/sync-docs.py`
```py
#!/usr/bin/env python3
from pathlib import Path
import re, subprocess

def replace_marker(file_path: Path, marker: str, new_body: str) -> None:
    if not file_path.exists():
        return
    text = file_path.read_text()
    pattern = re.compile(rf"(<!-- AUTO:{marker} -->\n).*?(<!-- /AUTO:{marker} -->)", re.DOTALL)
    updated, count = pattern.subn(rf"\1{new_body}\n\2", text, count=1)
    if count == 1 and updated != text:
        file_path.write_text(updated)

files = sorted(subprocess.check_output(["git", "ls-files"], text=True).splitlines())
lines = ["kanata-homerow/"]
dirs_seen = set()
for f in files:
    parts = f.split("/")
    for i in range(1, len(parts)):
        d = "/".join(parts[:i])
        if d not in dirs_seen:
            dirs_seen.add(d)
            lines.append("│   " * (i - 1) + f"├── {parts[i-1]}/")
    lines.append("│   " * (len(parts) - 1) + f"└── {parts[-1]}")

block = "```text\n" + "\n".join(lines) + "\n```"
replace_marker(Path("README.md"), "TREE", block)
replace_marker(Path("AGENTS.md"), "TREE", block)

```

