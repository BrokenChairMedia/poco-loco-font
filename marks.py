"""Accent shapes, case-sensitive mappings and OpenType attachment points."""

from unicodedata import normalize

from fontTools.agl import UV2AGL
from ufoLib2.objects import Anchor

from alphabets import mirror, shift
from symbols import rect

# Common constructions keep their own glyph IDs and Unicode mappings.
COPIES = {
    **dict(zip("ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ", "ABEZHIKMNOPTYX")),
    **dict(zip("νορ", "vop")),
    **dict(zip("АВЕКМНОРСТХІГПФ", "ABEKMHOPCTXIΓΠΦ")),
    **dict(zip("аекорсухі", "aeκopcyxi")),
    "Ð": "Đ",
    "ʼ": "’",
    "‐": "-",
    "‑": "-",
    "−": "-",
    "·": "·",
    ";": ";",
}
LATIN = "".join(map(chr, range(0xC0, 0x180))) + "ȘșȚțẞ"
GREEK = "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩΆΈΉΊΌΎΏΪΫςΐΰ"
CYRILLIC = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯЄІЇҐЍ"
BOTTOM = "\u0326\u0327\u0328"


def glyph_name(char):
    return UV2AGL.get(ord(char), f"uni{ord(char):04X}")


def accents(s):
    t = round(14 + s * 0.27)
    dot = round(21 + s * 0.28)
    acute = [(-38, 0), (7 - t * 0.59, 52), (39, 52), (t * 0.46, 0)]
    caron = [
        (-72, 51),
        (-71 + t, 51),
        (-1, 37 - t * 0.52),
        (69 - t, 51),
        (72, 51),
        (19, 0),
        (-19, 0),
    ]
    dots = [rect(-58, 2, dot, dot), rect(58 - dot, 2, dot, dot)]
    return {
        "\u0300": [mirror(acute, 0)],
        "\u0301": [acute],
        "\u0302": [[(-x, 51 - y) for x, y in caron]],
        "\u0303": [
            [
                (-76, 0),
                (-76, t * 0.83),
                (-27, 52),
                (25, t * 0.83),
                (76, 52),
                (76, 52 - t * 0.83),
                (25, 0),
                (-27, 52 - t * 0.83),
            ]
        ],
        "\u0304": [rect(-64, 8, 128, t)],
        "\u0306": [
            [
                (-72, 51),
                (-72 + t, 51),
                (-20, 17 + t * 0.32),
                (20, 17 + t * 0.32),
                (72 - t, 51),
                (72, 51),
                (49, 0),
                (-49, 0),
            ]
        ],
        "\u0307": [rect(-dot * 0.5, 2, dot, dot)],
        "\u0308": dots,
        "\u030a": [
            [
                (-36, 10),
                (-36, 42),
                (-25, 53),
                (25, 53),
                (36, 42),
                (36, 10),
                (25, 0),
                (-25, 0),
            ],
            rect(-16, 14, 32, 25)[::-1],
        ],
        "\u030b": [shift(acute, -35), shift(acute, 35)],
        "\u030c": [caron],
        "\u0326": [[(-27, 0), (22, -1), (15, -27), (-19, -56), (-39, -56), (-20, -23)]],
        "\u0327": [
            [
                (-22, 0),
                (12, 0),
                (8, -10),
                (26, -11),
                (26, -42),
                (13, -55),
                (-36, -55),
                (-36, -38),
                (-8, -36),
                (-8, -27),
                (-29, -26),
            ]
        ],
        "\u0328": [
            [
                (-13, 0),
                (23, 0),
                (-6, -28),
                (-6, -36),
                (30, -35),
                (30, -54),
                (-26, -55),
                (-40, -39),
            ]
        ],
        "\u0344": [
            shift(dots[0], -21),
            shift(dots[1], 21),
            [(x * 0.65, y) for x, y in acute],
        ],
    }


def compose_letters(font, put, sketches, s, scale, gap):
    put("\u200b", -gap)
    for char, base in COPIES.items():
        width, contours = sketches[base]
        extra = round(s * 0.25) if base in "PB" else 0
        put(char, width + extra, *(shift(contour, extra) for contour in contours))
    put("Ľ", 235, *sketches["L"][1], shift(sketches["’"][1][0], 136))
    offset = sketches["’"][0] + 20
    put("ŉ", offset + 232, sketches["’"][1][0], shift(sketches["n"][1][0], offset - 2))
    marks = accents(s)
    put(
        "ģ", 232, *sketches["g"][1], [(116 - x, 243 - y) for x, y in marks["\u0326"][0]]
    )
    by_char = {chr(g.unicode): g for g in font if g.unicode is not None}
    for char, contours in marks.items():
        put(char, -gap, *contours)
        glyph = font[glyph_name(char)]
        location = "bottom" if char in BOTTOM else "top"
        glyph.appendAnchor(Anchor(round(gap / 2 * scale), 0, name="_" + location))
        by_char[char] = glyph

    # Store base anchors in the slanted coordinate system. Narrow capitals such
    # as I get extra side bearings only when the accent needs them.
    for char, glyph in by_char.items():
        if not char.isalpha():
            continue
        width = sketches[char][0]
        nose = round(s * 0.25) if char in "PBDRL" else 0
        center = gap / 2 + nose + width / 2
        outline = sketches[char][1]
        top = max(y for contour in outline for x, y in contour)
        bottom = min(y for contour in outline for x, y in contour)
        for location, baseline in (("top", top + 14), ("bottom", bottom - 10)):
            x = center
            if location == "top" and char in "lι":
                x -= 22
            if location == "top" and char == "ȷ":
                x += 30
            if location == "bottom" and char in "AEUaeu":
                x = gap / 2 + width - max(s * 0.45, 24)
            glyph.appendAnchor(
                Anchor(
                    round((x + baseline * 0.24) * scale),
                    round(baseline * scale),
                    name=location,
                )
            )

    def compose(char, base, mark):
        source = by_char[base]
        accent = by_char[mark]
        position = next(
            a for a in source.anchors if "_" + a.name == accent.anchors[0].name
        )
        width = sketches[base][0]
        center = (position.x - 0.24 * position.y) / scale - gap / 2
        extents = [x for contour in marks[mark] for x, y in contour]
        left = round(max(0, -min(extents) - center) * scale)
        right = round(max(0, max(extents) + center - width) * scale)
        glyph = font.newGlyph(glyph_name(char))
        pen = glyph.getPen()
        pen.addComponent(source.name, (1, 0, 0, 1, left, 0))
        pen.addComponent(
            accent.name,
            (1, 0, 0, 1, left + position.x - accent.anchors[0].x, position.y),
        )
        glyph.width = source.width + left + right
        glyph.unicodes = [ord(char)]
        return glyph

    letters = LATIN + GREEK + GREEK.lower() + CYRILLIC + CYRILLIC.lower()
    for char in dict.fromkeys(letters):
        if char in by_char:
            continue
        base, *accents_above = normalize("NFD", char)
        mark = "\u0344" if accents_above == ["\u0308", "\u0301"] else accents_above[0]
        # Latvian uses a comma despite Unicode names referring to a cedilla.
        if char in "ĢĶĻŅŖķļņŗ":
            mark = "\u0326"
        # Suppress the intrinsic dot on i, Ukrainian і and j before adding
        # a top accent. Keep the dot on Lithuanian į with ogonek below.
        if mark not in BOTTOM:
            base = {"i": "ı", "і": "ı", "j": "ȷ"}.get(base, base)
        by_char[char] = compose(char, base, mark)
