# Глоссарий (kanata-homerow)

- **kanata** — Кроссплатформенный демон переназначения клавиш на уровне ядра/ОС (evdev в Linux, Interception/LLHook в Windows, Karabiner DriverKit в macOS).
- **main** — Базовый слой раскладки: CapsLock работает как Esc при тапе и удерживает слой extra; Space — пробел при тапе и Super (lmet) при удержании; апостроф (') — символ при тапе и RCtrl при удержании.
- **extra** — Навигационный слой при удержании CapsLock: HJKL — стрелки, UIOP — Home/End/PgUp/PgDn, ASDF — LCtrl/Space/Del/Backspace, пробел — LShift для выделения текста, E — переход в слой numpad.
- **numpad** — Цифровой блок под правой рукой (UIOP -> 7890, JKL -> 456, M,. -> 123) с сохранением Backspace на F.
- **disabled** — Слой полного отключения ремаппинга (raw passthrough), переключаемый по LMet для игр и виртуальных машин.
