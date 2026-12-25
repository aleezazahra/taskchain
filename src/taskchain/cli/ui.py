import base64
import os
from pathlib import Path

from rich.console import Console
from rich.theme import Theme
from rich.panel import Panel
from rich.text import Text
from rich.table import Table

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    Image = None

theme = Theme({
    "primary": "bold #A8B99A",
    "secondary": "#D9A6A6",
    "success": "bold #A8B99A",
    "error": "bold #D98282",
    "muted": "#A99B91",
    "task": "#E9DCCB",
})

console = Console(theme=theme)

BUNNY = r"""
 (\_/)
 ( •.•)
 / >
"""

ASSET_PATH = Path(__file__).resolve().parent.parent / "assets" / "bunny.png"


def image_terminal() -> bool:
    """Return whether the current interactive terminal advertises Kitty graphics."""
    return bool(
        console.is_terminal
        and (os.environ.get("KITTY_WINDOW_ID") or os.environ.get("TERM") == "xterm-kitty")
    )


def _kitty_image() -> str | None:
    if not image_terminal() or not ASSET_PATH.is_file():
        return None
    try:
        payload = base64.b64encode(ASSET_PATH.read_bytes()).decode("ascii")
        cells = max(1, min(8, (console.width - 12) // 2))
        return f"\033_Ga=T,f=100,c={cells},r={cells};{payload}\033\\"
    except (OSError, ValueError):
        return None


def _ansi_image() -> str | None:
    """Render the PNG as a small true-colour raster for ordinary terminals."""
    if Image is None or not ASSET_PATH.is_file():
        return None
    try:
        with Image.open(ASSET_PATH).convert("RGBA") as source:
            # Remove transparent padding first; otherwise the bunny becomes a
            # tiny mark inside a 600x600 canvas when reduced for a terminal.
            alpha = source.getchannel("A")
            bounds = alpha.getbbox()
            if bounds is None:
                return None
            image = source.crop(bounds)
            available_width = max(1, console.width - 12)
            target_width = min(20, available_width)
            image.thumbnail((target_width, max(1, target_width // 2)), Image.Resampling.NEAREST)
            background = Image.new("RGBA", image.size, (32, 32, 32, 255))
            image = Image.alpha_composite(background, image).convert("RGB")
            pixels = image.load()
            rows = []
            for y in range(0, image.height, 2):
                line = []
                for x in range(image.width):
                    top = pixels[x, y]
                    bottom = pixels[x, min(y + 1, image.height - 1)]
                    line.append(
                        f"\033[38;2;{top[0]};{top[1]};{top[2]}m"
                        f"\033[48;2;{bottom[0]};{bottom[1]};{bottom[2]}m▀"
                    )
                rows.append("".join(line) + "\033[0m")
            return "\n".join(rows)
    except (OSError, ValueError):
        return None


def mascot() -> str:
    """Return the image protocol sequence, or a portable ASCII bunny."""
    return _kitty_image() or _ansi_image() or BUNNY

def show_banner():
    content = Text()
    rendered_mascot = mascot()
    if rendered_mascot.startswith("\033["):
        content.append_text(Text.from_ansi(rendered_mascot))
    else:
        content.append(rendered_mascot, style="secondary")
    content.append("\nTASKCHAIN\n", style="primary")
    content.append("Your tasks. Your devices. One history.", style="muted")

    console.print(
        Panel(
            content,
            border_style="secondary",
            padding=(1, 3),
        )
    )


def bunny_table(title, columns):
    table = Table(
        title=f"♡ {title} ♡",
        border_style="secondary",
        header_style="primary",
        title_style="primary",
        show_lines=False,
    )

    for column in columns:
        table.add_column(column)

    return table


def success(message):
    console.print(f"[success]♡[/success] {message}")


def info(message):
    console.print(f"[secondary]୨୧[/secondary] {message}")


def bunny_print(message):
    console.print(f"[secondary]›[/secondary] {message}")
