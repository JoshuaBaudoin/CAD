"""Folder and template paths for the CAD build scripts.

Every script gets its paths from here, so if a folder or template file name
changes, change it in this file only. Paths are relative to the cad-project
folder, so the project can be moved anywhere.
"""
from pathlib import Path

ROOT      = Path(__file__).resolve().parent.parent   # the cad-project folder
TEMPLATES = ROOT / "templates"
FIELD     = ROOT / "field sketches"
OUT       = ROOT / "drawings"
JOSH      = ROOT / "edited by Josh"

# Josh's blank templates (match these names to the files in templates/)
SHELL_TEMPLATE    = TEMPLATES / "Vertical_Vessel_-_Internal_Shell_v1r2.dxf"
TOP_HEAD_TEMPLATE = TEMPLATES / "Vertical_Vessel_-_Internal_Top_Head_v1r0.dxf"
BOT_HEAD_TEMPLATE = TEMPLATES / "Vertical_Vessel_-_Internal_Bottom_Head_v1r0.dxf"

OUT.mkdir(parents=True, exist_ok=True)
