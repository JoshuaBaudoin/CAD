# Drawing log

History of drawings made in the CAD project, plus build notes for reuse. **No rules live here.** All rules are in `Drawing Instructions.md` (the project rulebook) and, for digesters, `digester-protocol-22-0018-final.md`. (The rules that used to be at the top of this log were merged into the rulebook on 12/01/2026.)

## Figure 13, 13A–13F — GP Cellulose, Brunswick GA (12/03/2026)
- Field PDF `Figures 13A - 13F Field Dwg.pdf` (3 pages, tech Daniel Shevchenko, 11/18/2026 on page 1, 11/30/2026 on pages 2–3). One drawing per highlighted circuit: Figure 13 (teal), 13A (yellow), 13B (purple), 13C (green), 13D (orange), 13E (pink), 13F (blue) — sheets 1–7 of 7. 13B and 13C are on the 11x17 blank; the others on Blank_Landscape_v2.3.
- Josh's choices: CML / UT circles stay on layer UT & NOZZLES, everything else on 0 (kept rule 6.1); teal FIG 13 line drawn too.
- Title block: JB / 12/2026 / N.T.S. as before, D. SHEVCHENKO, client GP CELLULOSE / BRUNSWICK, GA. Equipment number (FIGURE 13…) and name (from the field "Drawing:" line) are blue guesses — the field equipment boxes are blank.
- Build notes in `cad-scripts/figures13.md`.
- Open items (blue / asked in delivery): lap-joint flanges drawn with the WN flange block; support types (arrow, X + stick) all drawn as the Ver 4 support arrow; reducers (8"x6", 6"x4") shown as size labels only; small squares on 13B not drawn; clouds ("carbon steel") not drawn; match-point symbol (rule 4.3) is a blue lettered circle; CML numbers 5, 6, 8, 9 on 13C read from handwriting (blue).

## 310200 #4 Bleach Plant Dry Air Receiver — GP Cellulose, Brunswick GA (12/03/2026)
- Field PDF `4_Bleach_Plant_Dry_Air_Receiver_drawing.pdf` (1 hand sketch on grid paper, heads + shell rollout, no title block, no dimensions, no UT readings). Title block values from Josh: same as 144007/144008 (GP CELLULOSE / BRUNSWICK, GA, E. BENOIT, 11/18/2026).
- Files: `310200_Dry_Air_Rec_Heads.dxf` (sheet 1 of 2) and `310200_Dry_Air_Rec_Shell.dxf` (sheet 2 of 2) — same blank templates as 144007. Josh's instructions recorded as 8.21 (no dims when none given) and 8.22 (heads and shell on separate drawings).
- Heads: 1" nozzle at centre of H1, 2" PSV at centre of H2; no dims, no UT legend, no head type (not on sketch).
- Shell: 3 courses, equal heights (none given); long seams C1 180°, C2 ~345°, C3 180°. 6" nozzles with repads at 90° in C3 and C1 (REPAD / WEEP HOLE PLUGGED), 1" TOL at ~280° in C1, 24" M/W with repad split at 0° in C1 (size and "M/W" red), notes bottom-left ("LIGHT" oxidation red).
- Build script: `/home/claude/scripts/job310200.py`.

## 144008 #4 RB Air Dryer Receiver A — GP Cellulose, Brunswick GA (12/03/2026)
- Field PDF `4_RB_Air_Dryer_Receiver_A_Drawing.pdf` (2 scanned pages, external views, inspected 11/18/2026, tech E. Benoit). Twin of Receiver B (144007): 30" dia, 5' tall, 1 course, 2:1 heads. Same blank templates as 144007.
- Files: `144008_Air_Dry_Rec_A_Shell.dxf` (sheet 1 of 2) and `144008_Air_Dry_Rec_A_Heads.dxf` (sheet 2 of 2). Title block as 144007 but 144008 / #4 RB AIR DRYER RECEIVER A.
- Shell: same UT bands as 144007. TOLs in a column at 135°: 1/2" @ ~3'-11", 1/4" @ ~3'-0.5" (red), 2" @ ~2'-7.5" (label below), 3/4" @ ~1'-6" (red) + "NO BULL PLUG", 1/2" @ ~3" (red). N/P at 20° ~1'-1"; N/P INFO note at 225° (NB# / S/N 144008). Two faint erased marks on the field form not drawn.
- Heads: same UT dots as 144007; N-1 / N-2 4" at centre (label below); 2" TOL toward 0°, between the 2" and 6" rings, label to the left of the circle (2.6).
- Build script: `/home/claude/scripts/job144008.py` (copy of job144007.py).

## 144007 #4 RB Air Dryer Receiver B — GP Cellulose, Brunswick GA (12/03/2026)
- Field PDF `4_RB_Air_Dryer_Receiver_B_drawing.pdf` (2 scanned pages, external views, inspected 11/18/2026, tech E. Benoit). Vertical vessel, 30" dia, 5' tall, 1 course, 2:1 heads.
- Files (Josh's uploaded bases, names kept per 7.4): `144007_Air_Dry_Rec_B_Shell.dxf` (Internal Shell template, sheet 1 of 2 as on the field form) and `144007_Air_Dry_Rec_B_Heads.dxf` (Vertical Vessel – Internal Heads v1r0, sheet 2 of 2).
- Title block: JB, 11/2026 (as on 050275), N.T.S., 11/18/2026, E. BENOIT, 144007 / #4 RB AIR DRYER RECEIVER B (line 1 / line 2), GP CELLULOSE / BRUNSWICK, GA.
- Shell: UT 1' x 90° → bands 2", 1', 2', 3', 4', 4'-11" at 0/90/180/270 (half dots on both 0° edges), labels right; overall dim 5' (template dim moved to the left). TOLs in a column at 45°: 1/2" @ ~4'-2", 3/4" @ ~3'-1", 2" @ ~2'-7" (label below), 3/4" @ ~1'-1" + "NO BULL PLUG", 3/4" @ ~3" (size red — hard to read). N/P square at 20° ~1'; N/P INFO note at 135°. General notes bottom-left (PSV test tag / discharge pipe / internals exposed; coating failure with light corrosion; no grounding; 0° = north).
- Heads: UT 6" x 90° → dots 2", 6", 1' from perimeter at 0/90/180/270 (true proportion of 15" radius), 0° row labelled; N-1 4" (H1) and N-2 4" (H2) at centre, name/size below the circle (1' dots above would crowd it); 2" TOL toward 180° on each head, label above; "2:1 ELLIPTICAL" under each title; diameter dim 30". Template example UT dot, grid lines and everything outside the border deleted.
- Build script: `/home/claude/scripts/job144007.py` (dxflib.py + half_dot, title-block attribute setter, DIMENSION + *D block shifter).

## 050275 Finish Air Dry Receiver — GP Cellulose, Brunswick GA (12/02/2026)
- Field PDF `050275_Field_drawings.pdf` (2 scanned pages, inspected 11/17/2026, tech E. Benoit). Vertical vessel, 48" dia, 10' tall, 1 course, 2:1 heads.
- Files: `050275H.dxf` (External Heads v2 template, sheet 1 of 2) and `050275S.dxf` (External Shell v2 template, sheet 2 of 2). File names follow the template note (equipment no. + component letter; H used for the heads sheet).
- Title block: JB, 11/2026, N.T.S., 11/17/2026, E. BENOIT, 050275 / FINISH AIR DRY RECEIVER, GP CELLULOSE / BRUNSWICK, GA.
- Heads: UT 6" x 90° → dots at 2", 6", 1' from the perimeter at 0/90/180/270 on both heads, 0° row labelled; H1 1" TOL at centre; H2 lifting lug at centre; "2:1 ELLIPTICAL" under each head title; diameter dim 48".
- Shell: UT 1' x 90° → bands 2", 1'–9', 9'-10" at 0/90/180/270 (half dots on both 0° edges), labels on the right; overall dim 10'. Items: N-1 8" (split at 0°), N-2 8" at 270°, 2" PSV, GAUGE and 1" TOL at 270°, 1" TOL at 90°, N/P and M/W 12"x16" split at 0°. Nameplate data note (N/P INFO) inside the rollout at 135°; heads nominal ".281"" in red.
- Elevations of items are read off the sketch (not dimensioned), shifted slightly so no item sits on a UT band. The full-height line at 180° on the field form was not drawn as a seam (UT readings were taken at 180°).
- Template grid lines and everything outside the border deleted (template note). Build script: `/home/claude/scripts/job050275.py` (uses dxflib.py plus half-dot / ellipse helpers).

## 27-75-001 Kamyr Digester — Smurfit Westrock, Cottonton AL (12/01/2026)
- 17 sheets drawn from `25-75-001_Field_Dwg.pdf`; details and the list of red guesses in `27-75-001-digester-drawings.md`.

## 22-0018 Kamyr Digester — Phoenix Paper, Wickliffe KY (11/2026)
- Field drawings: `22-0018-field-drawings.md`. Josh's revised finals became the digester protocol (`digester-protocol-22-0018-final.md`) and the overall reference (`digester-overall-reference.md`).

## Mill Air Header Plan View (test run, 11/20/2026)
- File: `Mill Air Header Plan View.dxf`, on Josh's Blank_Landscape_v2 border. Redrawn from page 1 of the Figure 1 PDF (the Corrosion Probe "DON'T CAD – REF ONLY" overview) as a test of the Ver. 5 symbols. Josh: "looks good".
- Title block left at template defaults at Josh's request ("leave the border as is for now").
- Content: 10" header (red, layer PIPE-10) from SEE FIG 2 up 8' and 3', SE run 85'-3", rolled offset (13'-6" / 5'-2"), SE run 202'-9" to the top corner; 3" line (orange, layer PIPE-3) down 49' through a Ver. 5 `VLV-GATE-THD-VNW` (SIZE 3", NAME left blank — no valve ID on the reference) to the Brownstock Air Receiver; receiver dims 1'-11" / 1'-8"; north arrow pointing upper-left as on the reference; estimated length notes (3" orange 53 FT, 10" red 318 FT, total 371 FT); "MILL AIR HEADER PIPING - ISOMETRIC VIEW / PLAN VIEW / NTS".
- Predates the ROMANS 0.0625" text rule and the pipe-on-layer-0 rule (pipe was on colored PIPE-10 / PIPE-3 layers to match that reference's color legend).
- Assumptions to confirm: valve end type (threaded chosen; the Figure 1 sketch shows a 3" flanged gate valve at the receiver, which Ver. 5 doesn't have yet); the reference's "for inspection reference only" note and Corrosion Probe title block were not copied.
- Layers: PIPE-10 (red, 0.50 mm), PIPE-3 (orange 30, 0.35 mm), DIMS, NOTES, SYMBOLS, EQUIP. Dimensions are drawn as lines/arrows/text (not AutoCAD DIMENSION objects).

## Figure 1 — GP Cellulose, Brunswick GA (Mill Air Header)
- File: `Figure 1.dxf` (on Blank_Landscape_v2 / TB-LANDSCAPE). Drawn 11/19/2026 from field sketch (PDF page 2; page 1 marked "DON'T CAD – REF ONLY").
- Title block: EQUIP_NO FIGURE 1, EQUIP_NAME MILL AIR HEADER (taken from ref page 1, sketch left it blank), CLIENT GP CELLULOSE / BRUNSWICK, GA, TECHNICIAN BRANDON TAYLOR (read from handwriting, unconfirmed), inspected 11/19/2026, 1 OF 1. (Predates the title-block, text and pipe rules: technician and equipment name still need Josh's confirmation; pipe is on a PIPE layer; break followed the sketch with "A" bubbles and no break symbol.)
- Content: 10" header with CML/UT locations 1–7, From Figure 2 flanged connection, off-page connector A (from/to same page), two rolled offsets with dashed construction lines, 10"x4" reducer + 4" flanged ball valve at header end, 3" riser off a weldolet with two flanged ball valves looping to vertical (CML 6), down to run (CML 7) with 3" flanged gate valve, 3"x6" reducer and flange into the 234036 Dry Air Receiver ("Brownstock Air Receiver"); 1" (gate + plug, off weldolet) and 3" (ball + plug) branches off the bottom of the vertical run.
- Assumption: the vertical run passes behind the 10" header (no connection) where they cross.

## How drawings are built (build notes for reuse)
- Ver. 5 named blocks are copied into the drawing as-is (geometry + ATTDEFs, new handles), inserted at scale 1.0 with no rotation, and get ATTRIBs (SIZE, NAME) offset by the insert point. Text style ISO30/ISO330 must be added to the drawing's STYLE table when used. Ver. 5 threaded valves have no pipe stubs: break the pipe line at the bowtie ends (half-length 0.1796 along the pipe).
- Non-attribute text: TEXT/MTEXT entities with style ROMANS and an explicit height (rulebook 2.11).
- Layout approach: lay out runs in iso directions with lengths chosen for symbol room (not field lengths), then centre the whole thing in the drawing area (≈ X 0.05–9.48, Y 0.53–7.26 on the border); if it doesn't fit, shorten long plain runs or add a pipe break with match points.
- Older approach (Figure 1): symbols copied from NEW_SYMBOLS Ver. 4 model-space geometry into named blocks: VLV-BALL-FLG-NE, VLV-BALL-FLG-V, VLV-GATE-FLG-NE, FLG-WN-NE, FTG-REDCONC-BW-NE, FTG-WOL-UP, FTG-PLUG-SW, SUPT-SHOE-NE / -NW (typical support), SUPT-HANG-NE (typical hanging support), SUPT-CLAMP (ring only, used on vertical pipe at 60°), WELD-DOT (filled, like library "Dot Small"), ANNO-COMPASS-ISO.
- Library source windows (Ver. 4 model coords): ball NE 26.47–27.39 × 19.74–20.29; ball V 25.72–26.04 × 19.99–21.06; gate NE 25.47–26.24 × 24.13–24.59; WN flange NE 33.54–34.06 × 16.18–16.50; welded conc. reducer NE 34.28–34.78 × 12.49–12.80; shoe NE 18.38–18.72 × 21.95–22.16; shoe NW 20.78–21.12 × 21.95–22.16; hanger 19.92–20.00 × 21.21–21.46; olet 23.65–23.75 × 18.16–18.29; plug 20.855–20.925 × 19.29–19.37; compass 23.95–25.05 × 24.90–25.66; line continuation (pipe break) NE 24.15–24.48 × 21.85–22.12, NW 24.65–25.0 × 21.85–22.12.
- Ver. 4 iso symbols are reused in other directions by rotating in 60° steps. Valves/flanges/reducers inserted at 0.5 scale, supports 0.6, others 1.0.
- Layers used so far: SYMBOLS, SUPPORTS, WELDS, NOTES, UT & NOZZLES (CML / UT location balloons); linetype DASHED-ISO. Pipe itself goes on layer 0.
- Digester DIMENSIONs are written with their own *D geometry blocks (horizontal text, DIMTIH/DIMTOH set in the DSTYLE override); build scripts for 27-75-001 are listed in `27-75-001-digester-drawings.md`.
- Vessel templates (External Heads / Shell v2): before delivery delete the GRID LINES layer and everything outside the border (template note). Hatch seed points in the template legend can be stale — test hatch position by boundary only.
- Reusing a template DIMENSION (e.g. the 30' overall dim on the Internal Shell template as a 5' dim): shift both the DIMENSION entity's points and every coordinate in its *D block, and change the text in both places.
