"""Draw the hand-built foundation masters. No image is read by this tool."""

from pathlib import Path

from fontTools.designspaceLib import DesignSpaceDocument
from ufoLib2 import Font

from alphabets import cyrillic, greek, latin
from lowercase import cyrillic_lowercase, greek_lowercase, latin_lowercase
from marks import compose_letters, glyph_name
from symbols import rect, symbols

ROOT = Path(__file__).parent / "sources"
FAMILY = "Poco Loco"
URL = "https://github.com/BrokenChairMedia/poco-loco-font"
WEIGHTS = {
    100: "Thin",
    200: "ExtraLight",
    300: "Light",
    400: "Regular",
    500: "Medium",
    600: "SemiBold",
    700: "Bold",
    800: "ExtraBold",
    900: "Black",
}


def master(weight, size):
    font = Font()
    info = font.info
    info.familyName = FAMILY
    info.styleName = WEIGHTS[weight] + (" Small" if size == 16 else "")
    info.unitsPerEm = 1000
    info.ascender, info.descender, info.capHeight, info.xHeight = 850, -150, 700, 500
    info.versionMajor, info.versionMinor = 0, 200
    info.openTypeNameDesigner = info.openTypeNameManufacturer = "Broken Chair Media"
    info.openTypeNameDesignerURL = info.openTypeNameManufacturerURL = URL
    info.openTypeNameLicense = "Released into the public domain under The Unlicense."
    info.openTypeNameLicenseURL = "https://unlicense.org/"
    info.openTypeOS2WeightClass = weight
    info.openTypeOS2Selection = [7]
    info.openTypeOS2TypoAscender = info.openTypeOS2WinAscent = 850
    info.openTypeOS2TypoDescender, info.openTypeOS2WinDescent = -150, 150
    info.openTypeOS2TypoLineGap = info.openTypeHheaLineGap = 0
    info.openTypeHheaAscender, info.openTypeHheaDescender = 850, -150
    info.openTypeHeadCreated = "2026/12/29 00:00:00"

    # Units on a 320-high sketch grid. The small master opens apertures and
    # counters, gives thin strokes more ink, and increases the side bearings.
    scale = 700 / 320
    small = size == 16
    stem = ({100: 36, 400: 57, 900: 85} if small else {100: 31, 400: 53, 900: 94})[
        weight
    ]
    s = stem
    b = round(s * 0.78)
    gap = 31 if small else 18
    notch = round(s * 0.25)

    sketches = {}

    def put(char, width, *contours):
        sketches[char] = (width, contours)
        name = glyph_name(char) if len(char) == 1 else char
        glyph = font.newGlyph(name)
        if len(char) == 1:
            glyph.unicodes = [ord(char)]
        nose = notch if char in {"P", "B", "D", "R", "L", "Ŀ", "Ľ"} else 0
        glyph.width = round((width + gap + nose) * scale)
        pen = glyph.getPen()
        for points in contours:
            # Store counterclockwise UFO exteriors for the TrueType compiler.
            for index, (x, y) in enumerate(reversed(points)):
                point = (
                    round((x + y * 0.24 + gap / 2 + nose) * scale),
                    round(y * scale),
                )
                (pen.moveTo if index == 0 else pen.lineTo)(point)
            pen.closePath()

    def box(w, bottom=0, top=320):
        return [
            (0, bottom + 30),
            (0, top - 29),
            (22, top),
            (w - 31, top),
            (w, top - 33),
            (w, bottom + 28),
            (w - 25, bottom),
            (31, bottom),
        ]

    def hole(l, r, bottom, top):
        return [(l, bottom), (r, bottom + 4), (r, top), (l, top - 3)]

    put(".notdef", 230, box(230), hole(28, 202, 30, 290))
    put(" ", 105)
    put(
        "A",
        285,
        [
            (0, 0),
            (53, 293),
            (63, 320),
            (222, 320),
            (285, 0),
            (285 - s, 0),
            (276 - s, 54),
            (s + 8, 49),
            (s, 0),
        ],
        [
            (16 + s * 0.9, 55 + b),
            (269 - s * 0.9, 60 + b),
            (223 - s * 0.76, 325 - b),
            (59 + s * 0.76, 322 - b),
        ],
    )
    put(
        "B",
        273,
        [
            (-notch, 320),
            (235, 320),
            (265, 290),
            (265, 181),
            (245, 165),
            (273, 147),
            (273, 29),
            (245, 0),
            (0, 0),
            (0, 320 - notch),
        ],
        hole(s, 265 - s, 161 + b * 0.4, 324 - b),
        hole(s, 273 - s, b - 4, 164 - b * 0.4),
    )
    put(
        "C",
        276,
        [
            (0, 30),
            (0, 292),
            (22, 320),
            (250, 320),
            (276, 295),
            (276, 199),
            (276 - s, 179),
            (276 - s, 320 - b),
            (s, 317 - b),
            (s, b - 4),
            (276 - s, b + 1),
            (276 - s, 111),
            (276, 128),
            (276, 0),
            (30, 0),
        ],
    )
    put(
        "D",
        278,
        [
            (-notch, 320),
            (237, 320),
            (278, 278),
            (278, 44),
            (234, 0),
            (0, 0),
            (0, 320 - notch),
        ],
        hole(s, 278 - s, b - 5, 320 - b),
    )
    put(
        "E",
        242,
        [
            (0, 0),
            (0, 320),
            (242, 320),
            (242, 323 - b),
            (s, 319 - b),
            (s, 162 + b * 0.42),
            (218, 170 + b * 0.42),
            (218, 169 - b * 0.42),
            (s, 162 - b * 0.42),
            (s, b - 3),
            (242, b + 3),
            (242, 0),
        ],
    )
    put(
        "F",
        240,
        [
            (0, 0),
            (0, 320),
            (240, 320),
            (240, 323 - b),
            (s, 319 - b),
            (s, 148 + b * 0.44),
            (215, 156 + b * 0.44),
            (215, 156 - b * 0.44),
            (s, 148 - b * 0.44),
            (s, 0),
        ],
    )
    put(
        "G",
        285,
        [
            (0, 31),
            (0, 291),
            (22, 320),
            (262, 320),
            (285, 291),
            (285, 213),
            (285 - s, 205),
            (285 - s, 321 - b),
            (s, 318 - b),
            (s, b - 4),
            (285 - s, b),
            (285 - s, 177 - b * 0.77),
            (152, 171 - b * 0.77),
            (152, 171),
            (285, 179),
            (285, 0),
            (31, 0),
        ],
    )
    put(
        "H",
        280,
        [
            (0, 0),
            (0, 320),
            (s, 320),
            (s, 161 + b * 0.48),
            (280 - s, 168 + b * 0.48),
            (280 - s, 320),
            (280, 320),
            (280, 0),
            (280 - s, 0),
            (280 - s, 168 - b * 0.48),
            (s, 161 - b * 0.48),
            (s, 0),
        ],
    )
    put("I", s, [(0, 0), (0, 320), (s, 320), (s, 0)])
    put(
        "J",
        224,
        [
            (0, 25),
            (0, 106),
            (s, 124),
            (s, b - 2),
            (224 - s, b + 2),
            (224 - s, 320),
            (224, 320),
            (224, 28),
            (200, 0),
            (26, 0),
        ],
    )
    put(
        "K",
        284,
        [
            (0, 0),
            (0, 320),
            (s, 320),
            (s, 156 + s * 0.39),
            (267 - s, 320),
            (281, 320),
            (135 + s * 0.68, 173),
            (284, 0),
            (275 - s, 0),
            (111 + s * 0.29, 168 - s * 0.41),
            (s, 160 - s * 0.63),
            (s, 0),
        ],
    )
    put(
        "L",
        235,
        [
            (-notch, 320),
            (s, 320),
            (s, b - 3),
            (235 - s, b + 2),
            (235 - s, b + 25),
            (235, b + 36),
            (235, 0),
            (0, 0),
            (0, 320 - notch),
        ],
    )
    put(
        "M",
        365,
        [
            (0, 0),
            (0, 320),
            (s + 8, 320),
            (182, 189 + s * 0.24),
            (357 - s, 320),
            (365, 320),
            (365, 0),
            (365 - s * 0.9, 0),
            (365 - s * 0.9, 289 - s),
            (182, 150 - s * 0.76),
            (s * 0.9, 289 - s),
            (s * 0.9, 0),
        ],
    )
    put(
        "N",
        287,
        [
            (0, 0),
            (0, 320),
            (s, 320),
            (287 - s * 0.91, 38 + s * 1.16),
            (287 - s * 0.91, 320),
            (287, 320),
            (287, 0),
            (287 - s, 0),
            (s * 0.91, 282 - s * 1.16),
            (s * 0.91, 0),
        ],
    )
    put("O", 280, box(280), hole(s, 280 - s, b, 320 - b))
    put(
        "P",
        266,
        [
            (-notch, 320),
            (239, 320),
            (266, 293),
            (266, 137),
            (242, 116),
            (s, 107),
            (s, 0),
            (0, 0),
            (0, 320 - notch),
        ],
        [
            (s, 105 + b * 0.89),
            (266 - s, 115 + b * 0.89),
            (266 - s, 322 - b),
            (s, 320 - b),
        ],
    )
    put(
        "Q",
        280,
        [
            (0, 31),
            (0, 290),
            (22, 320),
            (251, 320),
            (280, 287),
            (280, 30),
            (254, 7),
            (290, -38),
            (290 - s, -38),
            (251 - s, 0),
            (30, 0),
        ],
        hole(s, 280 - s, b, 320 - b),
    )
    put(
        "R",
        276,
        [
            (-notch, 320),
            (241, 320),
            (268, 291),
            (268, 137),
            (228, 110),
            (276, 0),
            (280 - s, 0),
            (227 - s, 108),
            (s, 101),
            (s, 0),
            (0, 0),
            (0, 320 - notch),
        ],
        [
            (s, 101 + b * 0.92),
            (268 - s, 109 + b * 0.92),
            (268 - s, 322 - b),
            (s, 320 - b),
        ],
    )
    put(
        "S",
        263,
        [
            (0, 28),
            (0, 87),
            (s, 99),
            (s, b - 5),
            (263 - s, b),
            (263 - s, 134 - b * 0.4),
            (22, 162 - b * 0.25),
            (0, 183 - b * 0.25),
            (0, 290),
            (24, 320),
            (234, 320),
            (263, 292),
            (263, 237),
            (263 - s, 224),
            (263 - s, 325 - b),
            (s, 321 - b),
            (s, 189 + b * 0.39),
            (242, 157 + b * 0.28),
            (263, 133 + b * 0.28),
            (263, 30),
            (237, 0),
            (30, 0),
        ],
    )
    put(
        "T",
        265,
        [
            (0, 320),
            (265, 320),
            (265, 324 - b),
            (132 + s / 2, 321 - b),
            (132 + s / 2, 0),
            (132 - s / 2, 0),
            (132 - s / 2, 320 - b),
            (0, 317 - b),
        ],
    )
    put(
        "U",
        280,
        [
            (0, 30),
            (0, 320),
            (s, 320),
            (s, b - 4),
            (280 - s, b),
            (280 - s, 320),
            (280, 320),
            (280, 26),
            (255, 0),
            (30, 0),
        ],
    )
    put(
        "V",
        290,
        [
            (0, 320),
            (s, 320),
            (58 + s * 0.81, 4 + b),
            (232 - s * 0.81, 4 + b),
            (290 - s, 320),
            (290, 320),
            (196 + s * 0.2, 0),
            (94 - s * 0.2, 0),
        ],
    )
    put(
        "W",
        392,
        [
            (0, 320),
            (s * 0.88, 320),
            (48 + s * 0.78, b + 1),
            (174 - s * 0.31, 277),
            (218 + s * 0.31, 277),
            (351 - s * 0.83, b + 1),
            (392 - s * 0.88, 320),
            (392, 320),
            (345, 0),
            (319 - s * 0.78, 0),
            (196, 278 - s * 1.18),
            (73 + s * 0.78, 0),
            (47, 0),
        ],
    )
    put(
        "X",
        281,
        [
            (0, 0),
            (131 - s * 0.45, 156),
            (2, 320),
            (s + 6, 320),
            (141, 167 + s * 0.75),
            (275 - s, 320),
            (280, 320),
            (151 + s * 0.45, 161),
            (281, 0),
            (275 - s, 0),
            (140, 153 - s * 0.75),
            (s + 6, 0),
        ],
    )
    put(
        "Y",
        283,
        [
            (0, 320),
            (s + 6, 320),
            (141, 160 + s * 0.34),
            (277 - s, 320),
            (283, 320),
            (141 + s / 2, 127 - s * 0.37),
            (141 + s / 2, 0),
            (141 - s / 2, 0),
            (141 - s / 2, 127 - s * 0.37),
        ],
    )
    put(
        "Z",
        261,
        [
            (0, 320),
            (261, 320),
            (261, 310 - b * 0.74),
            (s + 5, b - 3),
            (261, b + 3),
            (261, 0),
            (0, 0),
            (0, 10 + b * 0.74),
            (254 - s, 325 - b),
            (0, 319 - b),
        ],
    )
    punctuation(put, box, hole, s, b)
    latin(put, box, hole, sketches, s, b)
    greek(put, box, hole, s, b)
    cyrillic(put, box, hole, sketches, s, b)
    symbols(put, box, hole, sketches, s, b)
    latin_lowercase(put, box, hole, sketches, s, b)
    greek_lowercase(put, box, hole, sketches, s, b)
    cyrillic_lowercase(put, box, hole, sketches, s, b)
    compose_letters(font, put, sketches, s, scale, gap)
    font.glyphOrder = list(font.keys())

    def with_accents(letters):
        bases = {glyph_name(letter) for letter in letters}
        return " ".join(
            glyph.name
            for glyph in font
            if (glyph.components[0].baseGlyph if glyph.components else glyph.name)
            in bases
        )

    font.features.text = f"""languagesystem DFLT dflt;
languagesystem latn dflt;
languagesystem grek dflt;
languagesystem cyrl dflt;
languagesystem cyrl BGR;
feature locl {{
    script cyrl;
    language BGR;
    sub uni0433 by uni0433.loclBGR;
    sub uni0434 by g;
    sub uni0438 by u;
    sub uni0439 by ubreve;
    sub uni043B by uni043B.loclBGR;
    sub uni043F by n;
    sub uni0442 by m;
    sub uni0446 by uni0446.loclBGR;
    sub uni0448 by uni0448.loclBGR;
}} locl;
@A = [{with_accents("AΑА")}];
@TVWY = [{with_accents("TVWYΤΥТ")}];
feature kern {{
    pos @TVWY @A -40;
    pos @A @TVWY -36;
    pos @TVWY [period comma] -48;
    pos L @TVWY -52;
    pos [F P] [@A period comma] -30;
}} kern;
"""
    return font


def punctuation(put, box, hole, s, b):
    put("0", 263, box(263), hole(s, 263 - s, b, 320 - b))
    put(
        "1",
        s + 75,
        [
            (0, 290),
            (69, 320),
            (75 + s, 320),
            (75 + s, 0),
            (75, 0),
            (75, 317 - b),
            (0, 278 - b),
        ],
    )
    put(
        "2",
        255,
        [
            (0, 288),
            (24, 320),
            (228, 320),
            (255, 292),
            (255, 164),
            (232, 144),
            (s, 117 - b * 0.35),
            (s, b - 4),
            (255, b + 3),
            (255, 0),
            (0, 0),
            (0, 132 + b * 0.31),
            (25, 152 + b * 0.31),
            (255 - s, 179 + b * 0.31),
            (255 - s, 323 - b),
            (s, 320 - b),
            (s, 215),
            (0, 203),
        ],
    )
    put(
        "3",
        247,
        [
            (0, 320),
            (216, 320),
            (247, 292),
            (247, 180),
            (225, 162),
            (247, 144),
            (247, 26),
            (221, 0),
            (0, 0),
            (0, b),
            (247 - s, b + 4),
            (247 - s, 166 - b * 0.4),
            (55, 159 - b * 0.4),
            (55, 159 + b * 0.4),
            (247 - s, 166 + b * 0.4),
            (247 - s, 323 - b),
            (0, 319 - b),
        ],
    )
    put(
        "4",
        275,
        [
            (0, 84),
            (0, 111),
            (115, 320),
            (117 + s, 320),
            (s * 1.11, 93 + b),
            (245 - s, 93 + b),
            (245 - s, 228),
            (245, 228),
            (245, 94 + b),
            (275, 96 + b),
            (275, 89),
            (245, 88),
            (245, 0),
            (245 - s, 0),
            (245 - s, 87),
        ],
    )
    put(
        "5",
        253,
        [
            (0, 320),
            (253, 320),
            (253, 320 - b),
            (s, 320 - b),
            (s, 155 + b * 0.63),
            (225, 165 + b * 0.63),
            (253, 138 + b * 0.63),
            (253, 30),
            (229, 0),
            (0, 0),
            (0, b),
            (253 - s, b + 4),
            (253 - s, 163 - b * 0.32),
            (0, 155 - b * 0.32),
        ],
    )
    put(
        "6",
        260,
        [
            (0, 28),
            (0, 290),
            (22, 320),
            (250, 320),
            (250, 324 - b),
            (s, 318 - b),
            (s, 178 + b * 0.36),
            (230, 184 + b * 0.36),
            (260, 155 + b * 0.36),
            (260, 27),
            (234, 0),
            (28, 0),
        ],
        hole(s, 260 - s, b - 4, 183 - b * 0.53),
    )
    put(
        "7",
        254,
        [
            (0, 320),
            (254, 320),
            (254, 318 - b * 0.85),
            (144, 0),
            (135 - s, 0),
            (250 - s, 325 - b),
            (0, 318 - b),
        ],
    )
    put(
        "8",
        264,
        [
            (0, 29),
            (0, 143),
            (25, 164),
            (3, 184),
            (3, 293),
            (27, 320),
            (234, 320),
            (260, 294),
            (260, 188),
            (238, 165),
            (264, 143),
            (264, 24),
            (235, 0),
            (30, 0),
        ],
        hole(s, 264 - s, b - 4, 165 - b * 0.4),
        hole(s, 264 - s, 163 + b * 0.4, 324 - b),
    )
    put(
        "9",
        260,
        [
            (0, 163 - b * 0.36),
            (0, 293),
            (22, 320),
            (235, 320),
            (260, 292),
            (260, 28),
            (233, 0),
            (10, 0),
            (10, b - 4),
            (260 - s, b + 2),
            (260 - s, 142 - b * 0.36),
            (27, 136 - b * 0.36),
        ],
        hole(s, 260 - s, 137 + b * 0.53, 320 - b),
    )
    dot = max(s, 29)

    put(".", dot, rect(0, 0, dot, dot * 0.8))
    put(
        ",",
        dot,
        [
            (0, 0),
            (0, dot * 0.8),
            (dot, dot * 0.8),
            (dot, -10),
            (dot * 0.48, -52),
            (4, -52),
            (dot * 0.36, 0),
        ],
    )
    put(":", dot, rect(0, 0, dot, dot * 0.8), rect(0, 164, dot, dot * 0.8))
    put(
        "!",
        dot,
        rect(0, 0, dot, dot * 0.8),
        [
            (dot * 0.12, dot * 0.8 + 23),
            (0, 320),
            (dot, 320),
            (dot * 0.88, dot * 0.8 + 34),
        ],
    )
    left = (246 - dot) / 2
    put(
        "?",
        246,
        rect(left, 0, dot, dot * 0.8),
        [
            (0, 223),
            (0, 292),
            (22, 320),
            (218, 320),
            (246, 291),
            (246, 176),
            (221, 153),
            (123 + s / 2, 135),
            (123 + s / 2, dot * 0.8 + 31),
            (123 - s / 2, dot * 0.8 + 22),
            (123 - s / 2, 148 + b * 0.62),
            (246 - s, 171 + b * 0.62),
            (246 - s, 322 - b),
            (s, 320 - b),
            (s, 235),
        ],
    )
    put("-", 159, rect(0, 150 - b * 0.4, 159, b * 0.8))
    put(
        "+",
        222,
        [
            (0, 154 - b * 0.4),
            (0, 154 + b * 0.4),
            (111 - b * 0.4, 154 + b * 0.4),
            (111 - b * 0.4, 265),
            (111 + b * 0.4, 265),
            (111 + b * 0.4, 154 + b * 0.4),
            (222, 154 + b * 0.4),
            (222, 154 - b * 0.4),
            (111 + b * 0.4, 154 - b * 0.4),
            (111 + b * 0.4, 42),
            (111 - b * 0.4, 42),
            (111 - b * 0.4, 154 - b * 0.4),
        ],
    )
    put("/", 175, [(0, -18), (147 - s * 0.64, 337), (175, 337), (29 + s * 0.64, -18)])


def draw():
    ROOT.mkdir(exist_ok=True)
    doc = DesignSpaceDocument()
    doc.addAxisDescriptor(
        tag="wght", name="Weight", minimum=100, maximum=900, default=400
    )
    doc.addAxisDescriptor(
        tag="opsz", name="Optical size", minimum=16, maximum=96, default=96
    )
    for size in (96, 16):
        for weight in (400, 100, 900):
            font = master(weight, size)
            name = f"PocoLoco-{weight}-{size}"
            path = ROOT / (name + ".ufo")
            font.save(path, overwrite=True)
            doc.addSourceDescriptor(
                name=name,
                path=str(path.absolute()),
                familyName=FAMILY,
                styleName=font.info.styleName,
                location={"Weight": weight, "Optical size": size},
            )
    for weight, style in WEIGHTS.items():
        doc.addInstanceDescriptor(
            familyName=FAMILY,
            styleName=style,
            location={"Weight": weight, "Optical size": 96},
        )
    doc.write(ROOT / "PocoLoco.designspace")


if __name__ == "__main__":
    draw()
