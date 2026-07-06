#!/usr/bin/env python3
"""
Build warehouse_keycard_rev2.kicad_sym — custom symbol library
Format validated against TPS3831 in Power_Supervisor.kicad_sym (KiCad 10.0.4).

CRITICAL LESSON (2026-07-05):
  - Symbol names in .kicad_sym files: BASE NAMES ONLY (e.g. "SSD1306")
    Do NOT prefix with library name. The lib_id is "libname:symbol" at usage time.
  - Pin types must use KiCad keywords: "input", "output", "bidirectional", "power_in", "power_out", "passive"
    NOT "bidir", "unspecified" (those are internal kicad-sch-api names only)
"""
import uuid
import sexpdata

def mkuuid():
    return str(uuid.uuid4())

PIN_TPL = (
    '\t\t\t(pin {etype} line\n'
    '\t\t\t\t(at {px} {py} 0)\n'
    '\t\t\t\t(length 2.54)\n'
    '\t\t\t\t(name "{pname}"\n'
    '\t\t\t\t\t(effects\n'
    '\t\t\t\t\t\t(font\n'
    '\t\t\t\t\t\t\t(size 1.27 1.27)\n'
    '\t\t\t\t\t\t)\n'
    '\t\t\t\t\t)\n'
    '\t\t\t\t)\n'
    '\t\t\t\t(number "{number}"\n'
    '\t\t\t\t\t(effects\n'
    '\t\t\t\t\t\t(font\n'
    '\t\t\t\t\t\t\t(size 1.27 1.27)\n'
    '\t\t\t\t\t\t)\n'
    '\t\t\t\t\t)\n'
    '\t\t\t\t)\n'
    '\t\t\t)\n'
)

def make_symbol(name, refs, pins, description="", keywords="", fp_filter=""):
    sym_uuid = mkuuid()

    props = ""
    for prop_name, prop_val, px, py, hide in refs:
        hide_str = " (hide yes)" if hide else ""
        props += (
            '\t\t(property "' + prop_name + '" "' + prop_val + '"\n'
            '\t\t\t(at ' + str(px) + ' ' + str(py) + ' 0)\n'
            '\t\t\t(show_name no)' + hide_str + '\n'
            '\t\t\t(effects\n'
            '\t\t\t\t(font\n'
            '\t\t\t\t\t(size 1.27 1.27)\n'
            '\t\t\t\t)\n'
            '\t\t\t\t(justify left)\n'
            '\t\t\t)\n'
            '\t\t)\n'
        )

    if description:
        props += (
            '\t\t(property "Description" "' + description + '"\n'
            '\t\t\t(at 0 0 0)\n'
            '\t\t\t(show_name no)\n'
            '\t\t\t(hide yes)\n'
            '\t\t\t(effects\n'
            '\t\t\t\t(font\n'
            '\t\t\t\t\t(size 1.27 1.27)\n'
            '\t\t\t\t)\n'
            '\t\t\t)\n'
            '\t\t)\n'
        )

    if keywords:
        props += (
            '\t\t(property "ki_keywords" "' + keywords + '"\n'
            '\t\t\t(at 0 0 0)\n'
            '\t\t\t(show_name no)\n'
            '\t\t\t(hide yes)\n'
            '\t\t\t(effects\n'
            '\t\t\t\t(font\n'
            '\t\t\t\t\t(size 1.27 1.27)\n'
            '\t\t\t\t)\n'
            '\t\t\t)\n'
            '\t\t)\n'
        )

    if fp_filter:
        props += (
            '\t\t(property "ki_fp_filters" "' + fp_filter + '"\n'
            '\t\t\t(at 0 0 0)\n'
            '\t\t\t(show_name no)\n'
            '\t\t\t(hide yes)\n'
            '\t\t\t(effects\n'
            '\t\t\t\t(font\n'
            '\t\t\t\t\t(size 1.27 1.27)\n'
            '\t\t\t\t)\n'
            '\t\t\t)\n'
            '\t\t)\n'
        )

    unit0 = (
        '\t\t(symbol "' + name + '_0_1"\n'
        '\t\t\t(rectangle\n'
        '\t\t\t\t(start -7.62 -25.4)\n'
        '\t\t\t\t(end 7.62 25.4)\n'
        '\t\t\t\t(stroke\n'
        '\t\t\t\t\t(width 0.254)\n'
        '\t\t\t\t\t(type default)\n'
        '\t\t\t\t)\n'
        '\t\t\t\t(fill\n'
        '\t\t\t\t\t(type background)\n'
        '\t\t\t\t)\n'
        '\t\t\t)\n'
        '\t\t)\n'
    )

    pin_lines = []
    for number, pname, px, py, etype in pins:
        pin_lines.append(PIN_TPL.format(etype=etype, px=px, py=py, pname=pname, number=number))
    unit1 = '\t\t(symbol "' + name + '_1_1"\n' + ''.join(pin_lines) + '\t\t)\n'

    return (
        '\t(symbol "' + name + '"\n'
        '\t\t(pin_names\n'
        '\t\t\t(offset 0.254)\n'
        '\t\t)\n'
        '\t\t(exclude_from_sim no)\n'
        '\t\t(in_bom yes)\n'
        '\t\t(on_board yes)\n'
        '\t\t(in_pos_files yes)\n'
        '\t\t(duplicate_pin_numbers_are_jumpers no)\n'
        + props + unit0 + unit1 +
        '\t)\n'
    )


# ─── SSD1306 8-pin I2C OLED ───────────────────────────────────────────────
# Left: 1=GND(y=0), 2=VCC(y=7.62), 3=NC(y=15.24)
# Right: 4=SCL(y=7.62), 5=SDA(y=0), 6=RES(y=-7.62), 7=DC(y=-15.24), 8=CS(y=-22.86)
SSD1306 = make_symbol(
    name="SSD1306",
    refs=[
        ("Reference", "U",   2.54,  8.89, False),
        ("Value",     "SSD1306", 2.54, 6.35, False),
        ("Footprint", "",        0,   -15.24, True),
        ("Datasheet", "https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf", 0, 0, True),
    ],
    pins=[
        ("1", "GND", -10.16,   0,     "power_in"),
        ("2", "VCC", -10.16,   7.62,  "power_in"),
        ("3", "NC",  -10.16,  15.24,  "passive"),
        ("4", "SCL",  10.16,   7.62,  "bidirectional"),
        ("5", "SDA",  10.16,   0,     "bidirectional"),
        ("6", "RES",  10.16,  -7.62,  "output"),
        ("7", "DC",   10.16, -15.24,  "output"),
        ("8", "CS",   10.16, -22.86,  "passive"),
    ],
    description="SSD1306 OLED LCD Controller 128x64 I2C",
    keywords="oled lcd display 128x64 i2c",
    fp_filter="Module:SSD1306*",
)

# ─── MX25R3235F 8-pin SPI Flash ───────────────────────────────────────────
# Left: 1=CS(-15.24), 2=SO(-7.62), 3=WP(0), 4=GND(7.62)
# Right: 5=SI(7.62), 6=SCK(0), 7=HOLD(-7.62), 8=VCC(-15.24)
MX25R3235F = make_symbol(
    name="MX25R3235F",
    refs=[
        ("Reference", "U",   2.54,  8.89, False),
        ("Value",     "MX25R3235F", 2.54, 6.35, False),
        ("Footprint", "",               0,   -15.24, True),
        ("Datasheet", "https://www.macronix.com/Lists/Datasheet/Attachments/7424/MX25R3235F%20Wide%20Range%20v1.8.pdf", 0, 0, True),
    ],
    pins=[
        ("1", "CS",   -10.16, -15.24, "input"),
        ("2", "SO",   -10.16,  -7.62, "output"),
        ("3", "WP",   -10.16,    0,    "input"),
        ("4", "GND",  -10.16,   7.62,  "power_in"),
        ("5", "SI",    10.16,   7.62,  "input"),
        ("6", "SCK",  10.16,    0,     "input"),
        ("7", "HOLD", 10.16,  -7.62,  "input"),
        ("8", "VCC",  10.16, -15.24,  "power_in"),
    ],
    description="MX25R3235F 32Mbit Serial Flash SPI",
    keywords="flash memory spi 32mbit",
    fp_filter="Package_SO:SOIC-8_3.9x4.9mm_P1.27mm*",
)

# ─── USBLC6-2 6-pin USB ESD protector ─────────────────────────────────────
# SOT-23-6: 1=DP_conn(y=7.62), 2=GND(y=0), 3=DN_conn(y=-7.62) | 4=DN_mcu(y=-7.62), 5=VCC(y=0), 6=DP_mcu(y=7.62)
USBLC6_2 = make_symbol(
    name="USBLC6-2",
    refs=[
        ("Reference", "U",        2.54,  8.89, False),
        ("Value",     "USBLC6-2SC6", 2.54, 6.35, False),
        ("Footprint", "",          0,   -15.24, True),
        ("Datasheet", "https://www.st.com/resource/en/datasheet/usblc6.pdf", 0, 0, True),
    ],
    pins=[
        ("1", "DP_CONN", -10.16,  7.62, "bidirectional"),
        ("2", "GND",     -10.16,   0,   "power_in"),
        ("3", "DN_CONN", -10.16, -7.62, "bidirectional"),
        ("4", "DN_MCU",   10.16, -7.62, "bidirectional"),
        ("5", "VCC",      10.16,   0,    "power_in"),
        ("6", "DP_MCU",   10.16,  7.62, "bidirectional"),
    ],
    description="USBLC6-2SC6 USB 2.0 ESD Protection SOT-23-6",
    keywords="usb esd protection tvdiode",
    fp_filter="Package_TO_SOT_SMD:SOT-23-6*",
)

# ─── U.FL-R-SMT 2-pin RF connector ───────────────────────────────────────
UF_L = make_symbol(
    name="UFL-R-SMT",
    refs=[
        ("Reference", "J",          2.54,  8.89, False),
        ("Value",     "U.FL-R-SMT", 2.54,  6.35, False),
        ("Footprint", "",            0,   -15.24, True),
    ],
    pins=[
        ("1", "GND", -10.16,  0, "power_in"),
        ("2", "RF",   10.16,  0, "bidirectional"),
    ],
    description="U.FL-R-SMT-1 2GHz RF Connector",
    keywords="rf connector ufl antenna",
    fp_filter="Connector*UFL*",
)

# ─── Assemble ───────────────────────────────────────────────────────────────
OUT = "C:/Users/user/Desktop/warehouse_keycard_rev2/warehouse_keycard_rev2/warehouse_keycard_rev2.kicad_sym"

content = (
    "(kicad_symbol_lib\n"
    "  (version 20250101)\n"
    '  (generator "warehouse_keycard_rev2_build_lib.py v1.0")\n'
    + SSD1306 + MX25R3235F + USBLC6_2 + UF_L +
    ")\n"
)

with open(OUT, "w") as f:
    f.write(content)

print(f"Written: {OUT} ({len(content)} bytes)")

opens = content.count('(')
closes = content.count(')')
print(f"Parens: {opens} open, {closes} close -- {'BALANCED' if opens == closes else 'UNBALANCED!'}")

# Verify
data = sexpdata.loads(content)
syms = [x for x in data if isinstance(x, list) and str(x[0]) == 'symbol']
print(f"sexpdata parse: OK ({len(syms)} symbols)")
for s in syms:
    print(f"  {s[1]}")
