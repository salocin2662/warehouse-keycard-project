#!/usr/bin/env python3
import kicad_sch_api as ksa

PROJ = "C:/Users/user/Desktop/warehouse_keycard_rev2/warehouse_keycard_rev2"
SCH = PROJ + "/warehouse_keycard_rev2.kicad_sch"

COMPS = [
    ("power:VBUS",  "VBUS",  "VBUS",   15,  50),
    ("power:GND",   "GND",   "GND",    15,  15),
    ("power:+3V3",  "#PWR1", "+3V3",  35, 145),
    ("Device:Battery","BT1",   "Battery", 25,  80),
    ("Regulator_Linear:AP2112K-3.3","UREG","AP2112K-3.3",55, 95),
    ("Power_Supervisor:TPS3831","USUP","TPS3831",  65, 125),
    ("Device:D",     "D1",   "BAT46W",  25, 115),
    ("Device:C",     "C1",   "10uF",   10,  55),
    ("Device:C",     "C2",   "0.1uF",  45,  80),
    ("Device:C",     "C3",   "2.2uF",  45, 108),
    ("Device:C",     "C4",   "0.1uF",  72, 135),
    ("Device:C",     "C5",   "0.1uF",  77, 135),
    ("Device:C",     "C6",   "0.1uF",  82, 135),
    ("Device:R",     "R1",   "2.2k",   55, 132),
    ("RF_Module:ESP32-WROOM-32","U1","ESP32-WROOM-32",100, 100),
    ("Device:Crystal","Y1",  "26MHz",  58, 125),
    ("Device:LED",   "D2",   "Amber", 120,  72),
    ("Device:R",     "R2",   "330R",  120,  88),
    ("RF_Module:RFM95W-868S2","U2","RFM95W-868S2",165, 100),
    ("Device:L",      "L1",   "2.2nH",152, 114),
    ("Device:L",      "L2",   "2.2nH",152, 118),
    ("Device:L",      "L3",   "2.2nH",152, 122),
    ("Device:L",      "L4",   "Ferrite",152,126),
    ("Device:C",      "C7",   "0.1uF",157, 135),
    ("Device:C",      "C8",   "4.7uF",162, 135),
    ("Device:C",      "C9",   "10uF", 167, 135),
    ("Device:R",      "R3",   "4.7k",  78, 145),
    ("Device:R",      "R4",   "4.7k",  78, 150),
    ("Device:C",      "C10",  "0.1uF", 78, 162),
    ("Device:C",      "C11",  "0.1uF",152, 172),
    ("Switch:SW_Push","K1",   "SW_PUSH",40, 200),
    ("Switch:SW_Push","K2",   "SW_PUSH",60, 200),
    ("Switch:SW_Push","K3",   "SW_PUSH",80, 200),
    ("Switch:SW_Push","K4",   "SW_PUSH",100,200),
    ("Connector:USB_C_Receptacle","J1","USB-C",  10, 220),
    ("Connector:Conn_01x06_Pin","J2","Conn_01x06",40, 225),
]

print("Creating schematic...")
sch = ksa.create_schematic("Warehouse Keycard Rev 2")

print("Placing components...")
placed = {}
for lib_id, ref, val, x, y in COMPS:
    try:
        c = sch.components.add(lib_id, ref, val, position=(float(x), float(y)))
        placed[ref] = c
    except Exception as e:
        print(f"  ERROR {ref} ({lib_id}): {e}")
print(f"  -> {len(placed)} placed")

def wire(r1, p1, r2, p2):
    try:
        sch.add_wire_between_pins(r1, str(p1), r2, str(p2))
        return True
    except Exception as e:
        return False

print("\nWiring...")

# Battery -> BAT46W -> LDO VIN
wire("BT1","1","D1","1")
wire("D1", "2","UREG","1")

# LDO
wire("UREG","2","C2","2")
wire("C2",  "1","UREG","1")
wire("UREG","5","C3","1")
wire("C3",  "2","GND","1")
wire("#PWR1","1","UREG","5")
wire("UREG","3","R1","2")

# TPS3831
wire("#PWR1","1","USUP","4")
wire("USUP","3","GND","1")
wire("USUP","1","R1","1")
wire("USUP","1","U1","3")

# USB-C
wire("J1","A4","VBUS","1")
wire("J1","A12","GND","1")
wire("J1","B12","GND","1")
wire("BT1","2","GND","1")

# VBUS cap
wire("C1","1","VBUS","1")
wire("C1","2","GND","1")

# ESP32 decoupling
for c in ["C4","C5","C6"]:
    wire("#PWR1","1",c,"1")
    wire(c,    "2","GND","1")

# LED
wire("U1","26","R2","1")
wire("R2", "2","D2","2")
wire("D2", "1","GND","1")

# Crystal
wire("Y1","1","U1","25")
wire("Y1","2","GND","1")

# SPI: ESP32 -> LoRa
wire("U1","37","U2","3")   # IO23 -> MOSI
wire("U1","31","U2","2")   # IO19 <- MISO
wire("U1","30","U2","4")   # IO18 -> SCK
wire("U1","29","U2","5")   # IO5  -> NSS

# LoRa control
wire("U1","10","U2","6")   # IO25 -> RESET
wire("U1","11","U2","14")  # IO26 -> DIO0
wire("U1","9","U2","15")   # IO33 -> DIO1

# LoRa power
wire("#PWR1","1","U2","13") # VCC
wire("U2","1","GND","1")
wire("U2","8","GND","1")
wire("U2","10","GND","1")

# RF chain
wire("U2","9","L1","1")
wire("L1","2","L2","1")
wire("L2","2","L3","1")
wire("L3","2","L4","1")

# LoRa decoupling
for c in ["C7","C8","C9"]:
    wire("#PWR1","1",c,"1")
    wire(c,    "2","GND","1")

# I2C pull-ups
wire("U1","33","R3","1")
wire("R3","2","#PWR1","1")
wire("U1","36","R4","1")
wire("R4","2","#PWR1","1")
wire("C10","1","#PWR1","1")
wire("C10","2","GND","1")

# Flash cap
wire("C11","1","#PWR1","1")
wire("C11","2","GND","1")

# Buttons
wire("K1","2","GND","1")
wire("K1","1","U1","6")   # K1 -> IO34
wire("K2","2","GND","1")
wire("K2","1","U1","7")   # K2 -> IO35
wire("K3","2","GND","1")
wire("K3","1","U1","36")  # K3 -> IO39
wire("K4","2","GND","1")
wire("K4","1","U1","34")  # K4 -> IO36

# Prog header
wire("J2","1","U1","35")
wire("J2","2","U1","34")
wire("J2","3","GND","1")
wire("J2","4","#PWR1","1")

print(f"\nSaving to {SCH}...")
sch.save(SCH)

sch2 = ksa.Schematic.load(SCH)
print(f"Verify: {len(sch2.components)} comps, {len(sch2.wires)} wires")
