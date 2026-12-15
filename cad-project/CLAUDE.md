# CAD project rules – read before any work

(Copied from the claude.ai "CAD" project instructions, 12/15/2026.)

Before any drawing, DXF, template, border or LISP work in this project:
1. Read "Drawing Instructions.md" (the rulebook) and follow it on every drawing.
2. For digester jobs, also read "digester-protocol-22-0018-final.md".
3. These two files are the only rule files. "drawing-log.md" is history and build notes only.

Any instruction I give in any CAD chat applies to all drawings in this project, past and future, not just the one being worked on. Add every new instruction to the rulebook (or the digester protocol if it is digester-only) so other chats get it too.

Before acting on any instruction I give, check it against the rule files. If it contradicts a written rule, stop and alert me first: quote the rule (file and number) next to my instruction and ask whether to (a) replace the rule, (b) make a one-time exception, or (c) keep the rule. Do no work on it until I answer. Rule priority is in section P of Drawing Instructions.md.

Re-read the rule files at the start of every new drawing or LISP task, even in an older session – they may have been updated in another session.

## Files in this folder
- `Drawing Instructions.md` – the rulebook (rule file)
- `digester-protocol-22-0018-final.md` – digester-only rules (rule file)
- `drawing-log.md` – history and build notes only
- Reference docs: `digester-overall-reference.md`, `shell-dwg-reference-josh-edit.md`, `vessel-internal-shell-reference.md`, `border-template-tb-landscape.md`, `piping-symbol-library-v5.md`, `piping-symbol-library-v4.md`, `22-0018-field-drawings.md`, `27-75-001-digester-drawings.md`, `CAD Commands.txt`
- `cad-scripts/` – LISP (SHELLUT.lsp, PC.lsp), Python DXF builders (dxflib.py, shells.py, pages.py, heads.py, prev2.py, crop.py), README.md, figures13.md

## Folders and paths
- `templates/` – Josh's blank template DXFs and the symbol libraries (NEW_SYMBOLS Ver. 5 `15e4dce6`, Ver. 4). Not in this package – copy them in.
- `field sketches/` – field PDFs and page images.
- `drawings/` – finished DXFs (output).
- `edited by Josh/` – Josh's corrected versions.
- All script paths live in `cad-scripts/config.py`. Run scripts from inside `cad-scripts/`.
