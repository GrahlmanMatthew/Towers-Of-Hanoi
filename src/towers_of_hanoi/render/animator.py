import numpy as np

from towers_of_hanoi.model.state import PegState


def easing(t: float) -> float:
    """Smoothstep: 3t² − 2t³. Maps [0, 1] → [0, 1]."""
    raise NotImplementedError


def frames_per_phase(n: int) -> int:
    """Animation frames per phase (lift / slide / lower) based on disk count.

    n <= 4 → 7, n == 5 → 5, n >= 6 → 3.
    """
    raise NotImplementedError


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
    raise NotImplementedError


def build_frames(
    n: int,
    states: list[PegState],
    moves: list[tuple[str, str]],
) -> list[np.ndarray]:
    """Build all animation frames as a list of (H, W, 3) uint8 arrays.

    For each move i: lift phase, slide phase, lower phase (frames_per_phase each).
    Total = len(moves) * 3 * frames_per_phase(n).
    """
    raise NotImplementedError


def save_gif(frames: list[np.ndarray], output_path: str, fps: int) -> None:
    """Save frames as a looping animated GIF using Pillow."""
    raise NotImplementedError
