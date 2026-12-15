# Border templates — TEAM title block borders

Two sizes, same title block layout and attribute tags. Both have the border lower-left corner at **0,0** in model space, the whole border + title block as one attribute block inserted at 0,0 (layer 0), inches, AC1032.

---

## 1. Blank_Landscape_v2.2 — 8.5×11 (block `TB-LANDSCAPE`), Josh's current version 12/02/2026

- Border: 0,0 to 9.534 × 7.312. Title block strip: Y 0 to 0.482.
- Drawing area ≈ X 0.05–9.48, Y 0.53–7.26.
- Column lines: col 1 / col 2 at X 0.999; equipment box 2.561–4.937; client box 4.937–6.734; logo 6.734–9.534.

### Attributes (12) — alignment point (group 11), block coords
| Tag | Default | Style / height | Justify | X, Y |
|---|---|---|---|---|
| DRAWN_BY | JB | TITLEBLOCK 0.055 | middle left | 0.597, 0.427 |
| DATE_DRAWN | MM/YYYY | TITLEBLOCK 0.055 | middle left | 0.597, 0.317 |
| SCALE | N.T.S. | TITLEBLOCK 0.055 | middle left | 0.597, 0.207 |
| SHEET | 1 | TITLEBLOCK 0.055 | middle center | 0.647, 0.0925 ("OF" text at 0.757) |
| SHEETS | 1 | TITLEBLOCK 0.055 | middle center | 0.867, 0.0925 |
| DATE_INSPECTED | MM/DD/YYYY | TITLEBLOCK 0.055 | middle left | 1.797, 0.399 |
| TECHNICIAN | FIRST & LAST NAME | TITLEBLOCK 0.055 | middle left | 1.56, 0.207 |
| TECHNICIAN_2 | (blank) | TITLEBLOCK 0.055 | middle left | 1.56, 0.0925 (leave blank if only one technician) |
| EQUIP_NO | EQUIPMENT NUMBER | ROMANT 0.08 | middle center | 3.749, 0.307 |
| EQUIP_NAME | EQUIPMENT NAME | ROMANT 0.08 | middle center | 3.749, 0.174 |
| CLIENT_NAME | CLIENT NAME | ROMANT 0.08 | middle center | 5.836, 0.307 |
| CLIENT_LOC | CLIENT LOCATION | ROMANT 0.08 | middle center | 5.836, 0.174 |

- v2.2 changes from v2 (11/20): EQUIP_NAME2 removed (two equipment lines, centered on the strip middle, pitch 0.1333); TECHNICIAN_2 added; title values 0.055 high.
- If only one equipment line is used, move that ATTRIB to the strip middle (Y 0.241). If a line is too long for its box, reduce that ATTRIB's height rather than crossing the box lines.
- Labels (TEXT, TITLEBLOCK 0.05, layer TITLE-TEXT): DRAWN BY / DATE DRAWN / SCALE / DRAWING at x 0.042; DATE INSPECTED / TECHNICIAN at x 1.037.
- Layers: BORDER (lines), TITLE-TEXT, TITLE-ATT, Logo (TEAM logo + office address).
- Model space holds only the TB-LANDSCAPE insert.

### Vessel templates converted to TB-LANDSCAPE (Claude, 12/02/2026)
Josh's 11 vessel templates use the same 8.5×11 border and title strip. Their hand-drawn title blocks were replaced with the v2.2 `TB-LANDSCAPE` block. The converted files are:

- Horizontal_Vessel - External Heads v1r3
- Horizontal_Vessel - External Shell v1r3
- Horizontal_Vessel - Internal Heads v1r3
- Horizontal_Vessel - Internal Shell v1r3
- Vertical_Vessel - Cone & Head v1r2
- Vertical_Vessel - External Heads v1r0
- Vertical_Vessel - External Shell v1r0
- Vertical_Vessel - External Top Head v1r0
- Vertical_Vessel - Internal Bottom Head v2r0
- Vertical_Vessel - Internal Heads v1r0
- Vertical_Vessel - Internal Top Head v1r1

How the conversion was done:
- **Block insertion point:** at the template's existing border corner. The drawing content was **not moved**, so HEADUT / SHELLUT handles and positions stay valid.
  - Horizontal templates and Vertical External/Internal Heads: 16.7664, 9.9271.
  - The other vertical templates: 30.5028, 15.1286.
- **Removed:**
  - the old BORDER-layer lines and the logo insert;
  - the address MTEXT;
  - the labels and the sample values (INT, 12/2012, N.T.S., 2 OF 2, 12/25/2012);
  - the placeholder MTEXT for equipment, client and FIRST & LAST NAME.
- **Added:** the TITLEBLOCK style and the TITLE-TEXT and TITLE-ATT layers.
- **Kept:** everything else, including the grids, degree labels, legends, notes and anything outside the border.
- **File names:** unchanged from Josh's files. Josh decides any revision bump.

---

## 2. Blank_11x17_Landscape_v2 — 11×17 (block `TB-11X17`), built by Claude 12/02/2026

- Source: Josh's `Blank 11x17 Landscape v1r2.dxf`. Moved so the border corner is at 0,0 (offset −40.7154, −14.8647).
- Border: 0,0 to 13.460 × 8.595. Title block strip: Y 0 to 0.465.
- Drawing area ≈ X 0.05–13.41, Y 0.52–8.54.
- Columns:
  - col 1: X 0–0.999, rows at Y 0.356 / 0.246 / 0.136
  - col 2: X 0.999–2.561, split at Y 0.301
  - equipment box: X 2.561–7.373
  - client box: X 7.373–10.600
  - logo: X 10.600–13.460
- The attribute tags, prompts, defaults, styles and heights are the same as TB-LANDSCAPE v2.2, so the same filling code works on both.

| Tag | X, Y (alignment point) |
|---|---|
| DRAWN_BY | 0.597, 0.411 |
| DATE_DRAWN | 0.597, 0.301 |
| SCALE | 0.597, 0.191 |
| SHEET / SHEETS | 0.647 / 0.867, 0.076 ("OF" at 0.757) |
| DATE_INSPECTED | 1.797, 0.383 |
| TECHNICIAN | 1.56, 0.191 |
| TECHNICIAN_2 | 1.56, 0.076 |
| EQUIP_NO / EQUIP_NAME | 4.967, 0.299 / 0.166 (single line: Y 0.233) |
| CLIENT_NAME / CLIENT_LOC | 8.987, 0.299 / 0.166 |

- Positioning: the col 1 and col 2 values sit 0.0162 lower than on 8.5×11, because this strip is shorter. The equipment and client boxes are about 4.8 and 3.2 wide, so they fit roughly twice the text of the 8.5×11 boxes.
- Removed from Josh's v1r2: the sample title text (INT, 12/2012, N.T.S., 12 OF 20, 12/25/2012) and the placeholder MTEXT for FIRST & LAST NAME, EQUIPMENT and CLIENT. The old labels were replaced with TITLEBLOCK labels.
- Kept in model space, moved with the border:
  - the UT legend just above the title block, bottom right;
  - Josh's reference palette outside the border on the right: notes, nozzle size circles, the PT / MT / VACUUM BOX / MFE / UT legends, and the MT/PT tees.
  - Delete the palette when the drawing is finished, per Josh's note.
- Unused blocks carried over from v1r2: TEAM8-07, TEAM-QUALSPEC 3-2016 and the A$C hatch blocks. PURGE removes them.

## How Claude fills either one
Edit the ATTRIB values that follow the INSERT of TB-LANDSCAPE or TB-11X17 in ENTITIES, matching each by its group 2 tag. Every value must come from Josh or the sketch (rule 1.3). On the vessel templates the INSERT sits at the old border corner, not at 0,0. Place the drawing content inside the drawing area.
