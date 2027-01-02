# NODE Board Revisions

Boards from more than one hardware revision are in the field, and the layouts differ. Before you
follow a guide, wire a header or flash firmware, find your board's revision below and use the
docs and firmware listed for it.

> Components are specified by function and rating. Specific manufacturers and part numbers are
> selected at build time and may change with availability; every substitution is held to the
> ratings stated here.

**Status:** draft, 2026-12-31. Items marked **OPEN** are not confirmed yet.

## Revisions at a glance

| Revision | Boards | Notes |
|---|---|---|
| V1 | Mini only | First Mini order |
| V1a | Mini, Backbone, Flex | First order with all three boards (July 2026) |
| V1b | Mini, Backbone, Flex | Adds DMX, fuse/voltage monitoring; Backbone adds STEMMA QT and moves output 1 off GPIO0 |

## How to tell which revision you have

**The V1 and V1a silkscreens don't say "V1" or "V1a".** Use this table, not the version text on
the board:

| Board | Silkscreen reads | Revision | Other tells |
|---|---|---|---|
| Mini | "Beta-V1.0" | V1 or V1a | No DMX jack. V1a also reads "5-36VDC Input"; V1 has no input voltage on the silkscreen |
| Mini | "Model: Node Mini / Version: V1b" | V1b | RJ45-style DMX jack |
| Backbone | "Prototype-V1" | V1a | No DMX jack. 16-pin side header labeled N/C x5, then GPIO38-48 |
| Backbone | "Model: Backbone / Version: V1b" | V1b | RJ45-style DMX jack, STEMMA QT port |
| Flex | "Prototype-V0.1a" | V1a | No DMX jack |
| Flex | "Model: Node Flex / Version: V1b" | V1b | RJ45-style DMX jack |

---

## Maximum input voltage

**Read from the board files, not bench-tested.** The current datasheets and quick starts say
5-48 VDC. That holds for V1b only. Earlier boards have lower-rated input parts, and a supply above
their limit will make the input clamp conduct and blow the main fuse, or worse.

| Board | V1 | V1a | V1b |
|---|---|---|---|
| Mini | **22 V** (12 V systems only) | **36 V** (silkscreen: "5-36VDC Input") | 48 V |
| Backbone | n/a | **36 V** (silkscreen: "5-36VDC Input"), see note | 48 V |
| Flex | n/a | **36 V** (silkscreen: "5-36VDC Input") | 48 V |

What sets each limit:
- **Mini V1:** input clamp with a 22 V standoff, logic regulator rated 36 V. A 24 V supply is
  already above the clamp's standoff.
- **V1a (all three):** input clamp with a 36 V standoff, bulk capacitors rated 50 V, pass FET
  rated 60 V. Fine at 5, 12 and 24 V; not rated for 48 V.
- **V1b (all three):** input clamp with a 48 V standoff, pass FET rated 80 V, capacitors rated 63 V
  or more. Matches the 5-48 VDC in the current docs.

**OPEN, Backbone V1a:** the board file's input clamp is labeled 36 V, but its stock number points
to a 22 V part. If the 22 V part was fitted, Backbone V1a is a 12 V-only board like Mini V1.
Until that's confirmed, run Backbone V1a at 12 V.

---

## NODE Backbone

| | V1a | V1b |
|---|---|---|
| Output 1 data pin | GPIO0 | GPIO21 |
| Outputs 1-8 (in order) | 17, 16, 18, 15, 3, 2, 1, 0 | 21, 17, 16, 18, 15, 3, 2, 1 |
| GPIO 38 / 39 | Free on the 16-pin header | STEMMA QT (SDA 38 / SCL 39) |
| GPIO 40 / 41 | Free on the 16-pin header | Free, on the 8-pin header J1 (with GPIO 0, 43, 44, 3.3 V, GND) |
| Other free GPIO | 42, 45-48 on the 16-pin header | 0, 43, 44 on J1 (above) |
| Fuse / voltage monitoring | None (no fuse LEDs; per-channel data LEDs only) | Onboard ADC + I/O expander (SDA 48 / SCL 47): input voltage, 5 V rail, 8 fuse inputs |
| DMX / RS-485 | None | One RJ45 jack, 4 RS-485 pairs all carrying the same output; pins 1/2 receive-capable. EN 46 / TX 45 / RX 42 |
| Fuse type | Mini blade | Standard blade |

<!-- rev 2027-01-01 r1: V18 firmware + DMX BETA (by request) -->
**Firmware** (V18, [wled-custom-builds](https://github.com/johnvoipguy/wled-custom-builds), target `waveshare-esp32s3-eth`):

| Revision | Build |
|---|---|
| V1a | Base Waveshare build, `WAVESHARE-ESP32S3-ETH-V5` (output 1 on GPIO0) |
| V1b | `NODE-BACKBONE-V1B` build (output 1 on GPIO21). DMX output: `NODE-BACKBONE-V1B-DMX-STOCK` or `-DMX-BG` (BETA / in testing, by request only) |

The V1a and V1b builds have different release names, so WLED's OTA check refuses to flash one onto
the other. Don't override it unless you're sure of your board revision: the wrong build drives
output 1 on the wrong pin.

A small V1b batch (December 2026) uses bare blade clips in place of molded fuse holders, because
holders were out of stock. It is still V1b, with the same pins. The fuse holder style on later V1b
builds is not settled yet.

## NODE Mini

| | V1 | V1a | V1b |
|---|---|---|---|
| Outputs 1-8 | GPIO 1-8 | GPIO 1-8 | GPIO 1-8 |
| Fuse / voltage monitoring | None | None | Onboard ADC + I/O expander on their own I²C header, enabled by jumpers J2 (fuse status) / J3 (voltage) |
| DMX / RS-485 | None | None | One RJ45 jack, 4 RS-485 pairs all carrying the same output; pins 1/2 receive-capable. The XIAO has no spare GPIO, so DMX shares GPIO 7 / 8 and is enabled by jumper |
| Fuse type | Mini blade | Mini blade | Standard blade |

## NODE Flex

| | V1a | V1b |
|---|---|---|
| Outputs 1-8 | Jumper-mapped from your DevKit | Jumper-mapped from your DevKit |
| Fuse / voltage monitoring | None | Onboard ADC + I/O expander, wired by jumper to your DevKit (needs 3.3 V jumpered) |
| DMX / RS-485 | None | One RJ45 jack, 4 RS-485 pairs all carrying the same output; pins 1/2 receive-capable. EN / TX / RX on a header, jumpered to your DevKit (needs 3.3 V jumpered) |
| Fuse type | Mini blade | Standard blade |

Flex has no dedicated firmware build: the GPIO map depends on the DevKit you fit.

---

## Which docs cover which revision

| Doc | Revision |
|---|---|
| `Datasheets/V1a/` | V1a (frozen snapshot) |
| Backbone / Mini / Flex Quick Start guides | V1b |
| Node Mini Datasheet | V1b |
| Node Common V1b | V1a and V1b |
| Backbone README | V1a and V1b (pins and V18 builds for both); V1 / V1b photos |
| Backbone Datasheet | **Mixed**: says V1a, describes V1b DMX |
| Flex README | **Mixed**: says V1a, describes V1b DMX |

## Open questions

1. Is the July 2026 three-board order definitely V1a, and the earlier Mini-only order V1?
2. Which input clamp is fitted on Backbone V1a: the 36 V part its label says, or the 22 V part its stock number points to?
