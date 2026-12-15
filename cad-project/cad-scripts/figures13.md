# Figures 13 / 13A–13F build notes (12/03/2026)

Build scripts live in the working session (`figlib.py`, `figs.py`, `build_all.py`); the method is recorded here so it can be redone.

- **Inputs:** Blank_Landscape_v2.3 (8.5x11) / Blank_11x17_Landscape_v2.3 (11x17, used for 13B and 13C), NEW_SYMBOLS Ver 5 + Ver 4, field PDF `Figures 13A - 13F Field Dwg.pdf` (3 pages, 200 dpi crops with a pixel grid).
- **Title block first:** fill the v2.3 attribute block on the blank (tbfill), THEN add geometry (tbfill chokes on the SIZE/NAME ATTRIBs of inserted symbols).
- **Blocks:** copy the Ver 5 block text (BLOCK..ENDBLK) into BLOCKS with fresh handles, add a BLOCK_RECORD for each, add ISO30 / ISO330 styles, INSERT at scale 1 / rotation 0, centre the block's along-pipe extent on the position, ATTRIB for SIZE / NAME. Pipe LINEs are broken at the block extent.
- **Layout:** field pixel vertices -> each segment snapped to NE 30 / NW 150 / vertical, lengths proportional, scale found by bisection to fit the page (max 0.012 in/px), segments stretched where flanges / valves need room. Items are located by their nearest point on the run.
- **Break symbol:** the Ver 4 `Continuation` SPLINE copied, scaled 1.6, rotated to the pipe; lettered circle (blue) beside it. Final match-point symbol still undefined (rule 4.3).
- **Supports:** Ver 4 typical-support arrow (raw lines), tip on the pipe, shaft below.
- **Layers:** everything on 0 except CML / UT location circles, leaders and numbers on UT & NOZZLES (rule 6.1 kept, Josh's choice (c)).
- Circuit map: 13 teal, 13A yellow (two pieces joined by lettered E), 13B purple, 13C green (field pages 2 and 3, joined at B, 11x17), 13D orange, 13E pink (two pieces joined by lettered C), 13F blue.
