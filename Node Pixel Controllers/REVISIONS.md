# NODE Board Revisions

Boards from more than one hardware revision are in the field, and the layouts differ. Before you
follow a guide, wire a header or flash firmware, find your board's revision below and use the
docs and firmware listed for it.

> Components are specified by function and rating. Specific manufacturers and part numbers are
> selected at build time and may change with availability; every substitution is held to the
> ratings stated here.

**Status:** draft, 2026-12-30. Items marked **OPEN** are not confirmed yet.

## How to tell which revision you have

| Revision | How to tell |
|---|---|
| V1 | **OPEN** (unconfirmed): Backbone boards seen with "Prototype-V1", Mini with "Beta-V1.0", Flex with "Node Flex V1" or "Prototype-V0.1a". Which builds count as V1 vs V1a isn't settled |
| V1a | Backbone: "Model: Node Backbone / Version: V1a". Flex / Mini: **OPEN**. No DMX jack |
| V1b | Front silkscreen reads "Model: Backbone", "Model: Node Mini" or "Model: Node Flex", then "Version: V1b". All V1b boards have an RJ45-style DMX jack |

---

## NODE Backbone

| | V1 | V1a | V1b |
|---|---|---|---|
| Output 1 data pin | GPIO0 | GPIO0 | GPIO21 |
| Outputs 1-8 (in order) | 17, 16, 18, 15, 3, 2, 1, 0 | 17, 16, 18, 15, 3, 2, 1, 0 | 21, 17, 16, 18, 15, 3, 2, 1 |
| GPIO 38 / 39 | Free on the 16-pin header | Free on the 16-pin header | STEMMA QT (SDA 38 / SCL 39) |
| GPIO 40 / 41 | Free on the 16-pin header | Free on the 16-pin header | Free, on the 8-pin header J1 (with GPIO 0, 43, 44, 3.3 V, GND) |
| Other free GPIO | 33-37, 42, 45-48 on the 16-pin header | 42, 45-48 on the 16-pin header (33-37 not connected) | 0, 43, 44 on J1 (above) |
| Fuse / voltage monitoring | None | None (per-channel fuse LEDs only) | Onboard ADC + I/O expander (SDA 48 / SCL 47): input voltage, 5 V rail, 8 fuse inputs |
| DMX / RS-485 | None | None | One RJ45 jack, 4 RS-485 pairs all carrying the same output; pins 1/2 receive-capable. EN 46 / TX 45 / RX 42 |
| Fuse type | Mini blade | Mini blade | Standard blade |

**Firmware** ([wled-custom-builds](https://github.com/johnvoipguy/wled-custom-builds), target `waveshare-esp32s3-eth`):

| Revision | Build |
|---|---|
| V1 / V1a | Base build (output 1 on GPIO0). V1 and V1a use the same output pins |
| V1b | `NODE-BACKBONE-V1B` build (output 1 on GPIO21). DMX output: `NODE-BACKBONE-V1B-DMX-STOCK` or `-DMX-BG` (in testing) |

The V1a and V1b builds have different release names, so WLED's OTA check refuses to flash one onto
the other. Don't override it unless you're sure of your board revision: the wrong build drives
output 1 on the wrong pin.

A small V1b batch (December 2026) uses bare blade clips in place of molded fuse holders, because
holders were out of stock. It is still V1b, with the same pins. The fuse holder style on later V1b
builds is not settled yet.

## NODE Mini

| | V1 | V1a | V1b |
|---|---|---|---|
| Outputs 1-8 | **OPEN** | GPIO 1-8 | GPIO 1-8 |
| Fuse / voltage monitoring | **OPEN** | None (per-channel LEDs only) | Onboard ADC + I/O expander on their own I²C header, enabled by jumpers J2 (fuse status) / J3 (voltage) |
| DMX / RS-485 | **OPEN** | None | One RJ45 jack, 4 RS-485 pairs all carrying the same output; pins 1/2 receive-capable. The XIAO has no spare GPIO, so DMX shares GPIO 7 / 8 and is enabled by jumper |
| Fuse type | **OPEN** | Mini blade | Standard blade |

## NODE Flex

| | V1 | V1a | V1b |
|---|---|---|---|
| Outputs 1-8 | Jumper-mapped from your DevKit | Jumper-mapped from your DevKit | Jumper-mapped from your DevKit |
| Fuse / voltage monitoring | None | None (per-channel LEDs only) | Onboard ADC + I/O expander, wired by jumper to your DevKit (needs 3.3 V jumpered) |
| DMX / RS-485 | None | None | One RJ45 jack, 4 RS-485 pairs all carrying the same output; pins 1/2 receive-capable. EN / TX / RX on a header, jumpered to your DevKit (needs 3.3 V jumpered) |
| Fuse type | Mini blade | Mini blade | Standard blade |

Flex has no dedicated firmware build: the GPIO map depends on the DevKit you fit.

---

## Which docs cover which revision

| Doc | Revision |
|---|---|
| `Datasheets/V1a/` | V1a (frozen snapshot) |
| Backbone / Mini / Flex Quick Start guides | V1b |
| Node Mini Datasheet | V1b |
| Node Common V1b | V1a and V1b |
| Backbone README | **Mixed**: V1a pin list, V1 / V1b photos |
| Backbone Datasheet | **Mixed**: says V1a, describes V1b DMX |
| Flex README | **Mixed**: says V1a, describes V1b DMX |

## Open questions

1. Which builds count as V1 and which as V1a (all three boards), and was there a Mini V1a?
2. What does the Flex V1a silkscreen say? (The stored V1a files mix a V1a schematic with V1b silkscreen.)
