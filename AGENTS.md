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
