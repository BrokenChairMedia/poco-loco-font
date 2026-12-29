# Poco Loco

Poco Loco is the open-source display font for our racing game, [Poco Loco](https://pocoloco.app/). We started with the P, O, C and L in the game’s wordmark. Now you can set your own race titles, stream graphics and lap times with the same cut corners and forward lean.

**Development preview 0.200.** Try [the desktop font](fonts/PocoLoco.ttf) or [the web font](fonts/PocoLoco.woff2). This build has uppercase and lowercase Latin, modern Greek and Cyrillic letters. Type a name like Łukasz, Ελένη or Ольга and the font keeps the case you entered.

![Poco Loco set in the font, followed by UP TO 100 VEHICLES, POLE POSITION, SEASON 8 WORLD CHAMPION and READY. SET. GO!](specimen.png)

Compare the typeset **POCO LOCO** above with the [official Wordmark v2](https://pocoloco.app/assets/brand/poco-loco-wordmark-horizontal-v2.png). The sample shows the font in a single color with a normal word space. The official mark has its own outline, spacing and red and yellow lettering. For a game logo, use the [Press Room](https://pocoloco.app/press) artwork.

## Mixed case

![Poco Loco, Łódź, İzmir and other mixed-case examples in Latin, Greek, Russian, Ukrainian and Bulgarian](scripts.png)

The [automated checks](check.py) cover 492 Unicode code points and samples from 29 game locales. They include Greek final sigma, Ukrainian ї and ґ, Turkish i, ı, İ and I, and German ß and ẞ. Set the language of Bulgarian text to Bulgarian so your app can choose its local letterforms. On the web, use `lang="bg"`.

The two font files here cover the European scripts above. Japanese, Korean and Simplified Chinese need companion fonts. Native-reader review and broader language coverage are still open in [issue 1](https://github.com/BrokenChairMedia/poco-loco-font/issues/1).

## Try it on your computer

Download the raw [PocoLoco.ttf](fonts/PocoLoco.ttf) file. On Windows or macOS, open it and choose **Install** or **Install Font**. On Linux, copy it into `~/.local/share/fonts/` and refresh the font cache with `fc-cache -f`. Reopen your design app and select **Poco Loco**.

To try the interactive specimen without installing anything, download this repository, extract it and serve the folder locally.

```sh
python3 -m http.server 8249 --bind 127.0.0.1
```

Open [the specimen](http://127.0.0.1:8249/). Type a track name, try a light background or drag the weight slider. The page runs locally and keeps your text in your browser tab.

## Use it on the web

Put [PocoLoco.woff2](fonts/PocoLoco.woff2) in a `fonts` folder next to your stylesheet. Apply the class to a heading such as `<h1 class="race-title">POLE POSITION</h1>`.

```css
@font-face {
  font-family: "Poco Loco";
  src: url("fonts/PocoLoco.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Race fallback";
  src: local("Arial Bold");
  font-weight: 900;
  ascent-override: 85%;
  descent-override: 15%;
  line-gap-override: 0%;
}

.race-title {
  font: 900 clamp(2rem, 8vw, 8rem)/1.06 "Poco Loco", "Race fallback", sans-serif;
  font-optical-sizing: auto;
  font-synthesis: none;
  letter-spacing: 0.01em;
}
```

The fallback matches the font’s vertical metrics. Letter widths can still differ. The letters already lean forward, so keep the style normal.

| Axis | Range | Default | Try it |
| --- | --- | --- | --- |
| Weight (`wght`) | 100–900 | 400 | Set `font-weight: 900` for the heaviest titles. |
| Optical size (`opsz`) | 16–96 | 96 | Set `font-variation-settings: "opsz" 16` to see the extra space between smaller letters. |

## Building and contributing

[Build the font and check your changes](CONTRIBUTING.md) or see [what changed](CHANGELOG.md). The [development issue](https://github.com/BrokenChairMedia/poco-loco-font/issues/1) tracks language support, platform testing and release requirements. This preview can change spacing and line breaks between builds. Keep a copy of the exact font used in a finished project.

Broken Chair Media releases the font under [The Unlicense](LICENSE). The game, logos, artwork and trademarks remain separate.
