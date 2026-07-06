# Warehouse Keycard — Builder Scripts

Python scripts for headless KiCad schematic generation.

## Scripts

- `build_schematic.py` — Generates base schematic via kicad-sch-api
- `build_custom_lib.py` — Creates custom .kicad_sym symbol library
- `add_missing_components.py` — Adds SSD1306, MX25R3235F, USBLC6-2, U.FL connectors and wires
- `build_wk_rev2.py` — Top-level builder orchestrator
- `sym-lib-table` — KiCad symbol library table

## Usage

Run from Windows KiCad Python:
```
"C:\Program Files\KiCad\10.0\bin\python.exe" build_schematic.py
```

## Requirements

- KiCad 10.0+ bundled Python
- kicad-sch-api installed
