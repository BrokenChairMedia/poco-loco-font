---
name: font-development
description: Use for Poco Loco glyph design, source edits, font builds, specimen QA and releases in this repository.
---

# Develop the Poco Loco font

Keep scope and acceptance evidence on [issue 1](https://github.com/BrokenChairMedia/poco-loco-font/issues/1). Use a feature branch targeting main. Prefer Astra with high reasoning for glyph or system design when available and authorized. Use a cheaper model for mechanical regeneration and documentation. Honor the user's model choices and runtime restrictions.

1. Review the [approved horizontal Wordmark v2](https://pocoloco.app/assets/brand/poco-loco-wordmark-horizontal-v2.png) and the existing specimen. Design by hand. Preserve the mark separately from the font. Never trace artwork automatically, copy logo artwork into these public-domain sources or add italic or slant axes.
2. Follow [CONTRIBUTING.md](../../../CONTRIBUTING.md) for source ownership, environment setup, building and checks. Keep point order and contours compatible between masters. Check P, O, C and L side by side before extending the alphabet. Compare spacing, corner cuts, counters and stroke widths at small and poster sizes.
3. Review each milestone with the owner. Show foundation shapes, the Latin set, Greek and Cyrillic forms, interpolation, then independent Outline and Shadow families. Include representative native-reader proof before claiming language coverage. Preserve the four author-supplied specimen phrases, line breaks and color changes.
4. Regenerate the binaries and both specimens from source. Compare glyphs, metrics, shaping and supported characters with the previous version. For case-sensitive scripts, check distinct upper and lowercase outlines in the built fonts and inspect mixed-case web samples with the correct language tags and fallback detection. Verify the actual downloads and browser render, and record gaps honestly in the change summary.
5. [Release requirements](../../../CONTRIBUTING.md#release-review) include independent platform and reader checks. Build success alone does not qualify a public release. Keep version 1.0 pending until the issue's evidence is complete. Obtain authorization before publishing.
