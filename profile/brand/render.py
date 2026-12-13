"""Rebuild Relay exports and the stable press-kit filenames."""
from pathlib import Path
from shutil import copyfile
from subprocess import run
from sys import executable

root = Path(__file__).resolve().parent
kit = root / "relay"
run([executable, str(kit / "build.py")], check=True)
run(["rsvg-convert", "-w", "824", "-h", "824", "--page-width", "1024",
     "--page-height", "1024", "--left", "100", "--top", "100", "-b", "#142938",
     str(kit / "openpak-dark.svg"), "-o", str(kit / "openpak-discord.png")], check=True)
copyfile(kit / "openpak.svg", root / "openpak.svg")
for ink in ("black", "white"):
    copyfile(kit / f"{ink}.svg", root / f"openpak-{ink}.svg")
    copyfile(kit / f"{ink}-1024.png", root / f"openpak-{ink}.png")
for size in (512, 1024):
    copyfile(kit / f"openpak-{size}.png", root / f"openpak-icon-{size}.png")
for surface in ("light", "dark"):
    copyfile(kit / f"lockup-{surface}.svg", root / f"openpak-{surface}.svg")
