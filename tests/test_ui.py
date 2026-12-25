from taskchain.cli import ui
from io import StringIO
from rich.console import Console


def test_mascot_falls_back_to_ascii(monkeypatch):
    monkeypatch.delenv("KITTY_WINDOW_ID", raising=False)
    monkeypatch.setenv("TERM", "xterm-256color")
    assert ui.mascot() != ui.BUNNY
    assert "\033[38;2;" in ui.mascot()


def test_mascot_falls_back_when_asset_is_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(ui, "ASSET_PATH", tmp_path / "missing.png")
    monkeypatch.setattr(ui, "image_terminal", lambda: True)
    assert ui.mascot() == ui.BUNNY


def test_mascot_uses_png_for_non_kitty_terminal(monkeypatch):
    monkeypatch.setattr(ui, "image_terminal", lambda: False)
    assert ui.mascot() != ui.BUNNY
    assert "\033[38;2;" in ui.mascot()


def test_kitty_detection_requires_interactive_console(monkeypatch):
    monkeypatch.setenv("KITTY_WINDOW_ID", "1")
    monkeypatch.setattr(ui, "console", Console(file=StringIO()))
    assert ui.image_terminal() is False
