"""Compile the variable desktop and web fonts from the UFOs."""

import os
from pathlib import Path

from fontTools.designspaceLib import DesignSpaceDocument
from ufo2ft import compileVariableTTF
from ufoLib2 import Font

ROOT = Path(__file__).parent
OUTPUT = ROOT / "fonts"


def build():
    os.environ["SOURCE_DATE_EPOCH"] = "1798502400"
    doc = DesignSpaceDocument.fromfile(ROOT / "sources/PocoLoco.designspace")
    doc.loadSourceFonts(Font.open)
    font = compileVariableTTF(doc, useProductionNames=False)
    font.recalcTimestamp = False
    font["head"].modified = font["head"].created
    OUTPUT.mkdir(exist_ok=True)
    font.save(OUTPUT / "PocoLoco.ttf")
    font.flavor = "woff2"
    font.save(OUTPUT / "PocoLoco.woff2")


if __name__ == "__main__":
    build()
