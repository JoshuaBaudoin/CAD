# Typical Digester Overall drawing — reference (Josh, 11/23/2026)

Source: Josh's finished `22-0018_Kamyr_DIgester_Overall.dxf` (Phoenix Paper, Wickliffe KY,
22-0018 Kamyr Digester, sheet 1 of 10, inspected 09/05/2026, techs E. Benoit / S. Walthour).
Josh: "This is a typical Digester overall drawing — keep for reference for future use."
Use it as the model for future digester / vessel overall drawings. (The DXF itself is not
stored in the project; this is a description of how it is built.)

## Sheet
- TEAM portrait border (TEAM 4-2016 logo block), border x 43.101–52.690, y 12.777–28.546;
  title block top line y 13.243. Vessel centreline x 47.896 (centre of sheet).
- Vessel fills the sheet from ~14.14 (bottom nozzle flange) to ~27.85 (top nozzle flange).
- Title block filled: drawn by J.B., date drawn 12/2012, N.T.S., 1 OF 10, equipment
  "22-0018 / KAMYR DIGESTER", client "PHOENIX PAPER / WICKLIFFE, KY", technicians as 2-line MTEXT.

## Vessel outline (all layer 0, LINE entities)
- Widest courses (1–5) 4.50 wide (x 45.646–50.146); others scaled off it
  (7–12: 4.346; 14–15: 4.215; 17: 3.073). Cones (6, 13, 16) are sloped lines between widths.
- Heights not to scale (roughly proportional to the real course heights).
- Each course = left wall, right wall, and a LINE across the vessel at its bottom seam;
  top tangent line closes course 17.
- **No skirt** drawn. Bottom head and top head are 2:1 ellipses (ELLIPSE entities, two arcs each,
  broken where the nozzle neck meets the head); bottom 48" outlet and top 60" nozzle drawn as a
  short neck + flange rectangle.
- "(2:1 ELLIPTICAL)" MTEXT written inside each head.
- Manways: "MW" at each side of the bottom course, drawn as half-circle ARCs (r ≈ 0.18) on the
  shell walls with MTEXT "MW" beside them.

## Course dimensions / labels (right side)
- Real AutoCAD **DIMENSION** entities (rotated/vertical, 90°), dimstyle Standard
  (DIMTXT 0.055, DIMASZ 0.085), one per course, chained from seam to seam.
  Extension points on the right wall at each seam; dimension line at x ≈ 50.785.
- Dimension text is overridden with the course info, ROMANS, scaled to 0.07 (\H1.27273x):
  `SHELL\PCOURSE 1\P9'-7 1/4"\PNOM. 1.664"` → 4 stacked lines: SHELL / COURSE n / height / NOM.
- Short cone courses (6, 13): text moved off the dimension (user-positioned) at smaller height
  (\H0.90909x ≈ 0.05), two lines: `SHELL COURSE 6 2'-2"` / `NOM. 1.532"`.
- Heads labelled to the right as centred 2-line MTEXT (0.07 ROMANS):
  `TOP HEAD (H2)` / `NOM. 0.699"`, `BOTTOM HEAD (H1)` / `NOM. 0.699"`.

## Screen / blank zones (internal screen girdles)
- Zones are divided into rows by GRAY-layer lines, linetype HIDDEN2, running across the shell,
  and into **12 equal columns** (circumferential positions 1–12) by vertical HIDDEN2 lines.
- Row names are MTEXT (0.07 ROMANS, left-attached) to the LEFT of the vessel, between short
  horizontal LINEs (x ≈ 44.2–45.2) at each row boundary. Upper group (courses 10–12):
  S/S BLANKS, UPPER UPPER COOK SCREENS, LOWER UPPER COOK SCREENS, S/S BLANKS,
  UPPER LOWER COOK SCREENS, LOWER LOWER COOK SCREENS. Lower group (courses 1–5):
  EXTRACTION S/S BLANKS, UPPER EXTRACTION SCREENS, LOWER EXTRACTION SCREENS,
  WASH S/S BLANKS (×3), WASH SCREENS.
- Column numbers 1–12 (MTEXT 0.07) written in blank rows.
- Screen/item symbol: closed LWPOLYLINE square 0.135 × 0.135 with a CIRCLE r 0.0405 centred in it,
  set in the lower-left of the column cell.
- "OPEN" notes (MTEXT 0.07 ROMANS) on layer **ISSUES** (red) in the cells where an item is open.
- Row of small circles (r 0.0405) just above the bottom tangent (y ≈ 14.69) at irregular
  positions (likely nozzles/ports near the bottom).

## Layers / styles used
- 0 (vessel, text, dims), GRAY (HIDDEN2 grid lines), ISSUES (red "OPEN" notes), BORDER, Logo.
- Text: ROMANS 0.07 for all vessel labels; ROMANT 0.08 for title block equipment/client.
