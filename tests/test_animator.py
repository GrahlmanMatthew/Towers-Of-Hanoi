import os
import tempfile

import numpy as np
import pytest

from towers_of_hanoi.model.state import PegState
from towers_of_hanoi.render.animator import (
    build_frames,
    easing,
    frames_per_phase,
    render_frame,
    save_gif,
)

# ---------------------------------------------------------------------------
# Test 13 — easing
# ---------------------------------------------------------------------------


def test_easing_endpoints_and_midpoint() -> None:
    assert easing(0.0) == 0.0
    assert easing(1.0) == 1.0
    assert easing(0.5) == pytest.approx(0.5)
    assert 0 < easing(0.25) < 0.5


# ---------------------------------------------------------------------------
# Test 14 — frames_per_phase
# ---------------------------------------------------------------------------


def test_frames_per_phase_mapping() -> None:
    assert frames_per_phase(1) == 7
    assert frames_per_phase(4) == 7
    assert frames_per_phase(5) == 5
    assert frames_per_phase(6) == 3
    assert frames_per_phase(10) == 3


# ---------------------------------------------------------------------------
# Shared fixture
# ---------------------------------------------------------------------------


@pytest.fixture()
def two_disk_state() -> PegState:
    return PegState(pegs={"A": (1, 2), "B": (), "C": ()})


# ---------------------------------------------------------------------------
# Test 15 — render_frame static
# ---------------------------------------------------------------------------


def test_render_frame_shape_and_dtype(two_disk_state: PegState) -> None:
    frame = render_frame(
        state=two_disk_state,
        n=2,
        move_index=0,
        total_moves=3,
        moving_disk=None,
        moving_pos=None,
    )
    assert isinstance(frame, np.ndarray)
    assert frame.shape == (440, 700, 3)
    assert frame.dtype == np.uint8


# ---------------------------------------------------------------------------
# Test 16 — render_frame with moving disk
# ---------------------------------------------------------------------------


def test_render_frame_with_moving_disk(two_disk_state: PegState) -> None:
    frame = render_frame(
        state=two_disk_state,
        n=2,
        move_index=1,
        total_moves=3,
        moving_disk=1,
        moving_pos=(175.0, 50.0),
    )
    assert frame.shape == (440, 700, 3)
    assert frame.dtype == np.uint8


# ---------------------------------------------------------------------------
# Test 17 — build_frames count and shape
# ---------------------------------------------------------------------------


def test_build_frames_count_and_shape() -> None:
    # 1-disk solve: 1 move A→C
    initial = PegState(pegs={"A": (1,), "B": (), "C": ()})
    after = PegState(pegs={"A": (), "B": (), "C": (1,)})
    states = [initial, after]
    moves = [("A", "C")]

    frames = build_frames(n=1, states=states, moves=moves)

    expected = 1 * 3 * frames_per_phase(1)  # 21
    assert len(frames) == expected
    for f in frames:
        assert f.shape == (440, 700, 3)
        assert f.dtype == np.uint8


# ---------------------------------------------------------------------------
# Test 18 — save_gif
# ---------------------------------------------------------------------------


def test_save_gif_writes_readable_gif() -> None:
    from PIL import Image

    rng = np.random.default_rng(42)
    frames = [rng.integers(0, 256, (10, 10, 3), dtype=np.uint8) for _ in range(3)]

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
        path = os.path.join(tmpdir, "test.gif")
        save_gif(frames, path, fps=10)

        assert os.path.exists(path)
        img = Image.open(path)
        frame_count = 0
        try:
            while True:
                frame_count += 1
                img.seek(img.tell() + 1)
        except EOFError:
            pass
        finally:
            img.close()
        assert frame_count == len(frames)
