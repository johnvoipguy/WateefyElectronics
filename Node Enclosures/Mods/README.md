# Enclosure Mods (work in progress)

<!-- rev 1, 2026-12-31 -->

Modified shells and lids for the NODE enclosures, from the 2026 show build. STEP + STL for each,
plus the build123d scripts that made them. Status is as of the last recorded test; "unconfirmed"
means no print/fit result was written down.

## Citadel 600 Box Holes (LRS-600 shell, front gland wall re-drilled)

Big hole(s) on the front (8-gland) wall so the box can mount vertically.

| File | Layout | Status |
|---|---|---|
| `..._JW-holes_r3` | 1 x 26 mm @ (31, 59); 8 x PG7 13 mm, cols 59/81.5/104.5/127, rows 59/32; power 17.4 mm @ (147, 45.5) | Final 1-hole layout (approved 2026-12-22). Print unconfirmed. |
| `..._JW-holes_r8-2hole` | 2 x 26 mm @ (31.7, 59) and (31.7, 22); PG7 cols 58.8/82.5/106.2/129.9, rows 71/44; power @ (149.3, 57.5) | Final 2-hole layout (approved 2026-12-22). Print unconfirmed. |

Coordinates: mm, x from the right outside corner, z up. Nut spacing assumes 34 mm (26 mm hole) and
22 mm (PG7 / 17.4 mm) nuts; real gland nut sizes not checked.

Scripts: `src/box600_holes_<rev>.py <shell.step> <out>` (input = the stock LRS-600 shell STEP).

## Lids

| File | What | Status |
|---|---|---|
| `..._LID_Thin_JW-raised-10mm_r4` | One-piece lid raised 10 mm (13 mm tall, 3 mm panel) for Ethernet plug clearance. Groove follows the shell's inner lip all the way around, incl. inside the corner bosses. 4.5 mm corner holes (M4 clearance, screws thread into the box only). Print top-down, no supports. | Fit-checked against the shell model only. Print unconfirmed. |
| `..._LID_Thin_JW-raised-23mm_r1` | r4 with walls stretched to 26 mm tall, for a 50 mm-tall PSU (S-600-12). Bottom 6 mm + panel identical to r4. | Fit-checked against the LRS-600 shell model. Print unconfirmed. |
| `..._Spacer-20mm_JW_r3` | 22 mm ring between stock lid and shell. Bottom 2 mm open inward like the stock lid, 45 deg chamfer up to the thickened wall/ribs. | Untested (r2 failed fit; r3 is the fix). |

Script: `src/lid_grow_r1.py <lid_r4.step> <out> <extra_mm>` (stretches the r4 lid walls).

## Not in this folder

PSU rail mounts and board plates (LRS-350/600 bases, Baldrick8 plate, Node plate) are remixes
of third-party models and are not published here.
