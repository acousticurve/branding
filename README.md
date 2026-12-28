# AcoustiCurve branding

The logo, colours and type of AcoustiCurve, an app that finds the speeds at which PC fans hum.

**The logo is not chosen yet.** There are three directions, side by side in
[directions/overview.png](directions/overview.png):

| | Idea | Sheet |
| --- | --- | --- |
| A Strip | Five speeds from slow to fast. The one that hums is amber and striped, as in the app. | [strip](directions/strip/sheet.png) |
| B Step | A fan curve that steps up, past the hum. | [step](directions/step/sheet.png) |
| C Peak | The narrow peak that a hum makes in a picture of the sound, with a line that cuts it. It is also an A. | [peak](directions/peak/sheet.png) |

C is the recommendation. The app shows real results as strips, so a strip as the logo could be taken for one, while C is
the first letter of the name and can still be read in one colour and at 16 pixels. The finished set in [final/](final/) is made from C.

## Files

| For | File |
| --- | --- |
| The program and its window | `final/acousticurve.ico`, 16 to 256 pixels |
| Avatar on GitHub | `final/github-avatar-500.png` |
| Social preview of a repository | `final/social-preview-1280x640.png` |
| Documents and web pages | `final/svg/logo-light.svg` on light, `logo-dark.svg` on dark |
| Print in one colour, engraving | `final/svg/symbol-black.svg` or `symbol-white.svg` |
| Where SVG does not work | `final/png/light/` and `final/png/dark/` |

## Use another direction

With [uv](https://docs.astral.sh/uv/) installed, one command replaces everything in `final/`:

```sh
uv run build.py set strip   # or step, or peak
```

To change a drawing, edit its SVG in `directions/`, then draw the sheets again with `uv run build.py sheets`. Each
direction has its own drawings for 16, 20 and 24 pixels, because the large one gets blurred there.

## Colours

They are the app's own. Amber means a hum, or a warning, and is used for nothing else.

| | On light | On dark |
| --- | --- | --- |
| Teal | `#008A9E` | `#2FA3B5` |
| Amber | `#C47A00` | `#D08614` |
| Text | `#132024` | `#EDF2F3` |
| Page | `#F5F8F8` | `#12181A` |

The program's icon has the colours for light everywhere, since Windows shows the same icon on light and dark. On the
taskbar in the sheets, teal has a contrast of at least 3.1 and amber of at least 2.9.

## Type

The name is set in Selawik Semibold and turned into outlines, so nobody needs the font to see the logo. Selawik is
Microsoft's open stand-in for Segoe UI, which the app uses. It is in [fonts/](fonts/) with its licence, the
[SIL Open Font License 1.1](fonts/LICENSE.txt), which allows this use.

In the app, text is Segoe UI Variable, or Segoe UI on Windows 10. In pictures made outside Windows, use Selawik.

Write the name as AcoustiCurve: one word, with a capital A and a capital C.

## Space and size

- Keep a quarter of the symbol's height free on every side.
- The symbol is at least 16 pixels high. Below 32 pixels, use the PNG or ICO made for that size, not the SVG scaled down.
- The logo with the name is at least 120 pixels wide. Where there is less room, use the symbol alone.

## What not to do

- Do not change the colours, or swap teal and amber.
- Do not add a gradient, a shadow, an outline or a glow.
- Do not stretch, tilt or animate it.
- Do not set the name in another font, or put it below the symbol.
- Do not put the coloured logo on a photo or on a strong colour. Use the black or white one there.
- Do not add a fan or sound waves.

## Not settled

- Nobody has checked whether the name or a similar logo is in use elsewhere, or is a trademark.
- There is no licence for the logo yet. Until there is, it may not be reused.
