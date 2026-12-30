# Repository Context Dump

> Auto-generated on commit.

## Repository Tree
```text
.envrc
.gitignore
AGENTS.md
CLAUDE.md
README.md
demo/index.html
docs/context-dump.md
docs/glossary.md
docs/todo.md
flake.lock
flake.nix
integrations/nixos/default.nix
layouts/00-caps-esc.kbd
layouts/kanata.kbd
scripts/build-dump.py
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
├── demo/
│   └── index.html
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
│   └── kanata.kbd
├── scripts/
│   └── build-dump.py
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
├── demo/
│   └── index.html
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
│   └── kanata.kbd
├── scripts/
│   └── build-dump.py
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

---

## Core Philosophy

Most keyboard-driven setups bind shortcuts to a specific window manager or application. By moving navigation, editing, and system modifiers down to the OS input layer via **Kanata**, your hands never leave the home row — whether you are browsing the web, tiling windows, editing code, or troubleshooting in a bare `TTY`.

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
├── demo/
│   └── index.html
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
│   └── kanata.kbd
├── scripts/
│   └── build-dump.py
│   └── pre-commit
│   └── sync-docs.py
```
<!-- /AUTO:TREE -->

```

## `demo/index.html`
```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>kanata-homerow — Interactive Finger Demo</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:#1a1b26;color:#c0caf5;font-family:ui-monospace,monospace;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px;gap:16px}
h1{font-size:1.35rem;color:#7aa2f7;text-align:center}
p{font-size:.9rem;color:#828bb8;text-align:center}
.ctrls{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}
button{background:#24283b;color:#c0caf5;border:1px solid #565f89;padding:7px 13px;font-family:inherit;cursor:pointer}
button.active{background:#3b4261;border-color:#7aa2f7;color:#fff;font-weight:bold}
.bar{background:#24283b;border:1px solid #565f89;padding:9px 16px;width:100%;max-width:840px;display:flex;justify-content:space-between;font-size:.85rem}
.badge{padding:2px 8px;background:#2f3549;color:#7aa2f7;font-weight:bold}
.badge.extra{color:#bb9af7}.badge.numpad{color:#9ece6a}
.kbd{background:#16161e;border:2px solid #565f89;padding:14px;display:flex;flex-direction:column;gap:7px;width:100%;max-width:840px}
.row{display:flex;gap:7px}
.key{height:52px;flex:1;background:#1f2335;border:1px solid #292e42;color:#414868;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;transition:all .14s ease}
.w15{flex:1.5}.w175{flex:1.75}.w2{flex:2}.w225{flex:2.25}.w6{flex:6}
.key.focus{background:#292e42;border-color:#565f89;color:#c0caf5}
.key.home::after{content:"";position:absolute;bottom:4px;width:12px;height:2px;background:#7dcfff}
.key .m{font-size:.9rem;font-weight:bold}.key .s{font-size:.68rem;color:#7dcfff;margin-top:2px}
.key.pressed{transform:translateY(3px);background:#3b4261!important;border-color:#7dcfff!important;color:#fff!important}
.key.held{transform:translateY(2px);background:#41355a!important;border-color:#bb9af7!important;color:#fff!important}
</style>
</head>
<body>
<h1>kanata-homerow — Zero-Travel Home-Row Intro</h1>
<p>Inactive keys stay dimmed. Only resting home-row &amp; thumb keys animate across GUI, Niri/Sway, and raw TTY.</p>
<div class="ctrls">
  <button id="b-demo" class="active" onclick="startDemo()">Auto Intro Loop</button>
  <button id="b-main" onclick="setLayer('main')">Layer: main</button>
  <button id="b-extra" onclick="setLayer('extra')">Layer: extra (Hold Caps)</button>
  <button id="b-numpad" onclick="setLayer('numpad')">Layer: numpad (Caps + E)</button>
</div>
<div class="bar">
  <div>Layer: <span id="lbadge" class="badge">main</span></div>
  <div id="act">Resting on home row (A S D F - H J K L)</div>
</div>
<div class="kbd" id="kbd"></div>
<script>
const ROWS = [[["grv", "`", ""], ["1", "1", ""], ["2", "2", ""], ["3", "3", ""], ["4", "4", ""], ["5", "5", ""], ["6", "6", ""], ["7", "7", ""], ["8", "8", ""], ["9", "9", ""], ["0", "0", ""], ["-", "-", ""], ["=", "=", ""], ["bspc", "Bspc", "w2"]], [["tab", "Tab", "w15"], ["q", "Q", ""], ["w", "W", ""], ["e", "E", ""], ["r", "R", ""], ["t", "T", ""], ["y", "Y", ""], ["u", "U", ""], ["i", "I", ""], ["o", "O", ""], ["p", "P", ""], ["[", "[", ""], ["]", "]", ""], ["\\", "\\", "w15"]], [["caps", "Caps", "w175"], ["a", "A", ""], ["s", "S", ""], ["d", "D", ""], ["f", "F", "home"], ["g", "G", ""], ["h", "H", ""], ["j", "J", "home"], ["k", "K", ""], ["l", "L", ""], [";", ";", ""], ["'", "'", ""], ["ret", "Enter", "w225"]], [["lsft", "Shift", "w225"], ["z", "Z", ""], ["x", "X", ""], ["c", "C", ""], ["v", "V", ""], ["b", "B", ""], ["n", "N", ""], ["m", "M", ""], [",", ",", ""], [".", ".", ""], ["/", "/", ""], ["rsft", "Shift", "w225"]], [["lctl", "Ctrl", "w15"], ["lmet", "Super", ""], ["lalt", "Alt", ""], ["spc", "Space", "w6"], ["ralt", "Alt", ""], ["rctl", "Ctrl", "w15"]]];
const kbd = document.getElementById("kbd");
ROWS.forEach(r => {
  const rd = document.createElement("div"); rd.className = "row";
  r.forEach(([code, lbl, cls]) => {
    const k = document.createElement("div");
    k.className = "key" + (cls ? " " + cls : "");
    k.dataset.k = code;
    k.innerHTML = `<span class="m">${lbl}</span><span class="s"></span>`;
    rd.appendChild(k);
  });
  kbd.appendChild(rd);
});
const LAYERS = {
  main: {badge:"main",cls:"",focus:["caps","a","s","d","f","h","j","k","l","'","spc"],subs:{caps:"Esc / extra",a:"LCtrl",s:"Space",d:"Del",f:"Bspc",h:"Left",j:"Down",k:"Up",l:"Right","'":"' / RCtrl",spc:"Space / Super"}},
  extra: {badge:"extra (Caps held)",cls:"extra",focus:["caps","e","a","s","d","f","u","i","o","p","h","j","k","l","spc"],subs:{caps:"HELD",e:"numpad",a:"LCtrl",s:"Space",d:"Del",f:"Bspc",u:"Home",i:"End",o:"PgUp",p:"PgDn",h:"Left",j:"Down",k:"Up",l:"Right",spc:"LShift (Select)"}},
  numpad: {badge:"numpad (Caps + E)",cls:"numpad",focus:["caps","e","f","u","i","o","p","j","k","l","m",",","."],subs:{caps:"HELD",e:"HELD",f:"Bspc",u:"7",i:"8",o:"9",p:"0",j:"4",k:"5",l:"6",m:"1",",":"2",".":"3"}}
};
let timer = null;
function setLayer(name, manual = true) {
  if (manual && timer) { clearInterval(timer); timer = null; document.getElementById("b-demo").classList.remove("active"); }
  document.querySelectorAll(".ctrls button").forEach(b => { if (b.id !== "b-demo") b.classList.remove("active"); });
  if (manual) document.getElementById("b-" + name).classList.add("active");
  document.querySelectorAll(".key").forEach(el => { el.classList.remove("focus","pressed","held"); el.querySelector(".s").textContent = ""; });
  const cfg = LAYERS[name];
  const lb = document.getElementById("lbadge");
  lb.textContent = cfg.badge; lb.className = "badge " + cfg.cls;
  cfg.focus.forEach(c => {
    const el = document.querySelector(`.key[data-k="${c}"]`);
    if (el) { el.classList.add("focus"); el.querySelector(".s").textContent = cfg.subs[c] || ""; }
  });
}
function press(held, tapped, msg) {
  document.querySelectorAll(".key").forEach(el => el.classList.remove("pressed","held"));
  held.forEach(c => document.querySelector(`.key[data-k="${c}"]`)?.classList.add("held"));
  tapped.forEach(c => document.querySelector(`.key[data-k="${c}"]`)?.classList.add("pressed"));
  document.getElementById("act").textContent = msg;
}
const STEPS = [
  () => { setLayer("main", false); press([], ["caps"], "Tap CapsLock -> Esc (Vim, Browser & raw TTY)"); },
  () => { setLayer("extra", false); press(["caps"], ["j"], "Hold Caps + J -> Cursor Down without leaving home row"); },
  () => { setLayer("extra", false); press(["caps"], ["k"], "Hold Caps + K -> Cursor Up"); },
  () => { setLayer("extra", false); press(["caps","spc"], ["l"], "Hold Caps + Space (LShift) + L -> Select text"); },
  () => { setLayer("extra", false); press(["caps"], ["f"], "Hold Caps + F -> Backspace under index finger"); },
  () => { setLayer("extra", false); press(["caps"], ["d"], "Hold Caps + D -> Delete under middle finger"); },
  () => { setLayer("main", false); press(["spc"], ["l"], "Hold Space (Super) + L -> Next window in Niri / Sway"); },
  () => { setLayer("numpad", false); press(["caps","e"], ["u","i","o"], "Hold Caps + E -> Right-hand Numpad (7 8 9 0 / 4 5 6 / 1 2 3)"); }
];
function startDemo() {
  if (timer) clearInterval(timer);
  document.querySelectorAll(".ctrls button").forEach(b => b.classList.remove("active"));
  document.getElementById("b-demo").classList.add("active");
  let i = 0; STEPS[0]();
  timer = setInterval(() => { i = (i + 1) % STEPS.length; STEPS[i](); }, 1700);
}
startDemo();
</script>
</body>
</html>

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
- [ ] **Этап 2. Ступенчатая архитектура модулей и интерактивный симулятор ОС**
  - [ ] Вынести общие примитивы (`defcfg`, `defsrc`, `disabled`) в `layouts/common/` и разделить уровни на `01-core.kbd`, `02-numpad.kbd` и `03-extended.kbd` (`caps-word`, скролл колесом в `extra`, `require-prior-idle` для `Space -> Super`).
  - [ ] Собрать интерактивный браузерный симулятор ОС (`demo/os-sim.html`): всплывающие окна/модалки/Vim-попапы, закрываемые физическим нажатием `CapsLock` (и `Esc`) прямо в браузере, со счётчиком сэкономленного пробега мизинца и вовлечением пользователя.
  - [ ] Добавить скрипт `scripts/check-all.sh` для пакетной проверки всех `.kbd`-профилей через `kanata --check`.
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
      chromium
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

