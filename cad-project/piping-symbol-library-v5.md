# Piping Symbol Library — NEW_SYMBOLS Ver. 5 (named blocks)

Source: `NEW_SYMBOLS_Ver.5.dxf` (AC1032). **Current copy: 12/14/2026, fourth pass** (Josh added weldolet and threadolet rows; Claude made them 32 blocks and put the loose balls / discs back inside their valve blocks. Earlier on 12/14: 23 new rows → 278 blocks, angles squared, tie point numbers made attributes, open PSV items fixed. File name kept as Ver. 5. Earlier: 12/11 PSVs; 12/10 Josh's label layout re-blocked; 12/09 Y-strainers; 12/08 unions, tubing, welded reducers; 12/05 eight loose rows blocked; 12/04 check valve base points moved to center). **Use these blocks directly in pipe drawings** (rule 5.1). For anything not yet a block, use Ver. 4 (piping-symbol-library-v4.md).

The file is a legend sheet in model space with the named blocks inserted one row per type, each in its own box (box heights 0.784, 1.0547 and 2.3152 for the vessels). The only loose geometry is the pipe beside the flange, union, reducer, strainer, PSV, support, line-break and valve blocks, and the TEXT sample row (stays text — Josh, 12/14).

**Sheet as of 12/14 fourth pass (for Josh to check):** the THREADED BUTTERFLY VALVE row is no longer on the sheet (its 8 `VLV-BFLY-THD-*` definitions are still in the file), and the THREADOLET BALL VALVE PLUGGED row appears twice (both rows use the same `VLV-OLET-BALL-PLG-*` blocks). Claude left both as Josh's file had them.

## Orientation codes
| Code | Meaning |
|---|---|
| NE / NW | Iso run NE–SW / NW–SE (pipe at 30° / 150° on paper) |
| VNE / VNW | Vertical pipe, symbol drawn in the NE / NW plane |
| NE-45 / NW-45 | Pipe drawn at **45°** on paper (45° runs / offsets); end lines at 105° / 75° |
| H / V (also HOR / VER, W / E) | Flat (non-iso) horizontal / vertical |
| Direction suffixes (check valves, olets, stems, reducers, tubing, some tees) | Direction the flow (check valves), the branch (olets, tees), the actuator (stems), the small end (reducers) or the run from its start (tubing) points: NE, NW, SE, SW, UPNE / UPNW, DNSW / DNSE, the four -45 directions, VUP / VDN, H-W / H-E, UP / DWN, VNE / VNW / VSE / VSW |
| PSV suffix `-<inlet>-<outlet>` | Direction each pipe leaves the valve: DN (inlet straight down), SW, SE, NW, NE, the -45 directions, W / E |
| 12/14 families | One direction word per block (see each family): E, W, UP, DN, NE, NW, SE, SW, NE-45, NW-45, SE-45, SW-45 (a direction on paper), or a pipe axis H, V, NE, NW, NE-45, NW-45. Angles without a word are written in degrees (060, 120, 240, 300). Where a row has two or more symbols with the same direction (iso vs flat, or the other side of the pipe), the names end -A, -B, -C … in sheet-column order. |

**45° convention:** a -45 symbol is the 30° symbol turned 15°: the pipe axis is exactly 45° / 135°, and the cross pieces are exactly 75° / 105°. Exceptions already in the file: the FLG-…-NE-45 / NW-45 flange blocks have vertical bars, and the control valve stem domes on the -45 stems sit at 60° / 120°.

## Families (block-name pattern → variants)
**Gate / ball / butterfly valves** `VLV-{GATE|BALL|BFLY}-{FLG|SW|THD}-…` — VNE, VNW, NE, NW, NE-45, NW-45, H, V. 24 blocks each. Two butterfly names are off; see the name issues below. **The ball (ball valves) and the disc (butterfly valves) are part of every block** (Josh, 12/14: "include the ball as part of the ball valve blocks in all instances").

**Check valves** `VLV-CHK-{FLG|SW|THD}-…` — by flow direction: UPNE, UPNW, DNSW, DNSE, SW, NE, NW, SE, NW-45, SE-45, SW-45, NE-45, H-W, H-E, VUP, VDN. 48 blocks.

**Pressure safety valves** `PSV-{FLG|THD|SW}-<inlet>-<outlet>` — 39 blocks. Columns 1–8 `-DN-SW … -DN-SE-45`; 9 `-SW-NW`; 10 `-SE-NE`; 11–12 `-DN-W`, `-DN-E`; 13 `-SW-SE` — either pipe can be the inlet, so this one block covers SW and SE inlets (Josh, 12/14); the name stays `-SW-SE`.

**Valve stems / actuators** `VLV-STEM-{CV|MOV|POV}-…` — 48 blocks, check valve suffixes = direction the stem points.

**Valve plugs** (12/14) `VLV-PLG-<dir>` — valve with plug, 16 blocks; dir = direction from the pipe connection to the valve / plug. Includes the short pipe stub at the connection.

**Weldolets / threadolets** (12/14) `FTG-WOL-<dir>`, `FTG-TOL-<dir>` — 16 each, 32 blocks: the olet diamond plus its branch stub; the weldolet diamond is solid-filled, the threadolet diamond is open. dir = the direction the branch leaves the header, using the same suffixes as the threadolet valve rows in the same column: VNE, VNW (branch up, diamond in the NE / NW plane), VSW, VSE (branch down), SW, NE, NW, SE, NW-45, SE-45, SW-45, NE-45, W, E, UP, DWN (flat). No attributes (no labels on the sheet).

**Threadolet ball / gate valves** `VLV-OLET-BALL-…`, `VLV-OLET-GATE-THD-…` — plugged, open, with instrument; named by branch direction. The ball is part of every olet ball valve block (12/14).

**Flanges** `FLG-{WN|SW|THD|LAP}-…`; **Unions** `FTG-UNION-{THD|SW}-…` — VNE, VNW, NE, NW, NE-45, NW-45, HOR, VER.

**Tees** `FTG-TEE-{BW|SW|THD}-…` — NE-UP, NW-UP, VER-SW, VER-NW, VER-SW-45, VER-NW-45, VER-SE, VER-NE, VER-SE-45, VER-NE-45, HOR-UP, HOR-DWN, VER-W, VER-E.

**90° elbows** (12/14) `FTG-ELL-{BW|THD|SW}-<leg>-<leg>` — 18 each, 54 blocks; the two words are the directions the legs leave the corner (e.g. `-DN-SW`, `-NE-NW`, `-DN-E`, `-E-UP`, `-120-240`). Legs 0.179 to the end; BW has the library weld dot at each end, SW socket ticks, THD end bars.

**Reducers** `FTG-RED-{FLG|THD|SW|BW}-…` — check valve suffixes, large end → small end. 64 blocks.

**Line caps** (12/14) `FTG-CAP1-<dir>` (square cap), `FTG-CAP2-<dir>` (round cap), `FTG-CAP3-<dir>` (open end arrow) — 16 each; dir = direction from the pipe to the cap. Each block includes its pipe stub (0.1658 / 0.2007).

**Hose connections** (12/14) `FTG-HOSE-<dir>` — 16 blocks, dir = from the pipe to the hose end; includes the pipe stub.

**Tubing** `LINE-TUBE-…` — 16 blocks.

**Y-strainers** `STR-Y-FLG-…` / `STR-Y-FLG-BLD-…` — 18 blocks.

**Line breaks** (12/14) `LINE-BREAK-<dir>` — 12 blocks, the C-LINE break curl only (no pipe); dir = direction the pipe runs away from the break.

**Line break match points** (12/14) `LINE-BREAK-MP-<dir>` — 12 blocks: C-LINE curl + match-point circle / ellipse + the letter as attribute MATCH (default `A`); no pipe.

**Pipe supports** (12/14) — supports only, **no pipe** in the blocks (Josh); name by pipe axis:
- `SUPT-X-<axis>` (X mark), 9 blocks; `SUPT-UBOLT-<axis>`, 12; `SUPT-UBOLT-BASE-<axis>`, 12; `SUPT-BASE-<axis>` (post and base plate), 5; `SUPT-HANG-<axis>` (hanger rod and clamp), 12.

**Penetrations** (12/14) `PEN-DECK-<axis>`, `PEN-GRND-<axis>` — 10 each; include the pipe lines through them (pipe runs exactly through the center).

**Flow arrows** (12/14) `ANNO-FLOW-<dir>` — 14 blocks, arrow + "FLOW" text (plain text, not an attribute); dir = direction the arrow points.

**Inspection symbols** (12/14) `INSP-UT-<dir>`, `INSP-CML-<dir>`, `INSP-VT-<dir>`, `INSP-TP-<dir>` (tie point) — 6 each; dir = direction from the pipe point to the symbol (where the symbol sits). Circle / equilateral triangle / hexagon, divider line and leader. The number is attribute NO (default `1`) on all four; the "UT" / "CML" / "VT" / "TP" word stays fixed text in the block (tie point number made an attribute at Josh's yes, 12/14).

**Vessels** (12/14) `EQ-VSL-01 … 12` — sheet-column order; the vessel tag is attribute NAME (default `ABC-1234`, multiline-capable).

**Not blocked:** the TEXT row (iso text samples, e.g. FROM COMPRESSOR / DISCHARGE PSV, 6"A-H5-XX-681, CD-UTT-DP-010) — stays text (Josh, 12/14).

## Base points (insertion point)
- **Valves (gate, ball, butterfly, check), PSVs:** valve center on the pipe centerline.
- **Stems:** foot of the stem. **Reducers:** center of the cone. **Unions:** middle bar. **Y-strainers:** center of the body.
- **Elbows:** the corner (where the legs meet).
- **Caps, hose connections, valve plugs:** the free end of the pipe stub (where they join the drawn pipe).
- **Line breaks / match points:** the cut end of the pipe (the C-LINE insertion point).
- **Supports:** on the pipe centerline at the support — where the post / hanger rod meets the pipe line, otherwise the support's center projected onto the pipe.
- **Penetrations:** center of the (inner) ellipse. **Flow arrows:** midpoint of the arrow.
- **UT / CML / VT / tie points:** the end of the leader (the pipe point).
- **Vessels:** center of the vessel's outline.
- **Weldolets / threadolets:** the diamond's point on the header (the tip opposite the branch stub).
- **Tubing:** start of the tubing. **Olet valves:** on the header. **Tees:** run / branch junction. **Flanges:** near the face.
- Pipe that is not in a block stays as loose lines on the sheet.

## Attributes — Josh's 12/10/2026 layout is the standard
**His positions are the reference — do not move or add attributes on these blocks without him asking.** Attribute text keeps the style and height of the block (rule 2.2).
- **SIZE only:** reducers (default `3"X2"`), threaded / socket weld / weld neck / lap flanges, unions, threadolet valves, Y-strainers.
- **SIZE and NAME:** gate, ball, butterfly and check valves.
- **NAME (multiline):** PSVs (tag), vessels (tag, 12/14).
- **NO:** UT / CML / VT / tie point number (12/14). **MATCH:** line break match point letter (12/14).
- **No attributes:** tubing, stems, tees, elbows, caps, plugs, hose connections, supports, line breaks, penetrations, flow arrows, weldolets, threadolets.
- **Don't crowd the valve** (Josh, 12/10/2026): a label never crosses the valve's outline; about 0.04 clear.
- Iso attributes are isometric text with the oblique angle written on the attribute (DXF 51). Flat symbols: upright ROMANS.
- When Josh draws the labels himself, they become attributes exactly where he put them; when he explodes a block to change labels, Claude re-makes it with the same name and base point.

## Block contents (Josh, 12/14/2026)
Every piece of a symbol lives inside its block — nothing of a valve sits loose on top of the insert. On 12/14 the ball ellipse of 4 flanged ball valves and 22 threadolet ball valves, the disc of 6 flanged butterfly valves, and the instrument ellipse of 2 threadolet gate valves with instrument (VNE / VNW) were found loose on the sheet over their inserts (the definitions had lost them). They were put back into the definitions from the 12/10–12/11 copy, and the loose copies were removed. The two threaded butterfly blocks that had lost their disc (`VLV-BFLY-THD-VNE`, `-NW-45`) were fixed the same way. Claude checks for loose pieces sitting on block inserts whenever it edits the library.

## Line angles and clean geometry (Josh, 12/05/2026: "ensure that the 30° and 45° polars are aligned"; 12/14 "yes to squaring off angles", yes to centering PSV inlets and closing gaps)
Symbol lines must be exactly on their 15° step: 0 / 30 / 90 / 150°, 45 / 135°, 60 / 120°, 75 / 105° for -45 cross pieces. Claude checks and squares every line when it makes or edits library blocks: a line within 0.6° of a step is put exactly on it, keeping its length; a pipe line through the base point is made to run exactly through it; other lines keep the end that is joined to the rest of the symbol, and lines joined at a moved point follow it. Pipe connections line up with the base point, and outline corners that nearly meet are closed (snapped together, no tiny bridge lines).
- 12/14 squared: penetration pipes (were 89.99 / 209.99 / 330.01°, moved up to 0.0043 to run through the ellipse center), VT triangles made equilateral (sides were 59.65° / 120.35°; apex moved 0.0028, divider and leader follow), support base plate top edges (30.47° / 149.53°), X-support arms, U-bolts, elbows, caps, hoses, plugs, UT / CML / TP leaders (tiny rounding errors), C-LINE curls in the line breaks (rotation 210.04 / 225.04° → 210 / 225°), and the loose pipe beside the supports and line breaks (29.99° / 89.99° → 30 / 90°). All other moves are under 0.0006. The WOL / TOL blocks were already exact.
- 12/14 PSVs: `PSV-FLG-DN-SW-45` / `-DN-SE-45` inlet flange and the loose inlet pipe moved 0.0062 so the inlet runs straight down from the base point; flat `-DN-W` / `-DN-E` bodies (FLG, THD, SW) closed at the valve center — corners snapped to the base point and the two tiny bridge lines in each removed. `-SW-SE` had no gaps.

## Name issues found 12/02/2026 (Claude uses the names as they are in the file)
- `VLV-BFLY-THD-NNW` (probably `VLV-BFLY-THD-VNW`); `VLV-BFLY-THHD-VNW` (extra "H"); `VL-BFLY-THD-H` (missing "V").
- `VLV-OLET-GATTHD-PLG-NW-45`; `FLD-SW-NW`; `FTG-TEE-VER-W` / `-VER-E` (missing `BW-`); `FTG-TEE-VER-SW` (missing `SW-`); `FTG-TEE-BW-VER-SE-45W` (extra "W").
- Olet ball names mix with and without `THD` (`VLV-OLET-THD-BALL-H-W` on the sheet); `VLV-OLET-BALL-THD-INST-V-NW` has an extra dash.
- Unused definitions not on the sheet: GateValveH4, 32412, FTG-TEE-BW-HOR-VER, VLV-OLET-GATE-THD-NNE, VLV-OLET-BALL-INST-VNE, VLV-OLET-BALL-SW, VLV-OLET-BALL-VNE / VNW / VSE / VSW, and (12/14) the 8 `VLV-BFLY-THD-*` blocks. Anonymous `A$C…` blocks: many are nested inside named blocks (PSV triangles, U-bolts, line cap ends, vessels, the olet diamond in the olet valves) and must stay; PURGE removes only the unused ones.
- Sheet labels: "THREADOLET BALL VALVE WITH INSTURMENT" (misspelled); third reducer row labelled "THREADED REDUCER" but socket weld.

## End-type convention (unchanged)
- Socket weld = bracket ticks. **Threaded = plain, no end marks.** Flanged = double bars. Butt weld = weld dot.
- Vertical flanges may run either NE/SW or NW/SE (rule 5.7).

## Revision history
- 11/20/2026: first issue, 12 gate valves (SW / THD).
- 12/02/2026: expanded to 281 blocks.
- 12/04/2026: check valve base points moved to the valve center.
- 12/05/2026: 118 new blocks; line angles squared; reducer SIZE made isometric.
- 12/08/2026: 48 new blocks (unions, tubing, welded reducers).
- 12/09/2026: 18 Y-strainer blocks; SIZE and NAME on every block.
- 12/10/2026: Josh's label layout re-blocked (three passes).
- 12/11/2026: 39 PSV blocks with the tag as a multiline NAME attribute.
- 12/14/2026: 278 blocks from Josh's 23 new rows (supports, line breaks and match points without the pipe; elbows, caps, plugs, hose connections, penetrations, flow arrows, UT / CML / VT / tie points, vessels); labels made attributes on vessels (NAME), UT / CML / VT (NO) and match points (MATCH). TEXT row left as text.
- 12/14/2026 (second pass, Josh: "no to text row, yes to tie points, yes to squaring off angles"): tie point number made attribute NO; near-miss angles squared in all 278 new blocks and the loose pipe beside the supports and line breaks (see Line angles).
- 12/14/2026 (third pass, Josh: "2 yes, 3 yes, SW inlet is fine"): inlet centered on the -45 flanged PSVs; flat PSV corners closed; `-SW-SE` PSV kept as named and noted as covering either inlet.
- 12/14/2026 (fourth pass, Josh: "include the ball as part of the ball valve blocks in all instances and i added wol and tol symbols"): 37 balls / discs / instrument ellipses put back inside 37 valve definitions, 47 loose copies removed from the sheet; 32 new blocks `FTG-WOL-*` / `FTG-TOL-*` (weldolet fill made solid and non-associative in all 16; columns 1–2 had a line-pattern fill). File name kept as Ver. 5.
