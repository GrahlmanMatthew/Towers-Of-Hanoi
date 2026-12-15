import os

import towers_of_hanoi.config.constants as c
import towers_of_hanoi.config.settings as s
from towers_of_hanoi.palettes import DISK_PALETTE

# --- settings ---


def test_n_disks_default() -> None:
    assert s.N_DISKS == 4


def test_n_disks_env_override(monkeypatch) -> None:
    monkeypatch.setenv("N_DISKS", "6")
    value = int(os.environ.get("N_DISKS", 4))
    assert value == 6


def test_fps_default() -> None:
    assert s.FPS == 20


def test_output_path_default() -> None:
    assert s.OUTPUT_PATH.endswith("output/hanoi.gif")


# --- palettes ---


def test_palette_length() -> None:
    assert len(DISK_PALETTE) == 10


def test_palette_entries_are_valid_hex() -> None:
    for colour in DISK_PALETTE:
        assert isinstance(colour, str)
        assert colour.startswith("#")
        assert len(colour) == 7


def test_palette_first_is_warmest() -> None:
    assert DISK_PALETTE[0] == "#D62828"


def test_palette_last_is_coolest() -> None:
    assert DISK_PALETTE[9] == "#C77DFF"


# --- constants ---


def test_app_name() -> None:
    assert c.APP_NAME == "towers_of_hanoi"


def test_max_disks() -> None:
    assert c.MAX_DISKS == 10


def test_canvas_dimensions() -> None:
    assert c.CANVAS_W == 700
    assert c.CANVAS_H == 440


def test_peg_xs_layout() -> None:
    assert len(c.PEG_XS) == 3
    assert c.PEG_XS[1] == 350
