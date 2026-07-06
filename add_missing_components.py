#!/usr/bin/env python3
"""
Add SSD1306, MX25R3235F, USBLC6-2, U.FL to the existing schematic.
Run with: python add_missing_components.py
"""
import os
custom_dir = r"C:\Users\user\Desktop\warehouse_keycard_rev2\warehouse_keycard_rev2"
kicad_sym_dir = r"C:\Program Files\KiCad\10.0\share\kicad\symbols"
os.environ['KICAD_SYMBOL_DIR'] = custom_dir + ";" + kicad_sym_dir
os.environ['KIPRJMOD'] = custom_dir

import kicad_sch_api as ksa

SCH = custom_dir + "/warehouse_keycard_rev2.kicad_sch"
sch = ksa.Schematic.load(SCH)
print(f"Loaded: {len(sch.components)} comps, {len(sch.wires)} wires")

# ─── Add 4 missing components ────────────────────────────────────────────────
# U3 = SSD1306 OLED — top center
# U4 = MX25R3235F Flash — top right, near ESP32
# U7 = USBLC6-2 USB ESD — near USB-C connector
# J3 = U.FL antenna connector — top right

placements = [
    ("warehouse_keycard_rev2:SSD1306",  "U3", "SSD1306",  78.0, 60.0),
    ("warehouse_keycard_rev2:MX25R3235F", "U4", "MX25R3235F", 140.0, 65.0),
    ("warehouse_keycard_rev2:USBLC6-2",   "U7", "USBLC6-2SC6", 25.0, 195.0),
    ("warehouse_keycard_rev2:UFL-R-SMT",  "J3", "U.FL-R-SMT",  178.0, 85.0),
]

for lib_id, ref, val, x, y in placements:
    try:
        c = sch.components.add(lib_id, ref, val, position=(float(x), float(y)))
        print(f"  Added {ref}: {lib_id} at ({x}, {y})")
    except Exception as e:
        print(f"  ERROR {ref}: {e}")

# ─── Wire helper ───────────────────────────────────────────────────────────
def wire(ref1, pin1, ref2, pin2):
    try:
        sch.add_wire_between_pins(ref1, str(pin1), ref2, str(pin2))
        return True
    except Exception as e:
        print(f"  Wire fail: {ref1}:{pin1} -> {ref2}:{pin2}: {e}")
        return False

print("\nWiring...")

# ── SSD1306 OLED (U3) wiring ─────────────────────────────────────────────
# U3: 1=GND, 2=VCC, 3=NC, 4=SCL, 5=SDA, 6=RES, 7=DC, 8=CS
# Connected to: ESP32 IO21 (SDA), IO22 (SCL), 3V3, GND
# Hardware map: I2C_SDA=U1:33, I2C_SCL=U1:36, GND=GND, 3V3=#PWR1
wire("U3", "1", "GND",   "1")   # GND
wire("U3", "2", "#PWR1", "1")   # VCC
wire("U3", "4", "U1", "33")     # SCL → ESP32 IO21
wire("U3", "5", "U1", "36")     # SDA → ESP32 IO22
# CS pin 8 → tie to GND (I2C mode)
wire("U3", "8", "GND",  "1")
# RES pin 6 → ESP32 IO4 (can be driven)
wire("U3", "6", "U1",  "26")
# DC pin 7 → NC (not used in I2C mode)

# ── MX25R3235F Flash (U4) wiring ─────────────────────────────────────────
# U4: 1=CS, 2=SO(output), 3=WP, 4=GND, 5=SI, 6=SCK, 7=HOLD, 8=VCC
# Connected to: ESP32 SPI bus (shared with LoRa)
# Hardware map: FLASH_NSS=U1:24(IO2), FLASH_MOSI=U1:37(IO23),
#   FLASH_MISO=U1:31(IO19), FLASH_SCK=U1:30(IO18), 3V3, GND
wire("U4", "1", "U1", "24")    # CS → ESP32 IO2 (pin 24)
wire("U4", "2", "U1", "31")    # SO → ESP32 IO19 (pin 31) MISO
wire("U4", "3", "#PWR1", "1")  # WP → 3V3 (write protect disabled)
wire("U4", "4", "GND",  "1")    # GND
wire("U4", "5", "U1", "37")    # SI → ESP32 IO23 (pin 37) MOSI
wire("U4", "6", "U1", "30")    # SCK → ESP32 IO18 (pin 30)
wire("U4", "7", "#PWR1", "1")  # HOLD → 3V3 (disabled)
wire("U4", "8", "#PWR1", "1")  # VCC → 3V3

# ── USBLC6-2 (U7) wiring ─────────────────────────────────────────────────
# U7: 1=DP_CONN (to USB connector), 2=GND, 3=DN_CONN (to USB connector)
#      4=DN_MCU (to ESP32), 5=VCC, 6=DP_MCU (to ESP32)
# Connected to: USB-C connector (J1 A6=D+, A7=D-), ESP32 USB D+/D-
# Hardware map: USB_DP=U1:20(IO20), USB_DN=U1:19(IO19)
wire("U7", "2", "GND",  "1")   # GND
wire("U7", "5", "VBUS", "1")   # VCC → VBUS
wire("J1", "A6", "U7",  "1")   # USB D+ connector → USBLC6 DP_CONN
wire("J1", "A7", "U7",  "3")   # USB D- connector → USBLC6 DN_CONN
wire("U7",  "6", "U1", "20")   # USBLC6 DP_MCU → ESP32 IO20 (USB D+)
wire("U7",  "4", "U1", "19")   # USBLC6 DN_MCU → ESP32 IO19 (USB D-)

# ── U.FL antenna connector (J3) wiring ──────────────────────────────────
# J3: 1=GND, 2=RF
# Connected to: end of RF matching chain (after L4)
wire("J3", "1", "GND",  "1")   # GND
wire("J3", "2", "L4",   "2")   # RF → after L4 matching network

# ─── Save ────────────────────────────────────────────────────────────────
print(f"\nSaving to {SCH}...")
sch.save(SCH)

# Verify
sch2 = ksa.Schematic.load(SCH)
print(f"Verify: {len(sch2.components)} comps, {len(sch2.wires)} wires")

# Check new components
for ref in ["U3", "U4", "U7", "J3"]:
    found = [c for c in sch2.components if c.reference == ref]
    if found:
        print(f"  {ref}: {found[0].lib_id}")
    else:
        print(f"  {ref}: MISSING!")
