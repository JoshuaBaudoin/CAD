# Digester drawing protocol (from Josh's final 22-0018 set, 11/25/2026; firm rules added 12/01/2026)

Josh revised Claude's 22-0018 Kamyr Digester drawings (Phoenix Paper, Wickliffe KY)
and returned the finals as the standard for future digester jobs. Follow everything
below on every digester job, together with the project rulebook
(`Drawing Instructions.md`). **The "Firm rules" section overrides anything
older in this file.** The 22-0018 set sets the **style** only; every item on a new
job's drawings comes from that job's field drawings (rulebook 0.9).

**Last updated:** 12/03/2026 (Guessed / unreadable values and anything Josh needs to
notice are now **blue** instead of red; red is for issues only — rulebook 2.3, 1.7. Shell
rollouts: course break lines spaced from the written
course heights, equal courses equal height — rulebook 8.20. 12/02/2026: firm rule 4:
overlapping MT / PT band outlines are trimmed into one merged outline at T-junctions,
crossings and full-length seam hatches — Josh's corrected 27-75-001 Shell Dwg12, rulebook
9.8. Firm rule 4 replaced — Josh's choice (a): MT / PT hatches follow the shape the field
drawing shows; a T-junction gets a tee only when the field shows one; offsets unchanged
(rulebook 0.5). Nozzle circle labels — same rule now in rulebook 0.6; UT grid boxes added
(rulebook 8.19). Firm rule 3: vertical weld names sit to the RIGHT of the weld, 0.03 clear
of the line or its MT / PT band, never on it — rulebook 0.4. Overall screen / blank rows
replaced per rulebook 0.9 — no Phoenix grid, numbers or symbols, row labels by section,
OPEN once beside the row; title block equipment lines — the rulebook 1.4 3-line rule now
applies to digesters too; name overflow takes line 3 first, sheet content follows it.)

## Firm rules (Josh, 12/01/2026, set while reviewing the 27-75-001 drawings)
1. **Straight lines only.** Never copy the skew or wobble of a field sketch or scan.
   Seams, course lines, floors and tops are truly horizontal; walls, edges and vertical
   welds are truly vertical; cones are drawn as straight sloped lines between level top
   and bottom edges (symmetric about the centreline). Hand-drawn outlines (patches,
   repairs) are redrawn with straight sides. (Rulebook 0.2.)
2. **Dimension text is horizontal.** Every DIMENSION (course heights, I.D.s, overall
   course dims) has horizontal text (DIMTIH/DIMTOH on), 0.065 high, never rotated with
   the dimension line.
3. **Vertical weld (bar) names are vertical text** (rotated 90°), 0.065, centred on the
   weld's height and placed **to the right of the weld line, never on it** (Josh,
   12/02/2026): the text's near edge is 0.03 clear of the weld line, or 0.03 clear of
   the MT / PT band's right edge when the weld is hatched. Not horizontal text off to
   the side. (Rulebook 0.4.)
4. **MT / PT hatches follow the shape the field drawing shows** (replaced 12/02/2026,
   Josh's choice (a); rulebook 0.5). Field inspections are not always tees:
   - Hatch only what the field drawing highlights, in its shape: a stem along a vertical
     weld only, a patch along a circ seam only, or a tee only where the field highlights
     both the seam and the vertical weld at that joint. **Do not add a tee at a
     T-junction just because the welds meet.**
   - **Offsets stay the same** (Josh's palette tees outside the border on the right of
     the Shell Dwg templates): the band runs **0.05 each side of the weld line** (band
     0.10 wide). When the field does show a tee: bar along the seam ±0.125 from the
     vertical weld (or the length the field shows), ±0.05 off the seam, plus the stem
     along the vertical weld ±0.05.
   - **Lengths come from the field drawing** (full-length when the sketch highlights the
     whole weld). Seam patches are a uniform length and start on 5° marks.
   - **Trim overlapping outlines** (Josh, 12/02/2026 — his corrected 27-75-001 Shell
     Dwg12; rulebook 9.8): where bands meet (T-junctions, crossings, full-length seam
     hatches) the outlines merge into one. At a T-junction the vertical band's edges stop
     at the seam band's near edge, the seam band's near edge is broken across the
     vertical band's width (weld ±0.05), and its far edge runs through. At a crossing
     both seam-band edges are broken. A band reaching the 0° / 360° edge closes on the
     edge. No lines inside the overlap; the hatch fills the merged area. Weld lines on
     layer 0 are not trimmed.
   - ANSI31, scale 0.25; MT angle 90 (270 for a downward tee), PT angle 0; outline on the
     MT/PT layer.
5. **Nozzles are labelled N-#** (N-7, N-8, N-9 …), not "Nozzle 7". Where the field uses
   its own ID (N16-G, K-1000, MW-2, BDN-3) keep that ID.
6. **Nozzles go on layer 0**: nozzle text 0.065 on layer 0, and the nozzle circle black
   on layer 0 (rulebook 0.8, 9.5).
7. **Overall sheet: all text horizontal, 0.065** — course dims, row labels, OPEN notes,
   head labels, I.D. dims. Draw the construction (elevation) drawing from the field set,
   but in Josh's overall style (see "Overall" below).
8. Red only for issues. **Blue** (color 5) for guessed / unreadable values and anything
   Josh needs to notice (digester jobs: guess, don't ask; list the guesses when
   delivering — rulebook 1.7, 2.3; changed from red 12/03/2026). Anything **absent** from
   the field drawings is left off, not guessed (rulebook 0.9).

## Border templates (Josh, 12/01/2026)
- Use Josh's two finished 27-75-001 sheets as the borders for digester jobs (files
  `27-75-001_Kamyr_Digester_Center_Pipe.dxf` and `27-75-001_Shell_Dwg2 (1).dxf`,
  uploaded 12/01/2026; if they are not in the workspace, ask Josh to re-upload them).
  - Their title block values belong to 27-75-001 only (Smurfit Westrock, Cottonton AL);
    replace every field from the new job's PDFs / Josh.
- **Shell sheet border** (landscape): BORDER polyline 30.503,15.129 – 40.037,22.441
  (9.534 x 7.312); title block strip up to y 15.610; title block columns at x 31.501 /
  33.064 / 35.440 / 37.237. TEAM 4-2016 logo block on layer BORDER (scale 1.3416).
  Header "INSIDE ROLLOUT VIEW OF SHELL", 0°–360° angle labels every 45°. Josh's palette
  outside the border on the right: UT / obstructed UT / PT / MT / vacuum box / MFE
  legend samples, MT/PT tees, N-1 nozzle size key.
- **Tall border** (center pipe, overall): BORDER polyline 43.101,12.777 – 52.690,28.546
  (9.589 x 15.769), same title block strip (to y 13.243, columns 44.100 / 45.662 /
  48.038 / 49.836).
- Layers in these sheets: 0, BORDER, Logo, UT & NOZZLES, PT, MT, ISSUES, VACUUM BOX,
  MFE, GRAY.

## Sheet set and title block
- **Sheets, in this order** (count follows the job; 22-0018 had 11, 27-75-001 has 17):
  - 1 Overall
  - Shell rollouts, top down (three courses per sheet as the field sheets give them)
  - Penthouse / penthouse conical, top separator cone (own sheet) when the field set has them
  - Top Head, Bottom Head
  - Center Pipe (last)
- **Sheet numbers** read "N OF <total>" in plain black text (total = sheets actually
  drawn). Blue is not used in the title block except for guessed values.
- **Date drawn** is the inspection month (09/2026). **Date inspected** is the full
  date (09/05/2026).
- **Equipment box lines** (Josh, 12/02/2026 — rulebook 1.4 applies to digesters too):
  - Line 1 = equipment number; line 2 = equipment name (fill line 2 first, measured with
    the real ROMANT letter widths, never break early).
  - If the name does not fit on line 2, only its overflow words go on line 3, and the
    sheet content moves down to line 4. Otherwise the sheet content is on line 3.
  - Keep the lines evenly spaced and centred vertically in the box, inside the box lines.
  - **Sheet content line** names the sheet's content in plain text:
    - courses go in ascending order, e.g. "SHELL COURSES 11 - 14" (never "14 - 11")
    - or a component name: "SHELL COURSE 1", "PENTHOUSE", "BOTTOM HEAD (H1)"
- **Client block:** client\Plocation, e.g. "PHOENIX PAPER\PWICKLIFFE, KY".

## Shell rollouts
- **Rollout box:** x 31.762-38.962 and y 16.060-21.666 (v2r1 template, shifted).
  Course break lines run across the full width on layer 0, truly horizontal.
- **Course spacing** (Josh, 12/03/2026 — rulebook 8.20): divide the rollout height by the
  course heights written on the field sheet; never trace the sketch's hand-drawn course
  lines. Equal courses get exactly equal height (e.g. courses 4, 5, 6 at 8'-4.5" each =
  three equal spaces); different heights in proportion, with a minimum for short
  transition courses so their labels fit. Everything inside a course is placed by its
  position within that course.
- **Course dimensions** are DIMENSION entities on the LEFT (dim line x ≈ 31.347), one per
  course, **horizontal text 0.065** (firm rule 2), e.g. "COURSE 9\P9'-10"" or
  "COURSE 4\P9'-7 {\H0.7x;\S5#8;}"\P(PARTIAL)".
  - Partial courses get "(PARTIAL)".
  - No separate "COURSE x" MTEXT labels.
- **Seam labels** (circumferential welds) go just outside the RIGHT edge (x ~39.05),
  left-justified at the seam height:
  - The seam is named after the course above it: C-9 is the seam at the bottom of
    course 9.
  - A conical course adds "CONICAL" stacked next to its seam (C-6 / CONICAL / C-7).
  - Zone notes **as written on the field sheet** (e.g. COOKING ZONE, EXTRACTION ZONE,
    TRANSITION BLANKS, WASH ZONE BLANKS / SCREENS) go on the right at 0.065, mid-course.
  - Text height 0.065.
- **Attachment bar / vertical weld names** are the name only ("S16A", "V10A", "V30-A",
  "S15A-T"), **vertical text to the right of the weld, 0.03 clear of the line or its
  MT / PT band** (firm rule 3). Weld positions snap to whole degrees.
  - Drop the "MT OK" suffix. The MT hatch shows that it was inspected and OK.
  - Field notes on an MT length (e.g. "76"-100"") go beside the MT stem at 0.065.
- **Bar numbers and "OPEN":** both the bar number and the word "OPEN" go on the
  ISSUES layer (0.07, centered), with the number directly above "OPEN".
- **Issues:**
  - Format: red, centered (\pxqc;), stacked, with the depth first and RW last on its
    own line:
    - ".160" PIT\P1.107" RW"
    - ".187" CR/PIT\P1.060" RW"
    - "DEEP .250"\PGOUGE\P1.040" RW"
    - "HEAVY\PBLISTER"
  - Text height 0.06-0.0625, on layer ISSUES or 0 with {\C1;...}.
  - Fractions are stacked: {\H0.7x;\S1#8;}".
  - General notes are not red but stay on ISSUES, e.g. "GENERAL CR/PITS .07" WITH
    SCATTERED HIGHER PITS".
  - Write "<" in plain text instead of %%P where the sketch means "less than".
- **Repair numbers:**
  - "{\LR-1} \P11" LIN. IND." puts the R-# underlined on line 1 and the description on
    line 2 (e.g. 14" LIN. IND., TWO ATTACHMENT WELDS DETACHED FROM CATHODE).
  - LIN. IND. is the abbreviation for linear indication.
  - Repair outlines are dashed: HIDDEN2 linetype, layer 0.
- **Pits** get red revision clouds (ISSUES layer LWPOLYLINEs). Short straight leaders
  get a SOLID arrowhead on ISSUES.
- **MT / PT inspection:** bands in the shape the field drawing shows, tees only where
  the field shows one, overlapping outlines trimmed into one merged outline (firm rule 4;
  ANSI31 scale 0.25, MT 90/270, PT 0). Rings around nozzles are drawn as MT/PT hatched
  rings. Example: Josh's corrected 27-75-001 Shell Dwg12 (full-length MT on every seam
  and vertical weld, all junctions trimmed).
- **Nozzles:** N-# names (firm rule 5), text 0.065 on layer 0, circle on layer 0
  (firm rule 6).
  - Size inside the circle for 10" and larger, name beside it; smaller nozzles get
    name and size stacked (name over size) just above or below. Same rule in the
    rulebook 0.6 (Josh, 12/02/2026).
  - Location words stack under the name, e.g. "K1000A\PTOP".
  - Drop "N-?" when there is no number.
- **UT reading bands** (elevations written on the right of the field sheet): dots on
  UT & NOZZLES at those heights, kept at least 0.06 off a seam, labels at the right edge;
  0° readings are half dots on both edges (SHELLUT style).
- **UT grid boxes** (Josh, 12/02/2026): draw only the box the field sheet marks, on
  UT & NOZZLES with HIDDEN2 lines, labelled with the grid spacing (e.g. 11.25" / GRID)
  beside it. No dots outside the box (rulebook 8.19). 27-75-001 course 4: the field note
  "11.25° Grid" is a field error for an 11.25" grid taken only in the small box.
- **Legend:**
  - Bottom right inside the border, e.g. "= MT INSPECTION" at x 38.97, y 15.80, text 0.065.
  - The UT legend is at the Shell Dwg8 Legend spot (rulebook 8.17); MT/PT move left of it.
- **Zone labels** on the right side (e.g. "WASH ZONE BLANKS") use 0.065 text.

## Penthouse
- UT dots on layer UT & NOZZLES (solid fill) with PT rings around the nozzles.
- Nozzle labels are the size only ("2"", "1"", "12""), with "N-?" removed.
- "M/W\P20"" is stacked, with no "PT OK" (the hatch shows it).
- "INNER\PCONE\PMW" goes centered. "FALSE FLOOR" stays.
- Penthouse conical rollout: level top and floor lines, symmetric straight cone sides,
  straight sloped seams, degrees on the top and floor edges (firm rule 1).

## Heads
- **UT dots** come from HEADUT:
  - Labels such as "- 2"", "- 1'-6"", "- 3'" sit on the 0 deg row.
  - There is no "UT distance" note.
- **Remove all "PT OK" labels.** The PT hatch around the nozzle is enough.
- **Remove "N-?"** where a nozzle has no number. Keep the nozzle size label, e.g.
  "4"" or "3"" at 0.065.
- **Center nozzle:** "INLET NOZZLE" (top) and "OUTLET\PNOZZLE" (bottom) go centered
  in the nozzle.
- **Diameter text** ("10'\PINSIDE DIAMETER", "17'-1"\PINSIDE DIAMETER") is black, not
  red.
- **Weld / attachment names** only where the field sheet names them (e.g. 27-75-001 bottom
  head shows only BDV-1 and BDV-12, so only those two are labelled).
- **Bottom head (22-0018 example):**
  - Attachment / clock numbers 1-12 go around the perimeter (0.065, centered) when the
    field sheet shows them.
  - Note "3 REPAIRS" near the center.
  - "PREVIOUS\PREPAIR 28"x5"" is stacked.
  - Repair outlines are HIDDEN2 on layer 0.
  - Pits get rev clouds on ISSUES.
- **UT legend** is TEXT "= UT INSPECTION LOCATION" (ROMANS 0.065) bottom right, with
  the dot from HEADUT.

## Center pipe
- **Diameter changes:**
  - Keep only the ones on the field sketch ("DIAMETER CHANGE" labels on the right).
  - Do not add an inferred diameter change, and do not label a width step the sketch
    doesn't name.
- **Seam locations** ("@ S/C 18") only where the sketch gives the number; a blank on the
  sketch stays blank.
- **Pipe break symbols** are S-curves made of SPLINE pairs, not arcs. The mouth
  opening is also drawn with splines.
- **Labels:**
  - Drop the "VENTS (TYP.)" label. The vent circles stay as a general pattern.
  - CML labels and their +/- marks stay on UT & NOZZLES at 0.0625.
  - "= PT INSPECTION" legend text is 0.065.

## Overall (sheet 1)
- Josh's own final is described in `digester-overall-reference.md` (style only — rulebook
  0.9); firm rule 7 applies.
- Draw the vessel from the field construction / elevation drawing, in this style:
  - TEAM tall border; vessel centreline x 47.896; widest courses 4.50 wide, others scaled
    by diameter, with steps where the diameter changes; cones as straight sloped lines.
  - Not to scale vertically: every course tall enough for its label (≈0.36 min for
    normal courses, ≈0.16 for 2'-2" transition courses).
  - Heads are 2:1 ELLIPSE entities with nozzle neck + flange rectangles.
  - **Course dims:** DIMENSION per course on the right, horizontal text 0.065:
    "SHELL COURSE n - height\PNOM. t"" (heights from the field rollouts); short
    courses get one line moved beside the dimension.
  - **I.D. dims:** horizontal DIMENSIONs across the shell ("17'-6" I.D."), one per
    diameter zone, in a course with no screen rows.
  - **Screen / blank rows** (replaced 12/02/2026, Josh's choice (a)): only the rows the
    field elevation shows. Horizontal GRAY HIDDEN2 row lines across the shell at each row
    boundary; row label to the LEFT of the vessel between short lines, named by section
    and type: "ROW 2 COOK SCREENS", "ROW 1 COOK BLANKS", "ROW 10 EXTRACTION BLANKS",
    "ROW 19 WASH BLANKS" (no material such as S/S unless the field drawing says so).
    "OPEN" (red, ISSUES, 0.065) **once beside the row label** for each row the field
    drawing marks open. **No** 12-position columns, column numbers or screen symbols
    unless the field drawing shows them. Field notes such as "rows 7, 8, 9 … have been
    removed" are left off unless Josh asks for them.
  - Head labels "TOP HEAD" / "BOTTOM HEAD" (with NOM. when known) centred on the right.
  - MW half-circle arcs on both walls at the manway elevation with "MW".
  - No hatch legends on this sheet.

## General
- **No color overrides** on title block or sheet-number text (except blue guesses).
- **Red only marks issues** (pits, corrosion, gouges, indications). **Blue marks
  uncertain values and anything Josh needs to notice** (rulebook 2.3).
- **Text heights:** 0.065 for labels, legends, seam names, nozzles, weld names, dims and
  all overall text; 0.0625 for issues/notes and center-pipe CML marks; 0.07 for bar
  numbers and "OPEN" on rollouts; 0.08 for title block fields (ROMANT).
