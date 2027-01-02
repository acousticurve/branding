# AcoustiCurve branding

The logo, colours and fonts of AcoustiCurve, an app that finds the fan speeds that make a PC hum.

**The logo is C, Peak.** It was chosen from three directions, side by side in
[directions/overview.png](directions/overview.png):

| | Idea | Sheet |
| --- | --- | --- |
| A Strip | Five speeds from slow to fast. The one that hums is amber and striped, as in the app. | [strip](directions/strip/sheet.png) |
| B Step | A fan curve that steps up, past the hum. | [step](directions/step/sheet.png) |
| C Peak | The narrow peak of a hum in a frequency spectrum, with a line through it. It also looks like an A. | [peak](directions/peak/sheet.png) |

The app shows results as strips, so a strip as the logo could be mistaken for a result. C looks like the first letter of
the name and is still readable in one colour and at 16 pixels. The finished set in [final/](final/) is made from C.

## Files

| For | File |
| --- | --- |
| The program and its window | `final/acousticurve.ico`, 16 to 256 pixels |
| Avatar on GitHub | `final/github-avatar-500.png` |
| Social preview of a repository | `final/social-preview-1280x640.png` |
| Documents and web pages | `final/svg/logo-light.svg` on light, `logo-dark.svg` on dark |
| Print in one colour, engraving | `final/svg/symbol-black.svg` or `symbol-white.svg` |
| Where SVG isn't supported | `final/png/light/` and `final/png/dark/` |

## Use another direction

With [uv](https://docs.astral.sh/uv/) installed, one command replaces everything in `final/`:

```sh
uv run build.py set strip   # or step, or peak
```

To change a drawing, edit its SVG in `directions/`, then draw the sheets again with `uv run build.py sheets`. Each
direction has its own drawings for 16, 20 and 24 pixels, because the large one is blurry at those sizes.

## Colours

These are the same colours as in the app. Amber is only used for hums and warnings.

| | On light | On dark |
| --- | --- | --- |
| Teal | `#008A9E` | `#2FA3B5` |
| Amber | `#C47A00` | `#D08614` |
| Text | `#132024` | `#EDF2F3` |
| Page | `#F5F8F8` | `#12181A` |

The program icon always uses the light colours, because Windows shows the same icon on light and dark backgrounds. On
the taskbar in the sheets, teal has a contrast of at least 3.1 and amber of at least 2.9.

## Fonts

The name is set in Selawik Semibold and converted to outlines, so you don't need the font to display the logo. Selawik
is Microsoft's open-source alternative to Segoe UI, which the app uses. It is in [fonts/](fonts/) with its licence, the
[SIL Open Font License 1.1](fonts/LICENSE.txt), which allows this use.

In the app, text is Segoe UI Variable, or Segoe UI on Windows 10. In pictures made outside Windows, use Selawik.

Write the name as AcoustiCurve: one word, with a capital A and a capital C.

## Space and size

- Leave a quarter of the symbol's height as clear space on every side.
- The symbol is at least 16 pixels high. Below 32 pixels, use the PNG or ICO made for that size, not the SVG scaled
  down.
- The logo with the name is at least 120 pixels wide. If there is less space, use the symbol alone.

## What not to do

- Do not change the colours, or swap teal and amber.
- Do not add a gradient, a shadow, an outline or a glow.
- Do not stretch, tilt or animate it.
- Do not set the name in another font, or put it below the symbol.
- Do not put the coloured logo on a photo or on a strong colour. Use the black or white one there.
- Do not add a fan or sound waves.

## Licence

The logo, which is everything in `final/` and `directions/`, is licensed under
[CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). The full text is in [LICENSE](LICENSE).

- You may use and share it, also commercially, if you give credit: "AcoustiCurve logo, AcoustiCurve contributors,
  CC BY-ND 4.0", with links to this repository and the licence.
- You may change its size or file format, but not share a changed version.

The fonts in `fonts/` have [their own licence](fonts/LICENSE.txt).

## Open questions

- Nobody has checked whether the name or a similar logo is in use elsewhere, or is a trademark.
