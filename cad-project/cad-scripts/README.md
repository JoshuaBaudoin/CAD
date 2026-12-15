# CAD build scripts (backup, saved 11/23/2026)

Python scripts Claude used to build the 22-0018 Kamyr Digester shell and head DXFs from Josh's templates. No outside libraries needed for the DXF work (raw DXF read/write); preview/crop use matplotlib and Pillow.

- `dxflib.py` — loads a DXF template, removes template entities, writes new LINE / LWPOLYLINE / CIRCLE / ARC / MTEXT / pattern HATCH (MT, PT, VB, MFE) / solid UT dot entities, saves with an updated HANDSEED. Non-ASCII characters are escaped (\U+XXXX) so AutoCAD can read the file.
- `shells.py` — shell rollout helpers: field-sketch → template coordinate mapping (Page), template cleanup, title block, course dimensions (left side), seams, screen rows, bars/attachments, nozzles, notes with straight (horizontal/vertical) leaders only, issue boxes, PT/MT/UT symbols, legend row.
- `pages.py` — the seven 22-0018 shell sheets (field pages 1–7 → Shell_Dwg2…Dwg8).
- `heads.py` — top head (field p8, degrees flipped CCW) and bottom head (field p9, external view mirrored to inside view).
- `prev2.py` — renders a DXF to PNG for checking (`python3 prev2.py in.dxf out.png`).
- `crop.py` — crops a rasterized field sketch page with a labelled grid for digitizing.

- `config.py` — all folder and template paths (added 12/15/2026). Paths are relative to the cad-project folder: `templates/` (Josh's blank DXFs and symbol libraries), `field sketches/` (field PDFs and the `hi-<page>.png` page images crop.py reads), `drawings/` (output, created automatically), `edited by Josh/`. Change folder or template names here only.

Run the scripts from inside `cad-scripts/` (e.g. `python heads.py`) so `config.py` and `dxflib.py` are found.

`pages.py` and `heads.py` are the 22-0018 job scripts and predate many current rules (red guesses, "MT OK", "N-?"). Use them as examples of a job script, not to rerun for new jobs. The reusable parts are `dxflib.py`, the helpers in `shells.py`, `prev2.py` and `crop.py`.
