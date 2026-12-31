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
| V1 | **OPEN**: silkscreen marking not confirmed |
| V1a | **OPEN**: silkscreen marking not confirmed. No RJ45 DMX jacks on the board |
| V1b | **OPEN**: silkscreen marking not confirmed. RJ45-style DMX jack(s) on the board |

---

## NODE Backbone

| | V1 | V1a | V1b |
|---|---|---|---|
| Output 1 data pin | **OPEN** | GPIO0 | GPIO21 |
| Outputs 1-8 (in order) | **OPEN** | 17, 16, 18, 15, 3, 2, 1, 0 | 21, 17, 16, 18, 15, 3, 2, 1 |
| GPIO 38 / 39 | **OPEN** | Free on headers | STEMMA QT (SCL 38 / SDA 39) |
| GPIO 40 / 41 | **OPEN** | Free on headers | **OPEN** |
| Fuse / voltage monitoring | **OPEN** | None (per-channel LEDs only) | Onboard ADC + I/O expander (SDA 48 / SCL 47): input voltage, 5 V rail, 8 fuse inputs |
| DMX / RS-485 | **OPEN** | None | EN 46 / TX 45 / RX 42 |
| Fuse type | **OPEN** | Mini blade | Standard blade |

**Firmware** ([wled-custom-builds](https://github.com/johnvoipguy/wled-custom-builds), target `waveshare-esp32s3-eth`):

| Revision | Build |
|---|---|
| V1 / V1a | Base build (output 1 on GPIO0) |
| V1b | `NODE-BACKBONE-V1B` build (output 1 on GPIO21). DMX output: `NODE-BACKBONE-V1B-DMX-STOCK` or `-DMX-BG` (in testing) |

The V1a and V1b builds have different release names, so WLED's OTA check refuses to flash one onto
the other. Don't override it unless you're sure of your board revision: the wrong build drives
output 1 on the wrong pin.

**OPEN:** Boards built for the December 2026 show use bare blade clips in place of molded fuse
holders. Not yet confirmed whether these are still V1b or a new revision.

## NODE Mini

| | V1 | V1a | V1b |
|---|---|---|---|
| Outputs 1-8 | **OPEN** | GPIO 1-8 | GPIO 1-8 |
| Fuse / voltage monitoring | **OPEN** | None (per-channel LEDs only) | Onboard ADC + I/O expander on their own I²C header, enabled by jumpers J2 (fuse status) / J3 (voltage) |
| DMX / RS-485 | **OPEN** | None | 4 RJ45 ports, port 1 receive-capable, J4 enables DMX TX |
| Fuse type | **OPEN** | Mini blade | Standard blade |

## NODE Flex

| | V1 | V1a | V1b |
|---|---|---|---|
| Outputs 1-8 | **OPEN** | Jumper-mapped from your DevKit | Jumper-mapped from your DevKit |
| Fuse / voltage monitoring | **OPEN** | None (per-channel LEDs only) | Onboard ADC + I/O expander, wired by jumper to your DevKit (needs 3.3 V jumpered) |
| DMX / RS-485 | **OPEN** | None | RJ45 DMX block, TX-only or RX/TX/EN (RDM), wired by jumper (needs 3.3 V jumpered) |
| Fuse type | **OPEN** | Mini blade | Standard blade |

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

1. What does each revision's silkscreen say, so owners can identify their board?
2. Is V1 the same as V1a pin-wise, or what changed between them?
3. Are the December 2026 show Backbones (bare blade clips) still V1b or a new revision?
4. Are GPIO 40 / 41 still free on Backbone V1b?
