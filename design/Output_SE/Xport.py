
#!/usr/bin/env python3

from pathlib import Path
import subprocess

PROJECT = Path(__file__).parent
NAME = PROJECT.name

SCH = PROJECT / f"{NAME}.kicad_sch"
PCB = PROJECT / f"{NAME}.kicad_pcb"

OUT = PROJECT / "exports"
OUT.mkdir(exist_ok=True)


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
            f"KiCad export failed (exit code {result.returncode})"
        )

    print("[OK] Export completed")


# ==================================================
# 1. SCHEMATIC PDF
# ==================================================

run([
    "kicad-cli", "sch", "export", "pdf",
    "-o", str(OUT / f"{NAME}_schematic.pdf"),
    str(SCH)
])


# ==================================================
# 2. PCB 3D RENDER
# ==================================================

run([
    "kicad-cli", "pcb", "render",
    "-o", str(OUT / f"{NAME}_3D.png"),
    "--width", "3000",
    "--height", "2000",
    "--quality", "high",
    "--preset", "follow_pcb_editor",
    "--rotate", "-45,0,45",
    "--zoom", "1",
    "--perspective",
    "--floor",
    str(PCB)
])


# ==================================================
# 3. PCB TOP VIEW (FRONT LAYERS)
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
# 4. PCB BOTTOM VIEW (BACK LAYERS)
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


print("\n" + "=" * 50)
print("Exportación completada correctamente")
print(f"Output directory: {OUT}")
print("=" * 50)
