"""Check the development repertoire, metadata, shaping and interpolated outlines."""

from itertools import pairwise, product
from pathlib import Path
from unicodedata import normalize

import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from shapely import MultiPolygon, Polygon, STRtree
from shapely.affinity import translate

ROOT = Path(__file__).parent
FILES = ROOT / "fonts"
# Independent of the drawing tables. Include every printable ASCII character,
# Latin letters U+00C0–U+017F and the game's modern Greek and Cyrillic sets.
SPACES = " \u00a0\u2009\u200b\u202f"
MARKS = "\u0300\u0301\u0302\u0303\u0304\u0306\u0307\u0308\u030a\u030b\u030c\u0326\u0327\u0328\u0344"
CHARS = (
    "".join(map(chr, range(33, 127)))
    + "".join(map(chr, range(192, 384)))
    + "ȘșȚțẞȷ"
    + "ΆΈΉΊΌΎΏΐΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩΪΫάέήίΰαβγδεζηθικλμνξοπρςστυφχψωϊϋόύώ"
    + "ЁЄІЇЍАБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюяёєіїѝҐґ"
    + "¡£©«®°·º»¿ʼ;·‐‑–—‘’‚“”„…‹›€₽№™←↑→↓−"
)
# Language-tagged names and words for shaping tests. Reader review is separate.
SAMPLES = {
    "bg": "Състезание №1 — пътят ѝ",
    "ca": "La col·lecció de cotxes",
    "cs": "Příští závod",
    "da": "København – Ærø",
    "de": "Große Straße in Köln",
    "el": "Πρώτος γύρος — Αθήνα ΐ ΰ ς",
    "en": "RACE YOUR STREAM! 100 VEHICLES",
    "es": "¡Vamos! ¿Quién ganó?",
    "et": "Võidusõit Pärnus",
    "fi": "Jyväskylä",
    "fr": "« Prêt à démarrer ? » Cœur",
    "hr": "Đakovo Čakovec Šibenik",
    "hu": "Árvíztűrő tükörfúrógép",
    "it": "Velocità in città",
    "lt": "Žaidėjų sąrašas",
    "lv": "Rīga Ģimene Ķīšezers Ļ Ņ",
    "nb": "Tromsø Ålesund",
    "nl": "RACE MET JE CHAT! IJsselmeer Ĳ",
    "pl": "Łódź Gdańsk Wrocław Poznań",
    "pt": "Classificação da competição",
    "pt-BR": "São Paulo, Brasília",
    "ro": "București Iași Constanța",
    "ru": "Гонка — финиш ещё ближе",
    "sk": "Ľubomír Žilina Košice",
    "sl": "Škofja Loka Črnomelj",
    "sq": "Tiranë Korçë",
    "sv": "Örebro Växjö Åre",
    "tr": "İzmir Iğdır Şanlıurfa",
    "uk": "Україна Київ ґрунт обʼїзд",
}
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
    assert round(font["head"].fontRevision, 3) == 0.200
    cmap = font.getBestCmap()
    assert {chr(c) for c in cmap} == set(CHARS + SPACES + MARKS)
    assert len(set(cmap.values())) == len(cmap), (
        "Case and script mappings must be distinct."
    )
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


def shape(font, text, language="en"):
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    buffer.language = language
    hb.shape(font, buffer)
    assert all(info.codepoint for info in buffer.glyph_infos)
    return [
        (g.codepoint, p.x_advance, p.x_offset, p.y_offset)
        for g, p in zip(buffer.glyph_infos, buffer.glyph_positions)
    ]


def check_shaping(font):
    for language, text in SAMPLES.items():
        run = shape(font, text, language)
        assert len(run) == len(text), language
        assert run == shape(font, normalize("NFD", text), language), language
    for char in CHARS:
        if char.isalpha():
            assert shape(font, char) == shape(font, normalize("NFD", char)), char
    for lower, upper, language in [
        ("poco loco", "POCO LOCO", "en"),
        ("straße", "STRAẞE", "de"),
        ("iı", "İI", "tr"),
        ("γύρος", "ΓΎΡΟΣ", "el"),
        ("гонка", "ГОНКА", "ru"),
        ("їхати", "ЇХАТИ", "uk"),
    ]:
        assert shape(font, lower, language) != shape(font, upper, language), lower
    assert len({g[0] for g in shape(font, "Iıİi", "tr")}) == 4
    assert len({g[0] for g in shape(font, "Σσς", "el")}) == 3
    for letter in "гдийлптцш":
        assert shape(font, letter, "bg") != shape(font, letter, "ru"), letter
    # These combinations have no precomposed glyphs. Their zero-advance marks
    # must attach above and below the base using the font's GPOS anchors.
    for char, sign in [("X\u0301", 1), ("B\u0328", -1)]:
        base, mark = shape(font, char)
        assert mark[1] == 0 and -base[1] < mark[2] < 0 and sign * mark[3] > 0


def check_geometry(variable, face, weight, size):
    axes = {"wght": weight, "opsz": size}
    instance = instantiateVariableFont(variable, axes)
    hbfont = hb.Font(face)
    hbfont.set_variations(axes)
    cmap = instance.getBestCmap()
    glyf = instance["glyf"]
    check_shaping(hbfont)
    for c in SPACES + MARKS:
        glyph = cmap[ord(c)]
        assert (instance["hmtx"][glyph][0] == 0) == (c in MARKS + "\u200b")
        if c in SPACES:
            assert glyf[glyph].numberOfContours == 0
        else:
            silhouette(glyf[glyph], glyf)
    shapes = {c: silhouette(glyf[cmap[ord(c)]], glyf) for c in CHARS}
    for c, outline in shapes.items():
        upper = "ẞ" if c == "ß" else c.upper()
        if c != upper and upper in shapes:
            assert not outline.equals(shapes[upper]), (axes, c, upper)
    # Greek punctuation has canonical singleton decompositions, so glyph IDs
    # differ while both spellings must produce the same outline.
    assert shapes[";"].equals(shapes[";"]) and shapes["·"].equals(shapes["·"])
    assert not shapes["ς"].equals(shapes["σ"])
    assert shapes["a"].bounds[3] < shapes["A"].bounds[3]
    assert shapes["g"].bounds[1] < 0 < shapes["g"].bounds[3]
    assert shapes["ı"].bounds[3] < shapes["i"].bounds[3]
    check_pairs(axes, hbfont, shapes, "en")
    # Exercise substituted glyphs in the actual Bulgarian shaping context,
    # including punctuation and both cases. Some forms only exist in GSUB.
    bulgarian = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЬЮЯЍ"
    localized = {}
    for c in bulgarian + bulgarian.lower() + "0123456789.,!?":
        glyph_id = shape(hbfont, c, "bg")[0][0]
        localized[c] = silhouette(glyf[instance.getGlyphName(glyph_id)], glyf)
    check_pairs(axes, hbfont, localized, "bg")
    return {c: shapes[c].area for c in "OŁØÅΦΨΔЖЩaegłøåφψδжщ"}


def check_pairs(axes, font, shapes, language):
    chars = list(shapes)
    tree = STRtree(list(shapes.values()))
    # Position each first glyph relative to the second origin. Shape actual
    # pairs so that negative advances from GPOS are included in this proof.
    for left in chars:
        run = "".join(left + right + " " for right in chars)
        pairs = shape(font, run, language)
        assert len(pairs) == len(run)
        advances = [advance for _, advance, _, _ in pairs[::3]]
        if left == "L":
            assert advances[chars.index("T")] < advances[chars.index("I")]
        for advance in set(advances):
            adjusted = translate(shapes[left], xoff=-advance)
            for i in tree.query(adjusted, predicate="intersects"):
                assert advances[i] != advance, (axes, left, chars[i])


def main():
    if not __debug__:
        raise RuntimeError("Run checks with Python assertions enabled.")
    ttf = TTFont(FILES / "PocoLoco.ttf")
    web = TTFont(FILES / "PocoLoco.woff2")
    check_metadata(ttf)
    check_metadata(web)
    for table in ("GDEF", "GSUB", "GPOS", "fvar", "gvar", "hmtx", "HVAR", "cmap"):
        assert ttf.getTableData(table) == web.getTableData(table), table
    face = hb.Face((FILES / "PocoLoco.ttf").read_bytes())
    areas = {
        (w, s): check_geometry(ttf, face, w, s) for w, s in product(WEIGHTS, SIZES)
    }
    for size in SIZES:
        for char in areas[100, size]:
            ink = [areas[w, size][char] for w in WEIGHTS]
            assert all(a < b for a, b in pairwise(ink)), (char, size, ink)
    assert areas[900, 16]["O"] < areas[900, 96]["O"]
    cmap = ttf.getBestCmap()
    count = len(CHARS)
    print(
        f"{len(cmap)} codepoints, {len(SAMPLES)} language samples, {len(areas)} instances, {count**2:,} spacing glyph pairs plus Bulgarian substitutions per instance passed."
    )


if __name__ == "__main__":
    main()
