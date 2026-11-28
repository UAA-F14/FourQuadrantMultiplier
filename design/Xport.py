
#!/usr/bin/env python3

import sys
import subprocess
from pathlib import Path


# ==================================================
# PROJECT CONFIGURATION
# ==================================================

if len(sys.argv) != 2:
    print(f"Usage: python {Path(sys.argv[0]).name} <KicadProject/>")
    sys.exit(1)

PROJECT = Path(sys.argv[1]).expanduser().resolve()

if not PROJECT.is_dir():
    sys.exit(f"[ERROR] Project directory not found: {PROJECT}")

NAME = PROJECT.name

SCH = PROJECT / f"{NAME}.kicad_sch"
PCB = PROJECT / f"{NAME}.kicad_pcb"

OUT = PROJECT / "exports"
OUT.mkdir(parents=True, exist_ok=True)


# ==================================================
# VALIDATION
# ==================================================

if not SCH.is_file():
    sys.exit(f"[ERROR] Schematic not found: {SCH}")

if not PCB.is_file():
    sys.exit(f"[ERROR] PCB not found: {PCB}")


# ==================================================
# COMMAND EXECUTION
# ==================================================

def run(command):
    print(f"\n[RUN] {' '.join(map(str, command))}")

    result = subprocess.run(
        command,
        text=True,
        capture_output=True
    )

    if result.stdout:
        print(result.stdout)

    if result.stderr:
        print(result.stderr)

    if result.returncode != 0:
        raise RuntimeError(
            f"Command failed with exit code {result.returncode}"
        )

    print("[OK] Export completed")
# ==================================================
# 1. SCHEMATIC SVG
# ==================================================

import shutil

TEMP_SCH = OUT / "_schematic_temp"
TEMP_SCH.mkdir(exist_ok=True)

run([
    "kicad-cli", "sch", "export", "svg",
    "-o", str(TEMP_SCH),
    "--theme", "default",
    str(SCH)
])

# Move SVG to exports root
GENERATED_SVG = TEMP_SCH / f"{NAME}.svg"
SCHEMATIC_SVG = OUT / f"{NAME}_schematic.svg"

if not GENERATED_SVG.exists():
    raise FileNotFoundError(f"SVG not generated: {GENERATED_SVG}")

shutil.move(str(GENERATED_SVG), str(SCHEMATIC_SVG))
shutil.rmtree(TEMP_SCH)


# ==================================================
# 2. SCHEMATIC PNG
# ==================================================

run([
    "inkscape",
    str(SCHEMATIC_SVG),
    "--export-filename",
    str(OUT / f"{NAME}_schematic.png"),
    "--export-width=4000"
])
# ==================================================
# 3. PCB 3D RENDER
# ==================================================

run([
    "kicad-cli", "pcb", "render",
    "-o", str(OUT / f"{NAME}_3D.png"),
    "--width", "3000",
    "--height", "2000",
    "--quality", "high",
    "--preset", "follow_pcb_editor",
    "--rotate", "-45,0,45",
    "--zoom", "0.7",
    "--perspective",
    "--floor",
    str(PCB)
])


# ==================================================
# 4. PCB TOP VIEW
# ==================================================

run([
    "kicad-cli", "pcb", "export", "svg",
    "-o", str(OUT / f"{NAME}_top.svg"),
    "--layers",
    "F.Cu,F.Mask,F.Silkscreen,Edge.Cuts",
    "--mode-single",
    "--fit-page-to-board",
    "--exclude-drawing-sheet",
    "--check-zones",
    str(PCB)
])


# ==================================================
# 5. PCB BOTTOM VIEW
# ==================================================

run([
    "kicad-cli", "pcb", "export", "svg",
    "-o", str(OUT / f"{NAME}_bottom.svg"),
    "--layers",
    "B.Cu,B.Mask,B.Silkscreen,Edge.Cuts",
    "--mode-single",
    "--fit-page-to-board",
    "--exclude-drawing-sheet",
    "--mirror",
    "--check-zones",
    str(PCB)
])


# ==================================================
# SUMMARY
# ==================================================

print("\n" + "=" * 55)
print("EXPORT COMPLETED")
print("=" * 55)
print(f"Project : {PROJECT}")
print(f"Output  : {OUT}")
print("=" * 55)
