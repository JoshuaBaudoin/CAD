# Piping Symbol Library — NEW_SYMBOLS Ver. 4 (reference index)

Source: `NEW_SYMBOLS_Ver._4.dxf` (AutoCAD 2018 format / AC1032, last saved by Joshua.Baudoin). Model-space legend sheet of **isometric** piping symbols used on Joshua's inspection isometrics. Coordinates below are model-space inches (sheet extents ≈ X 15–40, Y 2.6–35) so a symbol can be located with a zoom window.

Most symbols on the sheet are raw geometry or anonymous blocks (`A$C…`), so they are found by **section heading / location**, not by block name. Named blocks are listed at the end. Converted named blocks (gate valves so far) are in piping-symbol-library-v5.md.

## Planned block naming convention (in progress)
Josh is converting the symbols to named blocks. Full list (309 blocks, with orientation, base point, attributes and sheet location) is in the Sheet **"Piping Symbol Block Names"**: https://claude.ai/artifact/QvUboi4Tz2yjBdwUk8GLDn
- Pattern: `PREFIX-TYPE-END-ORIENT`, e.g. `VLV-GATE-FLG-NE`, `VLV-CHK-SW-UPNW`, `FTG-REDCONC-THD-VNE`, `INSP-CML-WILLIAMS`.
- Prefixes: VLV, FTG, FLG, STR, PSV, INST, EQ, NOZ, SUPT, LINE, INSP, ANNO, TB, LOGO.
- End codes: FLG flanged, THD threaded, SW socket weld, BW butt weld, WN weld neck.
- Orientation: NE / NW (iso run axis), VNE / VNW (vertical pipe drawn in NE or NW plane), H (flat horizontal), V (flat vertical, added by Josh in Ver. 5), UP / DN. Check valves use flow direction: NE, SW, NW, SE, UPNE, DNNE, UPNW, DNNW.
- Base point on pipe centerline; contents on layer 0 ByLayer; sizes/tags/CML numbers as attributes; style variants get -A / -B.
- Nozzle tags: one attributed block `NOZ-TAG` (NOZZLE#, SIZE) instead of one block per size.

## Drawing conventions on this sheet
- **Isometric**: every fitting/valve is drawn in the iso orientations (vertical, and both 30° directions), usually 4–6 rotations per symbol.
- **End-connection style** shown at the ends of each valve/fitting (verified against the gate valves):
  - **Flanged** – double bar (flange pair) with a small **circle = weld dot** at the weld-neck side.
  - **Threaded** – **no end marks**: plain bowtie with pipe stubs. (Corrected 11/20/2026 — an earlier version of this note wrongly said "single short tick"; Josh's library does not use ticks for threaded.)
  - **Socket weld** – bracket/"hook" ticks (short perpendicular with a return) at each joint.
  - **Butt-welded** – small dot on the line only.
- Valves: **gate** = bowtie; **ball** = bowtie with ellipse at center; **check** = Z-shape with an arrowhead (flow direction); **butterfly** = flange bars with an ellipse (disc) between.
- **45° lines**: separate symbol sets — "ONLY USE THESE FOR 45° ANGLES" and "ONLY USE THESE FOR 45° LINES (NOT SAME ANGLE AS ABOVE)".
- Reducers labeled size-to-size, e.g. `3"X2"`, `2"X1"`.

## Section index (heading → approx. location X, Y)

### Valves (right-center column block)
| Section | Flanged | Threaded | Socket |
|---|---|---|---|
| Gate valve | 25.9, 25.1 | 28.5, 25.1 | 30.8, 25.1 |
| Check valve | 25.9, 23.1 | 28.4, 23.1 | 31.0, 23.1 |
| Ball valve | 25.9, 21.1 | 28.4, 21.1 | 30.8, 21.1 |
| Butterfly valve | 25.9, 19.1 | 28.4, 19.1 | 30.8, 19.1 |
- Extra **Flanged Gate Valve** set at 33.8, 23.1
- 45° angle valve sets at 33.5, 21.1 and 33.5, 19.1
- **TOL/WOL valves** 23.2, 17.2 · **TOL/WOL gate valves** 24.8, 17.2 · **TOL/WOL ball valves** 26.5, 17.2 (½" branch sizes)
- **TOL/WOL valves with piping instrument (PI)** 20.9, 17.2
- **Y-strainers** 26.9, 27.0
- **Control valve / FV** example (`2" FV 371A 600#`) ~23.0, 21.4

### Flanges, fittings, reducers, unions
| Section | Threaded | Socket | Welded |
|---|---|---|---|
| Flange | 28.4, 17.0 | 31.0, 17.0 | Weld neck 33.2, 17.0 |
| Fittings (elbows, tees) | 28.4, 15.0 | 30.8, 15.0 | 33.3, 15.0 |
| Reducers (concentric/eccentric) | 28.4, 12.7 | 30.9, 12.7 | 33.5, 12.4 |
| Unions | 28.4, 11.0 | 30.8, 11.0 | — |
- **Flanged reducers** ~26.1, 12.5
- **TOL** 23.6, 18.4 · **WOL** 24.8, 18.4 (olets)
- **Caps** 22.1, 21.6 · **Plugs** 21.1, 19.7 (incl. `1" NC`)
- **Expansion joint** 21.7, 22.9
- **Line continuations** 23.9, 22.3 (break symbols) · **Into ground** 24.1, 21.3
- **Tubing** (SST) 23.6, 14.2
- **Decks** 24.2, 19.8

### Supports & insulation
- **Typical support** 19.2, 23.0 (labeled `SUPPORT`, `P.S.` = pipe support)
- **Typical hanging support** 18.8, 21.7
- **Spring hanger support** 18.6, 20.7 (`P/S`)
- **Insulation** 19.0, 19.2 · **INEOS oxide hard insulation** 16.1, 19.2 (`INS` / `NI` = insulated / not insulated break)
- **Pipe-wall clock position views** (0°/90°/180°/270° CML location on pipe) 16–17, 20–23

### Pressure relief & instruments
- **Pressure relief** 18.7, 17.6 — PSV symbols with tags (`PSV 312`, `PSV 323`, `C1-PSV-S600A`), nameplate example `2"X3" 175 PSIG SN: …`, `UA-004`
- **PI** (pressure indicator) bubbles 22.0, 16.4
- **Misc. symbols** 22.8, 11.9 — `PIT 861A`
- **Enardo lever type stack valve** (16 oz pressure / .4 oz vacuum) 22.7, 11.2
- **Flame arrestor** 22.6, 9.8
- **Rotary meter** 22.6, 9.2
- **Flow elements / transmitters** `FIT 1004`, `FE 1001/1004` ~23, 4–5
- **Flow arrows** 22.0, 25.0 · **Pump** 24.4, 23.6 (`P-3112B`)
- **Compass / orientation** (N/E/S/W, UP/DOWN) ~24.5, 25.3 · **Mill North** 21.4, 17.4

### Inspection / CML annotation
- **CML markers**: Williams CML 20.1, 26.9 · Clearfork CML 21.2, 27.1 (sunburst with `CML 003`)
- **Visual point** (`VT 1`) 19.3, 25.9 · **UT point** (`UT 1`) 20.7, 25.9 · `= UT INSPECTION LOCATION` 21.8, 25.7
- **Typical text format** 18.9, 24.9 (`TP`, `CML`, `DRT`, `UT` + number stacks)
- Inspection legend boxes 24.2, 25.9–26.9: **PT**, **MT**, **Vacuum box**, **MFE** inspection
- Recommendation tags 23.9, 27.6–27.9: **R-#** high / medium / low priority
- Missing-indicator / Enbridge UT point / UTT tag examples (`MGD-UTT-PP-130`, `MGD-UTT-ELB-010`, `PG-UTT-DP-010`) ~16–18.5, 26–28
- **Missing clamp** 16.6, 28.8

### Tanks, vessels, nozzles
- **Tank and vessel symbols** 23.2, 33.9 (couplings `1"–4" CPL`, nameplate data block)
- **Nozzle tags N-1 1"–24"**: flanged-cross symbols with size tags, rows at Y ≈ 32 (14"–24") and Y ≈ 29.5 (1"–13"), with circle tags beneath
- Horizontal vessel example `UTT-NK-150` 16.9, 31.6
- **Vessels** 17.8, 14.6 (many `ABC-1234` tagged vessel heads/shells, iso orientations)
- **Tanks** 16.4, 8.6 · **H2 separator** 17.2, 9.1 / 7.9 · heat exchangers `HE-1013`, `HE-1015`
- **Cutaway view of tank with orientation** (0/90/180/270°, man-way) ~37–40, 22–24

## Named blocks (insertable by name)
Fittings/valves: `CAP`, `UPFLANGE`, `LRFLANGE`, `FLG5`, `FLG6`, `UNION2`, `Union7`, `Union8`, `DresCoup2` (Dresser coupling), `Coup13`, `Coup14`, `Plug1`, `Reducer6`, `Reducer7`, `Reducer10`, `GateValveV3`, `GateValveH4`, `Gate SOL2/3/4`, `Control Valve 14`, `Expansion Joint1`, `PSV12 NO WELD`, `PSV19 NO WELD`, `WOL2`, `WOL8`, `PI1`, `SVP1`, `Filter3` (attrs TOP = vessel name, BOTTOM = vessel #), `C-LINE`, `Continuation`
Socket-weld tees/elbows: `SWT1`, `SWT6`, `SWT9`, `SWE2`, `SWE3`, `SWE5`–`SWE8`, `SWE10`, `SWE11`
Supports/misc: `Triangle Support`, `Smpl SuptA`, `Smpl SuptB`, `GROUND`, `North Arrow block`, `Arrow_1`, `Very Small Weld`
Inspection/annotation (with attributes):
- `GUL Start`, `Gul Start rev`, `GUL left right` — attr `GUL#` (guided-wave UT start)
- `Shot ID` — attrs Shot#, High#, Low# · `UT Readings` — High#, Low#
- `Indication Symbols` (medium / major / major-in-length indications), `Anomaly`, `Dot 5`, `Dot2`, `Dot Small`, `Dot White 4`
- `_TagHexagon - Imperial` — attr TAGNUMBER
Title blocks / templates:
- `Gul Design Format Block` (17×11) — DRAWING#, INSPECTOR, DATE, APPROVER, …
- `Williams Piping Template` (16.5×10.5) — PCMS EQUIP ID, PCMS CIRCUIT ID, INSULATED, REF P&ID DWG#, DES. TEMP, …
- `WILLIAMS_LOGO`, `TEAM8-07`, `TEAM-QUALSPEC 3-2016`, `TEAM 4-2016` (logos)
Example drawings embedded as blocks: `HAY-NDST-T3-LA-36 CAD DWG`, `AG-LO-4-004`, `AG-MGS-30-005 CAD`, `AG-CAD-2-061 CAD`, `F-ALBA-DGC-01`, `V-1055 CAD`, `H3-UA-003 pg 4/5`, `H3-SO--001`, `H3-SO-002`, `H6-MR-019`, `H6-PL-018`, `H6-GL-018`
