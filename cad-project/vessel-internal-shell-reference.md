# Typical vessel internal shell (rollout) drawing — reference (Josh, 11/23/2026)

Source: Josh's blank template `Vertical_Vessel_-_Internal_Shell_v1r2.dxf` (example filled for
22-0018 Kamyr Digester, Phoenix Paper / Wickliffe KY, drawing 1 OF 2, drawn J.B. 09/2026,
inspected 09/05/2026, techs E. Benoit / S. Walthour). The DXF itself is not stored in the project;
this describes how it is built.

## What these drawings are for (Josh)
- They zoom in on **several courses per drawing** from the overall view (see
  digester-overall-reference.md). Usually ~2 courses per page, but **more or fewer depending on the
  field drawing**.
- This is where **issues** are identified and **MT, UT and PT locations** are shown.
- **Nozzles** are shown at their placements with **nozzle number and size**, named like
  `N-1 2"`, `N-3 4"`. Sizes come from the field drawing.

## Sheet
- **Landscape** TEAM border: x 30.503–40.037, y 15.129–22.441 (≈ 9.53 × 7.31);
  title block top line y 15.610. TEAM 4-2016 logo block. Title block filled as usual
  (equipment "22-0018 / KAMYR DIGESTER", client "PHOENIX PAPER / WICKLIFFE, KY", ROMANT 0.08).
- Title: MTEXT "INSIDE ROLLOUT VIEW OF SHELL", 0.10 high, top-centre (x ≈ 35.40, y ≈ 22.32).

## Rollout grid
- Rectangle x 31.762–38.962 (7.20 wide = 360°), y 16.060–21.666 (5.606 tall), LINEs on layer 0.
- Circumferential scale across the top: tick LINEs every 0.90 (45°) above the top edge
  (21.689–21.768) with TEXT `0%%D 45%%D 90%%D … 315%%D 0%%D` (ROMANS 0.058) — i.e. 0.2 units = 10°.
- Layer **GRID LINES**: 0.2 × 0.2 grid inside the rollout (35 vertical, 29 horizontal lines),
  plus short tick marks on the right edge as a vertical scale with a "1"" reference tick.
  Template note: delete the grid lines (or turn the layer off) once the drawing is recreated from
  the field drawing, and delete everything outside the blue border when finished.
- Course break: a LINE across the full rollout at the seam (y 18.863 for 2 courses).

## Course dimensions (left side)
- Real AutoCAD vertical DIMENSIONs on the LEFT of the rollout, one per course, chained:
  dim line x ≈ 31.347. Text override, 2 lines: `COURSE 1` / `9'-7 1/4"` (fractions stacked with
  \S, e.g. `9'-7 \S1#4;"`). DSTYLE overrides: DIMEXO 0.08, DIMASZ 0.065, DIMTXT 0.065,
  text scaled \H0.8963x (≈0.058).
- Overall height dimension further left (x ≈ 30.885), e.g. `30'`.
- Outside the border, GRAY guide lines with ready-made course splits of the same 5.606 rollout
  height: 2 × 15', 3 × 10', 4 × 7'6", 5 × 6', 6 × 5', 7 courses, 8 × 3'9".
  Template note: "IF TANK HAS COURSES COPY ONE OF THE EXAMPLES BELOW."

## Legend / symbols (copy from the template)
- UT inspection location: CIRCLE r 0.0258 with SOLID hatch, layer **UT & NOZZLES** (blue 182)
  → "= UT INSPECTION LOCATION".
- Obstructed UT location: same circle/solid hatch on layer **GRAY**
  → "= OBSTRUCTED UT INSPECTION LOCATION".
- Inspection area boxes (closed LWPOLYLINE 0.258 × 0.173 + hatch, scale 0.25), each on its own layer:
  - PT: layer **PT** (40), ANSI31 at 0° → "= PT INSPECTION"
  - MT: layer **MT** (200), ANSI31 at 90° → "= MT INSPECTION"
  - Vacuum box: layer **VACUUM BOX** (4), ANSI37 → "= VACUUM BOX INSPECTION"
  - MFE: layer **MFE** (50), ANSI32 → "= MFE INSPECTION"
- Issues: layer **ISSUES** (red).
- The legend on the sheet shows only the items used (the example sheet shows MT bottom-left and the
  UT / obstructed UT legend bottom-right above the title block); legend text ROMANS 0.065.

## Nozzles
- Nozzle = CIRCLE sized by nominal size, label `N-x` above and size inside.
  Template circle radii (units): 1" 0.0592, 2" 0.0650, 3" 0.0707, 4" 0.0764, 5" 0.0821, 6" 0.0878,
  7" 0.0936, 8" 0.0993, 9" 0.1050, 10" 0.1107, 11" 0.1164 (≈ +0.00572 per inch);
  12" 0.1222, 13" 0.1250, 14" 0.1279, 15" 0.1307, 16" 0.1336, 17" 0.1365, 18" 0.1393, 19" 0.1422,
  20" 0.1450, 21" 0.1479, 22" 0.1508, 23" 0.1536, 24" 0.1565 (≈ +0.00286 per inch).
- Up to 11": TEXT `N-1` (0.06) just above the circle, size TEXT (0.06) centred in it.
  12" and up: MTEXT `N-1\P12"` (0.06, middle-centre) inside the circle.
- Nozzles go on layer **UT & NOZZLES** (blue) when readings were taken on them; **black** (layer 0)
  if no readings were taken (template note).

## Other template notes
- File no. = equipment number + component letter (e.g. 323-058S shell, 323-058B bottom,
  323-058R roof).
- "Date drawn" is the previous date when a re-inspection has no drawing changes, not the current
  inspection date.
