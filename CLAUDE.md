# slime-display

Display de música estilo Slime Rancher para a placa CYD ESP32-3248S035C.

Stack: C++ (PlatformIO) no firmware e Python no app do Windows.

Como rodar:
- Firmware: `cd firmware` e `pio run -t upload`
- App: `python -m venv pc\.venv`, depois `pc\.venv\Scripts\pip install -r pc\requirements.txt` e `pc\.venv\Scripts\python pc\slime_display.py`
- Exe: `tools\build_exe.bat`

Pastas principais: `firmware/`, `pc/`, `tools/`, `assets-src/`, `docs/`. Estado: HANDOFF-slime-display.md.

Mapa do sistema: mapa-sistema/projetos/slime-display.md (repo privado).
