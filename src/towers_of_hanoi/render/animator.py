from __future__ import annotations

import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from towers_of_hanoi.config.constants import (
    BASE_BAR_H,
    BASE_Y,
    CANVAS_H,
    CANVAS_W,
    DISK_H,
    DISK_W_LARGEST,
    DISK_W_STEP,
    FLYING_Y,
    PANEL_Y,
    PEG_NAMES,
    PEG_TOP_Y,
    PEG_W,
    PEG_XS,
)
from towers_of_hanoi.model.state import PegState
from towers_of_hanoi.palettes import DISK_PALETTE

_BG = "#1A1A2E"
_PANEL_BG = "#0F3460"
_BASE_COLOR = "#16213E"
_PEG_COLOR = "#D0D0D0"
_LABEL_COLOR = "#90A0C0"
_TEXT_COLOR = "#FFFFFF"
_FORMULA_COLOR = "#90A0C0"


def easing(t: float) -> float:
    """Smoothstep: 3t² − 2t³. Maps [0, 1] → [0, 1]."""
    return 3 * t * t - 2 * t * t * t


def frames_per_phase(n: int) -> int:
    """Animation frames per phase (lift / slide / lower) based on disk count.

    n <= 4 → 7, n == 5 → 5, n >= 6 → 3.
    """
    if n <= 4:
        return 7
    if n == 5:
        return 5
    return 3


def _disk_width(disk_id: int) -> int:
    return DISK_W_LARGEST - (disk_id - 1) * DISK_W_STEP


def _disk_rest_y_centre(peg_stack: tuple[int, ...], disk_index: int) -> float:
    """Y-centre of a disk at stack index (0 = bottom) on its peg."""
    return BASE_Y - disk_index * DISK_H - DISK_H / 2


def _draw_disk(draw: ImageDraw.ImageDraw, x: float, y: float, disk_id: int) -> None:
    """Draw a disk centred at (x, y)."""
    w = _disk_width(disk_id)
    color = DISK_PALETTE[disk_id - 1]
    x0 = int(x - w / 2)
    y0 = int(y - DISK_H / 2)
    x1 = int(x + w / 2)
    y1 = int(y + DISK_H / 2)
    draw.rectangle([x0, y0, x1, y1], fill=color)


def render_frame(
    state: PegState,
    n: int,
    move_index: int,
    total_moves: int,
    moving_disk: int | None,
    moving_pos: tuple[float, float] | None,
) -> np.ndarray:
    """Render one frame.

    Returns (CANVAS_H, CANVAS_W, 3) uint8 array.
    moving_disk and moving_pos are None for static (inter-move) frames.
    """
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), color=_BG)
    draw = ImageDraw.Draw(img)

    # Info panel background
    draw.rectangle([0, PANEL_Y, CANVAS_W, CANVAS_H], fill=_PANEL_BG)

    # Base bar
    draw.rectangle([0, BASE_Y, CANVAS_W, BASE_Y + BASE_BAR_H], fill=_BASE_COLOR)

    # Pegs and labels
    try:
        font_label = ImageFont.load_default(size=14)
        font_counter = ImageFont.load_default(size=18)
        font_formula = ImageFont.load_default(size=14)
    except TypeError:
        font_label = ImageFont.load_default()
        font_counter = font_label
        font_formula = font_label

    for i, (peg_x, peg_name) in enumerate(zip(PEG_XS, PEG_NAMES)):
        # Peg shaft
        draw.rectangle(
            [peg_x - PEG_W // 2, PEG_TOP_Y, peg_x + PEG_W // 2, BASE_Y],
            fill=_PEG_COLOR,
        )
        # Peg label
        draw.text((peg_x - 5, PEG_TOP_Y - 20), peg_name, fill=_LABEL_COLOR, font=font_label)

    # Resting disks
    for peg_name, peg_x in zip(PEG_NAMES, PEG_XS):
        stack = state.pegs[peg_name]
        for idx, disk_id in enumerate(stack):
            if disk_id == moving_disk:
                continue  # drawn separately at moving_pos
            y_centre = _disk_rest_y_centre(stack, idx)
            _draw_disk(draw, peg_x, y_centre, disk_id)

    # Moving disk
    if moving_disk is not None and moving_pos is not None:
        _draw_disk(draw, moving_pos[0], moving_pos[1], moving_disk)

    # Counter text
    counter_text = f"Move: {move_index} / {total_moves}"
    draw.text((20, PANEL_Y + 10), counter_text, fill=_TEXT_COLOR, font=font_counter)

    # Formula line
    formula_text = f"Formula: 2^{n} - 1 = {2**n - 1}"
    draw.text((20, PANEL_Y + 34), formula_text, fill=_FORMULA_COLOR, font=font_formula)

    return np.array(img)


def _remove_disk_from_peg(state: PegState, peg: str, disk_id: int) -> PegState:
    """Return a copy of state with disk_id removed from the given peg."""
    new_stack = tuple(d for d in state.pegs[peg] if d != disk_id)
    return PegState(pegs={**state.pegs, peg: new_stack})


def build_frames(
    n: int,
    states: list[PegState],
    moves: list[tuple[str, str]],
) -> list[np.ndarray]:
    """Build all animation frames as a list of (H, W, 3) uint8 arrays.

    For each move i: lift phase, slide phase, lower phase (frames_per_phase each).
    Total = len(moves) * 3 * frames_per_phase(n).
    """
    fpp = frames_per_phase(n)
    total_moves = len(moves)
    frames: list[np.ndarray] = []

    for i, (src, tgt) in enumerate(moves):
        state_before = states[i]
        state_after = states[i + 1]

        moving_disk = state_before.pegs[src][-1]
        src_x = float(PEG_XS[PEG_NAMES.index(src)])
        tgt_x = float(PEG_XS[PEG_NAMES.index(tgt)])

        src_stack = state_before.pegs[src]
        disk_idx_on_src = len(src_stack) - 1
        y_rest_src = _disk_rest_y_centre(src_stack, disk_idx_on_src)

        tgt_stack_after = state_after.pegs[tgt]
        disk_idx_on_tgt = len(tgt_stack_after) - 1
        y_rest_tgt = _disk_rest_y_centre(tgt_stack_after, disk_idx_on_tgt)

        fly_y = float(FLYING_Y + DISK_H // 2)

        # State with moving disk removed from source (for lift + slide)
        state_in_flight = _remove_disk_from_peg(state_before, src, moving_disk)
        # State with moving disk removed from target (for lower)
        state_lowering = _remove_disk_from_peg(state_after, tgt, moving_disk)

        def _t(j: int) -> float:
            return easing(j / (fpp - 1)) if fpp > 1 else 1.0

        # Lift
        for j in range(fpp):
            t = _t(j)
            pos = (src_x, y_rest_src + t * (fly_y - y_rest_src))
            frames.append(render_frame(state_in_flight, n, i, total_moves, moving_disk, pos))

        # Slide
        for j in range(fpp):
            t = _t(j)
            pos = (src_x + t * (tgt_x - src_x), fly_y)
            frames.append(render_frame(state_in_flight, n, i, total_moves, moving_disk, pos))

        # Lower
        for j in range(fpp):
            t = _t(j)
            pos = (tgt_x, fly_y + t * (y_rest_tgt - fly_y))
            frames.append(render_frame(state_lowering, n, i + 1, total_moves, moving_disk, pos))

    return frames


def save_gif(frames: list[np.ndarray], output_path: str, fps: int) -> None:
    """Save frames as a looping animated GIF using Pillow."""
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    pil_frames = [
        Image.fromarray(f, mode="RGB").convert("P", dither=Image.Dither.NONE) for f in frames
    ]
    duration_ms = int(1000 / fps)
    pil_frames[0].save(
        output_path,
        save_all=True,
        append_images=pil_frames[1:],
        loop=0,
        duration=duration_ms,
        optimize=False,
    )
