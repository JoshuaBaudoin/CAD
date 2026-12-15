# Shell rollout drawing — Josh's corrected example (22-0018 Shell Dwg 2, 11/24/2026)

Source: `22-0018_Shell_Dwg2 (1).dxf` — Josh's edit of Claude's sheet 2 of 10 (courses 16 & 15),
uploaded as the reference for how shell rollout sheets should look. Use it with
`Drawing Instructions.md` (sections 0, 2, 8, 9, 11); where they differ, the rulebook wins.

## What Josh changed (= how to draw it)
- **Course dimensions**: real DIMENSION entities on the LEFT of the rollout (dim line x ≈ 31.347,
  the template's own dims), text overridden `COURSE 16\P(CONICAL)\P8'-2 7/8"` with stacked
  fractions (`\S7#8;`) and `\H0.8963x` — not hand-drawn lines/arrows.
- **Seam labels** (`C-16`) outside the rollout on the right, at each seam line (0.07, bottom-center).
- **Attachment bars / weld pads**:
  - Bar = vertical LINE on layer 0 from the course edge to the seam (not trimmed at the pad).
  - Pad = T-shape on layer **MT**: base 0.25 wide × 0.10 tall centered on the seam, stem
    0.10 wide × 0.10 tall toward the bar. Whole T hatched MT (ANSI31 90°, scale 0.25).
    No separate black pad rectangle. Seam line runs through the pad, not trimmed.
  - Label = bar name only (`S16A`, `S15A`, `S15A-T`, `S15A-B`), MTEXT 0.0625 rotated 90°
    (vertical, reading up) just right of the bar line. **No "MT OK".**
- **Nozzles**: circle on 0 with the size inside (`10"`); name stacked above, centered
  (`K1000A\PTOP`). Unknown-number nozzles: size only (Josh removed the red `N-?`).
- **Issues text**: on layer ISSUES (red) or red inline: e.g. `DEEP .250"\PGOUGE\P1.040" RW`,
  `HEAVY\PBLISTER`, `.160" PIT\P1.107" RW`, `GENERAL CR/PITS .07" WITH\PSCATTERED HIGHER PITS`.
  Readings written as `PIT .110"` then `1.180" RW` (remaining wall AFTER the value, "RW" suffix).
  Paragraphs centered (`\pxqc;` or middle/bottom-center attachment).
- **Pits**: small red revision clouds (closed LWPOLYLINE, ~6 arcs, bulge ≈ -0.52, ~0.08–0.10
  across) on ISSUES at the pit location. Blister = larger revcloud around the area.
- **Repairs R-#**: `{\LR-1}\P11" LIN. IND.` — R-# underlined on line 1, description below not
  underlined, bottom-center, on ISSUES. Linear indications boxed with ISSUES rectangles
  (~0.28 × 0.125) or an outline polyline along the seam for long ones (R-3 90").
  "LIN. IND." = linear indication.
- **Ditching** noted with stacked fractions (`{\H0.7x;\S3#16;}" DITCHING`) and a small wavy
  polyline on the seam.
- **Leaders**: few; arrowhead SOLID + straight polyline on ISSUES. Used outside the shell
  where possible (R-5 note moved to the right margin with a horizontal leader).
- **General notes** like `MT-100%` sit outside the rollout (bottom-left) with a short leader.
- **Legend** moved to the bottom-right (`= MT INSPECTION`); only symbols used.
- Removed Claude's unsure/extra notes (e.g. "LIMITER", duplicate readings) and all "MT OK".
