"""Generate single-ink marks with transparent signal cutouts from the canonical SVG."""
from pathlib import Path
from subprocess import run
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
ET.register_namespace("", "http://www.w3.org/2000/svg")
for name, ink in (("black", "#000000"), ("white", "#ffffff")):
    svg = ET.parse(root / "openpak.svg").getroot()
    defs, body, rim, slot, *signal = svg
    defs.clear()
    mask = ET.SubElement(defs, "mask", id="signal", maskUnits="userSpaceOnUse",
                         x="0", y="0", width="512", height="512")
    ET.SubElement(mask, "rect", width="512", height="512", fill="white")
    svg.remove(rim)
    for shape in [slot, *signal]:
        svg.remove(shape)
        shape.attrib.pop("fill-opacity", None)
        shape.set("stroke" if "stroke" in shape.attrib else "fill", "black")
        mask.append(shape)
    body.set("fill", ink)
    body.set("mask", "url(#signal)")
    path = root / f"openpak-{name}.svg"
    ET.ElementTree(svg).write(path, encoding="utf-8")
    run(["rsvg-convert", "-w", "1024", "-o", path.with_suffix(".png"), path], check=True)
