"""Check the development repertoire, metadata, shaping and interpolated outlines."""

from itertools import pairwise, product
from pathlib import Path
from string import ascii_uppercase, digits

import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from shapely import MultiPolygon, Polygon, intersects
from shapely.affinity import translate

ROOT = Path(__file__).parent
FILES = ROOT / "fonts"
CHARS = ascii_uppercase + digits + " .,:!?-+/"
WEIGHTS = range(100, 901, 100)
SIZES = (16, 20, 48, 96)


def check_metadata(font):
    names = font["name"]
    assert names.getDebugName(1) == "Poco Loco"
    assert names.getDebugName(8) == names.getDebugName(9) == "Broken Chair Media"
    assert names.getDebugName(14) == "https://unlicense.org/"
    for name in names.names:
        assert not any(
            path in name.toUnicode() for path in ("/Users/", "/tmp/", "C:\\")
        )
    assert font["head"].fontRevision < 1
    assert {chr(c) for c in font.getBestCmap()} == set(CHARS)
    assert {
        a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in font["fvar"].axes
    } == {"wght": (100, 400, 900), "opsz": (16, 96, 96)}
    assert [i.coordinates["wght"] for i in font["fvar"].instances] == list(WEIGHTS)


def silhouette(glyph, glyf):
    points, ends, flags = glyph.getCoordinates(glyf)
    assert all(f & 1 for f in flags), "Polygon test needs updating for Bézier curves."
    shapes = []
    start = 0
    for end in ends:
        ring = Polygon(points[start : end + 1])
        assert ring.is_valid and ring.area > 0
        if ring.exterior.is_ccw:
            assert shapes[-1].contains(ring), "A counter escaped its outline."
            shapes[-1] = shapes[-1].difference(ring)
        else:
            shapes.append(ring)
        start = end + 1
    shape = MultiPolygon(shapes)
    assert shape.is_valid and shape.area > 0
    assert shape.bounds[1] >= -150 and shape.bounds[3] <= 850
    return shape


def shape(font, text):
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(font, buffer)
    assert len(buffer.glyph_infos) == len(text)
    assert all(info.codepoint for info in buffer.glyph_infos)
    return [pos.x_advance for pos in buffer.glyph_positions]


def check_geometry(variable, face, weight, size):
    axes = {"wght": weight, "opsz": size}
    instance = instantiateVariableFont(variable, axes)
    hbfont = hb.Font(face)
    hbfont.set_variations(axes)
    cmap = instance.getBestCmap()
    glyf = instance["glyf"]
    chars = CHARS.replace(" ", "")
    shapes = {}
    for c in chars:
        shapes[c] = silhouette(glyf[cmap[ord(c)]], glyf)
    # Position each first glyph relative to the second origin. Shape actual
    # pairs so that negative advances from GPOS are included in this proof.
    for left in chars:
        run = "".join(left + right + " " for right in chars)
        advances = shape(hbfont, run)[::3]
        if left == "L":
            assert advances[chars.index("T")] < advances[chars.index("I")]
        for advance in set(advances):
            adjusted = translate(shapes[left], xoff=-advance)
            collisions = intersects(adjusted, list(shapes.values()))
            for i, collides in enumerate(collisions):
                if advances[i] == advance:
                    assert not collides, (axes, left, chars[i])
    return shapes["O"].area


def main():
    if not __debug__:
        raise RuntimeError("Run checks with Python assertions enabled.")
    ttf = TTFont(FILES / "PocoLoco.ttf")
    web = TTFont(FILES / "PocoLoco.woff2")
    check_metadata(ttf)
    check_metadata(web)
    for table in ("GPOS", "fvar", "gvar", "hmtx", "HVAR", "cmap"):
        assert ttf.getTableData(table) == web.getTableData(table), table
    face = hb.Face((FILES / "PocoLoco.ttf").read_bytes())
    for phrase in (
        "RACE YOUR STREAM!",
        "RACE MET JE CHAT!",
        "POCO LOCO",
        "100 VEHICLES",
    ):
        shape(hb.Font(face), phrase)
    areas = {
        (w, s): check_geometry(ttf, face, w, s) for w, s in product(WEIGHTS, SIZES)
    }
    for size in SIZES:
        ink = [areas[w, size] for w in WEIGHTS]
        assert all(a < b for a, b in pairwise(ink))
    assert areas[900, 16] < areas[900, 96]
    print(
        f"{len(CHARS)} characters, {len(areas)} instances, {(len(CHARS) - 1) ** 2} glyph pairs per instance passed."
    )


if __name__ == "__main__":
    main()
