# Contributing to Poco Loco

We keep the design decisions and review samples together in [issue 1](https://github.com/BrokenChairMedia/poco-loco-font/issues/1). If two letters look wrong together, include the exact text, font version, weight, optical size and a screenshot. That’s often enough to tell whether a letter needs a different shape or a little more room.

## Source and build

Use Python 3.10 in a fresh environment. From the repository root, run the following commands in a POSIX shell.

```sh
python3.10 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python draw.py
python build.py
python check.py
python -m http.server 8249 --bind 127.0.0.1
```

Open [the local specimen](http://127.0.0.1:8249/). A fallback font can hide a missing build. Confirm that the browser actually loaded PocoLoco.woff2.

Edit the foundation in [draw.py](draw.py), the additional capitals in [alphabets.py](alphabets.py) and the lowercase in [lowercase.py](lowercase.py). [marks.py](marks.py) handles accents, attachment points and character mappings. [symbols.py](symbols.py) draws punctuation and signs. Running `python draw.py` regenerates the UFO sources and designspace under `sources/`. Direct edits there will be overwritten. [build.py](build.py) compiles the installable and web fonts. Keep tool versions pinned. Compare files after a second clean build and report any differences.

## Visual review

- Compare P, O, C and L with the [official wordmark](https://pocoloco.app/assets/brand/poco-loco-wordmark-horizontal-v2.png). Keep that artwork outside this repository.
- Read a race title, player name, lap count and time at 16, 20 and 96 pixels. Check the extremes and middle of both axes. Inspect tight pairs such as AV and LT, the open side of C and the distinction between O and zero.
- Try both background colors, a narrow window and 200% zoom. Include before-and-after samples with the actual browser and operating system.
- To refresh `specimen.png`, open the local page in Chromium at 1440 × 1000, device scale 1, with the default controls. Wait for the web font to load. Capture `#specimen` for `specimen.png` and `#scripts` for `scripts.png`. Keep the line breaks and emphasis in the four race phrases intact.
- Check mixed case, including accents in composed and decomposed text, Greek σ and ς, Turkish İ and ı, and Bulgarian substitutions with `lang="bg"`. [check.py](check.py) lists the expected characters and language samples. Compare the rendered glyphs as well as their Unicode mappings.

## Pull requests

Branch from `main` and reference [issue 1](https://github.com/BrokenChairMedia/poco-loco-font/issues/1). Include the build results, changed source and output files, visual proof and a [changelog](CHANGELOG.md) entry for changes to letters, spacing, shaping or compatibility. Keep private details out of font metadata.

Use `git commit --signoff`. By signing off, you certify that you made the contribution or have the right to submit it and agree to its public distribution under [The Unlicense](LICENSE). Only contribute material you can share on those terms.

## Release review

Use semantic versions and mark development builds clearly. Before publishing, verify a clean build, FontBakery checks, coverage, shaping, interpolation, metadata and reproducible checksums. Compare the downloadable files with the matching tag. A release archive needs editable sources, versioned binaries, a PDF specimen, checksums and build instructions.

The full 1.0 milestone also requires the remaining script and style coverage, native-reader reviews, installation on Windows, macOS and Linux, browser and application checks and the public specimen described in [issue 1](https://github.com/BrokenChairMedia/poco-loco-font/issues/1). Record what was actually tested and which items still need review.
