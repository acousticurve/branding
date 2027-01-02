# /// script
# requires-python = "==3.13.*"
# dependencies = ["fonttools", "pillow", "resvg-py", "uharfbuzz"]
# ///
"""Draw everything that is made from the symbols in directions/.

uv run build.py sheets       all directions: vector files, a sheet each, the overview
uv run build.py set peak     one direction: the finished set, in final/
"""

import io
import shutil
import sys
from pathlib import Path

import resvg_py
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
DIRECTIONS = {"strip": "A  Strip", "step": "B  Step", "peak": "C  Peak"}
NAME = "AcoustiCurve"
SEMIBOLD, REGULAR = HERE / "fonts/selawksb.ttf", HERE / "fonts/selawk.ttf"

# The app's own colours: docs/superpowers/specs/2026-12-28-ui-design.md, section 5.
TEAL, AMBER = "#008A9E", "#C47A00"  # as written in the source files
LIGHT = {"teal": TEAL, "amber": AMBER, "ink": "#132024", "page": "#F5F8F8"}
DARK = {"teal": "#2FA3B5", "amber": "#D08614", "ink": "#EDF2F3", "page": "#12181A"}
BLACK = {"teal": "#132024", "amber": "#132024", "ink": "#132024", "page": "#FFFFFF"}
WHITE = {"teal": "#FFFFFF", "amber": "#FFFFFF", "ink": "#FFFFFF", "page": "#12181A"}
COLOURINGS = {"light": LIGHT, "dark": DARK, "black": BLACK, "white": WHITE}

ICON_SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)
CAP_HEIGHT, GAP = 124, 52  # of the name, beside a symbol 256 high


def source(direction: str, size: int = 256) -> str:
    """The drawing made for this size, or else the large one."""
    folder = HERE / "directions" / direction
    small = folder / f"symbol-{size}.svg"
    path = small if small.exists() else folder / "symbol.svg"
    return path.read_text(encoding="utf-8")


def coloured(svg: str, colours: dict[str, str]) -> str:
    return svg.replace(TEAL, colours["teal"]).replace(AMBER, colours["amber"])


def inside(svg: str) -> str:
    """Without the svg element around it and its title."""
    return svg[svg.index("</title>") + 8 : svg.rindex("</svg>")].strip("\n")


def draw(svg: str, width: int) -> Image.Image:
    png = resvg_py.svg_to_bytes(svg_string=svg, width=width)
    return Image.open(io.BytesIO(bytes(png))).convert("RGBA")


def symbol(direction: str, size: int, colours: dict[str, str]) -> Image.Image:
    return draw(coloured(source(direction, size), colours), size)


def name_outline(cap_height: float) -> tuple[str, float]:
    """The name as one path standing on y = 0, and its width."""
    font = TTFont(SEMIBOLD)
    scale = cap_height / font["OS/2"].sCapHeight
    shaper = hb.Font(hb.Face(SEMIBOLD.read_bytes()))
    text = hb.Buffer()
    text.add_str(NAME)
    text.guess_segment_properties()
    hb.shape(shaper, text)
    glyphs, order = font.getGlyphSet(), font.getGlyphOrder()
    pen, x = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")), 0.0
    for info, position in zip(text.glyph_infos, text.glyph_positions, strict=True):
        move = (scale, 0, 0, -scale, x + position.x_offset * scale, 0)
        glyphs[order[info.codepoint]].draw(TransformPen(pen, move))
        x += position.x_advance * scale
    return pen.getCommands(), x


def horizontal(direction: str, colours: dict[str, str]) -> str:
    path, width = name_outline(CAP_HEIGHT)
    baseline = 128 + CAP_HEIGHT / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {256 + GAP + width:.0f} 256">
  <title>{NAME}</title>
{inside(coloured(source(direction), colours))}
  <path fill="{colours["ink"]}" transform="translate({256 + GAP} {baseline:.0f})" d="{path}"/>
</svg>
"""


def write_vectors(direction: str, folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for name, colours in COLOURINGS.items():
        svg = coloured(source(direction), colours)
        (folder / f"symbol-{name}.svg").write_text(svg, encoding="utf-8")
        svg = horizontal(direction, colours)
        (folder / f"logo-{name}.svg").write_text(svg, encoding="utf-8")


# The sheets


def words(size: int, font: Path = REGULAR) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(font, size)


def put(sheet: Image.Image, picture: Image.Image, x: int, y: int) -> None:
    sheet.alpha_composite(picture, (x, y))


def logo(direction: str, colours: dict[str, str], width: int) -> Image.Image:
    return draw(horizontal(direction, colours), width)


def enlarged(picture: Image.Image, times: int) -> Image.Image:
    return picture.resize([side * times for side in picture.size], Image.Resampling.NEAREST)


def title_bar(direction: str, colours: dict[str, str], width: int) -> Image.Image:
    bar = Image.new("RGBA", (width, 32), colours["page"])
    pen = ImageDraw.Draw(bar)
    put(bar, symbol(direction, 16, colours), 10, 8)
    pen.text((34, 16), NAME, colours["ink"], words(12), anchor="lm")
    for i, right in enumerate((112, 68, 24)):
        x, box = width - right, colours["ink"]
        if i == 0:
            pen.line((x - 5, 16, x + 5, 16), box)
        elif i == 1:
            pen.rectangle((x - 5, 11, x + 5, 21), outline=box)
        else:
            pen.line((x - 5, 11, x + 5, 21), box)
            pen.line((x - 5, 21, x + 5, 11), box)
    return bar


def taskbar(direction: str, dark: bool, icon: int, width: int) -> Image.Image:
    """Grey blocks stand for other programs."""
    ground, block = ("#1C2022", "#50585C") if dark else ("#E9EEF1", "#A9B4B9")
    colours = DARK if dark else LIGHT
    bar = Image.new("RGBA", (width, 48), ground)
    pen = ImageDraw.Draw(bar)
    step = icon + 24
    x = (width - 5 * step + 24) // 2
    for i in range(5):
        left, top = x + i * step, (48 - icon) // 2
        if i == 2:
            lit = "#2D3336" if dark else "#F7FAFB"
            pen.rounded_rectangle((left - 9, 4, left + icon + 8, 43), 5, lit)
            # The program's own icon is the same on light and dark.
            put(bar, symbol(direction, icon, LIGHT), left, top)
            middle = left + icon // 2
            pen.rounded_rectangle((middle - 8, 43, middle + 7, 45), 1, colours["teal"])
        else:
            pen.rounded_rectangle((left, top, left + icon - 1, top + icon - 1), 4, block)
    return bar


def sheet(direction: str) -> Image.Image:
    width, half = 1600, 800
    page = Image.new("RGBA", (width, 1240), LIGHT["page"])
    pen = ImageDraw.Draw(page)
    pen.rectangle((half, 0, width, 1240), DARK["page"])
    for x, colours, one, dark in ((0, LIGHT, BLACK, False), (half, DARK, WHITE, True)):
        ink = colours["ink"]
        small = words(14)
        pen.text((x + 48, 40), DIRECTIONS[direction], ink, words(24, SEMIBOLD))
        put(page, symbol(direction, 256, colours), x + 48, 96)
        put(page, logo(direction, colours, 400), x + 352, 130)
        put(page, logo(direction, one, 400), x + 352, 244)
        pen.text((x + 48, 384), "256, and 48, 32, 24, 20, 16 pixels", ink, small)
        at = x + 48
        for size in (48, 32, 24, 20, 16):
            put(page, symbol(direction, size, colours), at, 424 + 48 - size)
            at += size + 32
        for size in (48, 32, 24, 20, 16):
            put(page, symbol(direction, size, one), at, 424 + 48 - size)
            at += size + 32
        pen.text((x + 48, 508), "16, 20 and 24 pixels, enlarged 10 times", ink, small)
        at = x + 48
        for size in (16, 20, 24):
            put(page, enlarged(symbol(direction, size, colours), 10), at, 540)
            at += size * 10 + 24
        pen.text((x + 48, 812), "Title bar, 16 pixels", ink, small)
        put(page, title_bar(direction, colours, 704), x + 48, 840)
        pen.rectangle((x + 47, 839, x + 752, 872), outline="#7A8A90")
        pen.text((x + 48, 904), "Taskbar, 24 pixels and 16 pixels", ink, small)
        put(page, taskbar(direction, dark, 24, 704), x + 48, 932)
        put(page, taskbar(direction, dark, 16, 704), x + 48, 996)
        pen.text((x + 48, 1076), "Taskbar, 16 pixels, enlarged 3 times", ink, small)
        near = taskbar(direction, dark, 16, 704).crop((235, 0, 469, 34 + 14))
        put(page, enlarged(near, 3).crop((0, 24, 702, 120)), x + 48, 1104)
    return page


def overview() -> Image.Image:
    """The three side by side, on light above and on dark below."""
    column, width = 560, 560 * len(DIRECTIONS)
    page = Image.new("RGBA", (width, 1120), LIGHT["page"])
    pen = ImageDraw.Draw(page)
    pen.rectangle((0, 560, width, 1120), DARK["page"])
    for i, direction in enumerate(DIRECTIONS):
        for y, colours, one in ((0, LIGHT, BLACK), (560, DARK, WHITE)):
            x, ink = i * column + 40, colours["ink"]
            pen.text((x, y + 32), DIRECTIONS[direction], ink, words(24, SEMIBOLD))
            put(page, symbol(direction, 192, colours), x, y + 88)
            put(page, enlarged(symbol(direction, 16, colours), 12), x + 256, y + 88)
            pen.text((x + 256, y + 292), "16 pixels, enlarged", ink, words(13))
            put(page, logo(direction, colours, 380), x, y + 330)
            put(page, logo(direction, one, 190), x, y + 446)
            at = x + 256
            for size in (48, 32, 24, 16):
                put(page, symbol(direction, size, colours), at, y + 446 + 48 - size)
                at += size + 20
    return page


# The finished set


def on_tile(direction: str, width: int, height: int, side: int) -> Image.Image:
    tile = Image.new("RGBA", (width, height), DARK["page"])
    put(tile, symbol(direction, side, DARK), (width - side) // 2, (height - side) // 2)
    return tile


def social(direction: str) -> Image.Image:
    card = Image.new("RGBA", (1280, 640), DARK["page"])
    pen = ImageDraw.Draw(card)
    put(card, logo(direction, DARK, 800), 96, 176)
    pen.text((96, 416), "Find the speeds that hum. Get quieter curves.", DARK["ink"], words(44))
    pen.text((96, 480), "For Windows, with FanControl and a microphone", "#A8B6BB", words(30))
    return card


def finished_set(direction: str, folder: Path) -> None:
    shutil.rmtree(folder, ignore_errors=True)
    write_vectors(direction, folder / "svg")
    for name in ("light", "dark"):
        png = folder / "png" / name
        png.mkdir(parents=True)
        for size in ICON_SIZES:
            symbol(direction, size, COLOURINGS[name]).save(png / f"symbol-{size}.png")
        logo(direction, COLOURINGS[name], 1200).save(png / "logo-1200.png")
    icons = [symbol(direction, size, LIGHT) for size in ICON_SIZES]
    icons[-1].save(
        folder / "acousticurve.ico",
        sizes=[icon.size for icon in icons],
        append_images=icons[:-1],
    )
    on_tile(direction, 500, 500, 300).convert("RGB").save(folder / "github-avatar-500.png")
    social(direction).convert("RGB").save(folder / "social-preview-1280x640.png")


def main(arguments: list[str]) -> int:
    match arguments:
        case ["sheets"]:
            for direction in DIRECTIONS:
                folder = HERE / "directions" / direction
                write_vectors(direction, folder / "versions")
                sheet(direction).convert("RGB").save(folder / "sheet.png")
            overview().convert("RGB").save(HERE / "directions" / "overview.png")
        case ["set", direction] if direction in DIRECTIONS:
            finished_set(direction, HERE / "final")
        case _:
            print(__doc__, file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
