# NODE Mini — Quick Start Guide

*Node Mini, V1b*

Welcome to your NODE Mini! This guide gets you from box to lit-up pixels in about 10 minutes. For full specs, jumper options, and troubleshooting, see the **NODE Mini Full Guide**.

## What you'll need

- NODE Mini board
- Seeed XIAO ESP32-S3 — unless you bought the kit
- TI level shifter, SN74AHCT541N or SN74AHCT245N — unless you bought the kit
- Terminal blocks: 3-pin, 5.08mm, Phoenix-style PCB screw terminal — unless you bought the kit
- Fuses: 30A standard blade (main input), 7.5A standard blade (per-channel output) — unless you bought the kit
- 5–48 VDC power supply sized for your pixel run
- WS281x/SK6812/TM1814-style addressable LED strips or fixtures
- Small Phillips or flathead screwdriver

![Node Mini full board overview](../../images/Node_Mini_Full.png)

## Safety first — read this before wiring anything

- **This board is not automotive-qualified.** It's designed for residential and light-commercial installs — not vehicles, not industrial equipment.
- **Never connect or disconnect wiring with power applied.** Turn off and unplug your power supply first.
- **Watch your polarity on the input terminal.** It's best practice to always double-check Vin and GND before powering up. The board has an ideal-diode circuit to protect against damage from a reversed input, and a Polarity LED that shows green (correct) or red (reversed) so you know at a glance.
- **Match your fuses to your load.** Don't upsize fuses beyond what's printed on the silkscreen — the board's rated limits are there for a reason.
- **Don't confuse the DMX jack with an Ethernet/network jack.** It's RJ45-shaped, but it's DMX/RS-485 only — never plug it into a switch, router, or any network cable. DMX gear only.

## Step 1 — Wire your power input

Find the terminal block marked **"5-48VDC Input."**

- ![Input Terminal Vin/GND labels](../../images/Input_Terminal_Front.png)
- Before inserting any wire, back the terminal screws out enough that the clamp gate fully opens — if you try to force a wire into a closed gate you'll damage the terminal.
- Insert your power supply's positive lead into the left (Vin) opening and the negative lead into the right (GND) opening, then tighten each screw down to clamp the wire firmly.
- Do not power up yet.

![Input Terminal with wires inserted](../../images/Input_Terminal_Front_arrows.png)

## Step 2 — Mount your MCU

The XIAO ESP32-S3 seats into the two 7-pin sockets in the middle top of the board. It's field-replaceable — no soldering required. Line up the USB-C connector with the "USB / Antenna" silkscreen marking and press it firmly into both socket rows.

*Board came complete? The MCU and level shifter are already installed — skip this step.*

![XIAO ESP32-S3 seated in sockets](../../images/node_mini_headers.png)

## Step 3 — Wire your LED outputs

Each of the 8 output channels has its own 3-pole connector (V+ / DATA / GND) near the edge of the board. Connect your pixel strip or fixture's power, data, and ground leads to the channel you want to use. Each channel is individually fused — a fault on one channel won't take down the others.

<!-- rev 2027-01-02 r1: V18 default ports 1-6, ports 5-8 options -->
With the NODE Mini V18 firmware, a fresh board comes up with **ports 1–6** configured. Ports 7 and 8 are left unconfigured on purpose — see **Ports 5–8: pick your use** below before you add them.

![Output connector with wires landed](../../images/ouput_terminals.png)

## Step 4 — Power up and check the indicator LEDs

Apply power. You should see, in order:

| Silkscreen label | What it tells you |
|---|---|
| **Polarity** (green) | Input polarity is correct. If this glows **red** instead, power off immediately and check your input wiring — you have it backwards. |
| **Fuse OK** | The main input fuse is intact and the distribution bus is live. If this is dark, check the main fuse. |
| **5V OK** | The onboard 5V logic regulator is up and running, powering your MCU and buffers. |

If all three are lit correctly (green Polarity, Fuse OK, 5V OK), your board is alive and ready to be configured over USB/WiFi through your MCU firmware of choice (WLED, etc.).

![Polarity Indicator LEds](../../images/Polarity_LEDs.png)

![Fuse OK/5V OK LED cluster](images/led_indicator_image1.png)

## Jumper Reference (J1–J4)

<!-- rev 2027-01-02 r2: jumper table matched to the V1b board -->
| Jumper (silkscreen) | Where | Jumper ON | Jumper OFF |
|---|---|---|---|
| **J1** | Next to **"<-EN HCT245"** | Use with a **245-type** level shifter (sets it to drive the outputs) | Use with a **541-type** level shifter. **A jumper here with a 541 turns all 8 outputs off.** |
| **J3** | **SDA ADS/MCP – I2C/GPIO5** | Monitoring, fit together with J2 (GPIO5 is then no longer LED port 5) | GPIO5 = LED port 5 |
| **J2** | **I2C/GPIO6 – SCL ADS/MCP** | Monitoring, fit together with J3 (GPIO6 is then no longer LED port 6) | GPIO6 = LED port 6 |
| **J4** | **EN / DMX TX** | DMX transmit: all 4 DMX ports always transmit | Leave off for RDM / DMX receive |

- **J2 and J3 always go together.** Vin, 5V and fuse status all come from one I²C bus, so one jumper without the other does nothing. See **Ports 5–8: pick your use** below.
- The **EN / RX** pins next to the DMX jack (marked **"RDM DMX"**) are **not a jumper**. They're for wires to GPIOs (see the DMX section). A jumper cap there ties EN to RX, so don't fit one.

## Optional — DMX/RS-485 output (BETA / IN TESTING)

<!-- rev 2027-01-01 r1: V18 firmware + DMX BETA (by request) -->
> **⚠️ DMX is BETA / IN TESTING, by request only.** The DMX hardware is on the board, but DMX firmware isn't in the public downloads yet. To try it, [open an issue](https://github.com/johnvoipguy/WateefyElectronics/issues) and ask.

Node Mini includes a 4-port DMX output block, labeled near the RJ45-style jacks. If you're not using DMX, you can ignore this section entirely.

- Only **port 1** supports DMX receive (RX) — the other three ports are transmit-only.
- Look for the silkscreen markings **"RDM DMX"**, **"EN / DMX TX"**, and **"RX"** near the DMX jacks to identify the ports.
- **For DMX (TX):** place the jumper on **J4**.
- **For RDM:** leave **J4** unjumpered. Instead, run one wire from the **EN** pin and one from the **RX** pin to **GPIO7** and **GPIO8** on the GPIO7 / GPIO8 / 3.3V header (either way round), then set the same EN and RX pins in WLED. DMX TX is always GPIO9. This uses GPIO7/8, so LED ports 7 and 8 aren't available.

![DMX jack block](../../images/node_mini_dmx.png)

## Optional — Sensor/expansion header (I²C)

Node Mini has an onboard ADS1115 (voltage monitor) and MCP23008 (I/O expander) on their own internal I²C bus, broken out to a small header marked **"SCL ADS/MCP"** / **"SDA ADS/MCP"**. This header does double duty — use it to enable ADS/MCP readings (fuse status, Vin, and 5V readings), or to tap in additional I²C sensors, depending on your project.

![SCL/SDA ADS/MCP header](../../images/node_mini_headers_adc_i2c.png)

## Ports 5–8: pick your use

<!-- rev 2027-01-02 r1: V18 default ports 1-6, ports 5-8 options -->
The XIAO has only so many pins, so ports 5–8 share GPIOs with the board's add-ons. Each pair is one **or** the other:

| GPIO | Use A | Use B |
|---|---|---|
| GPIO5 / GPIO6 | LED ports 5 and 6 (default) | Onboard monitoring: Vin, 5V and fuse status |
| GPIO7 / GPIO8 | LED ports 7 and 8 | An I²C / STEMMA add-on on the **GPIO7 / GPIO8 / 3.3V** header |

**LED ports 7 and 8:** in WLED, go to **Config → LED & Hardware**, add an output on GPIO7 (port 7) and one on GPIO8 (port 8), then Save.

**Monitoring (GPIO5/6):**
1. In WLED **Config → LED & Hardware**, delete the outputs on GPIO5 and GPIO6 and Save.
2. Power off. Fit jumpers **J3** (**SDA ADS/MCP – I2C/GPIO5**) and **J2** (**I2C/GPIO6 – SCL ADS/MCP**).
3. Power up. Vin, 5V and fuse status show on the WLED Info page and under **Config → Board Status**.

While GPIO5/6 are still LED outputs, monitoring stays off. While the jumpers are on, don't connect pixels to ports 5 and 6: the I²C traffic still goes out on those terminals.

**I²C / STEMMA add-on (GPIO7/8):**
- Leave ports 7 and 8 unconfigured and don't connect pixels to them. The add-on's I²C traffic also goes out on those terminals.
- The header has GPIO7, GPIO8 and 3.3V but **no GND**. Take ground from the GND pole of an unused output terminal (port 7 or 8).
- Neither pin is marked SDA or SCL. Wire either way, then set the matching global I²C SDA and SCL pins in WLED **Config → Usermods**.
- There are no pull-up resistors on GPIO7/8. Most STEMMA/Qwiic boards carry their own.

## Something not working?

See the **Troubleshooting** section of the full NODE Mini Guide, or reach out through the support link printed on the board silkscreen. [Click here to report Issues:](https://github.com/johnvoipguy/WateefyElectronics/issues)
