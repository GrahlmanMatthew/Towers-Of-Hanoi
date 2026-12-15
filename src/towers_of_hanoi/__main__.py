from __future__ import annotations

import argparse
import logging
import os
import sys

from towers_of_hanoi.config.constants import APP_NAME, MAX_DISKS, MIN_DISKS, VERSION
from towers_of_hanoi.config.settings import FPS, N_DISKS, OUTPUT_PATH
from towers_of_hanoi.model.solver import solve
from towers_of_hanoi.model.state import states_from_moves
from towers_of_hanoi.render.animator import build_frames, save_gif

logging.basicConfig(
    level=logging.DEBUG if os.environ.get("DEBUG") else logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger(__name__)


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="towers_of_hanoi",
        description="Animated Towers of Hanoi solver — outputs an animated GIF.",
    )
    parser.add_argument(
        "--disks",
        type=int,
        default=N_DISKS,
        metavar="N",
        help=f"Number of disks ({MIN_DISKS}–{MAX_DISKS}, default {N_DISKS})",
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=FPS,
        help=f"Frames per second (default {FPS})",
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help=f"Output GIF path (default {OUTPUT_PATH})",
    )
    args = parser.parse_args(argv)
    if not (MIN_DISKS <= args.disks <= MAX_DISKS):
        parser.error(f"--disks must be between {MIN_DISKS} and {MAX_DISKS}")
    return args


def main(argv: list[str] | None = None) -> int:
    """Entry point. Parse CLI args, run solver, build frames, save GIF."""
    logger.info("Starting %s v%s", APP_NAME, VERSION)
    args = _parse_args(argv)
    n = args.disks
    moves = solve(n, "A", "B", "C")
    total = len(moves)
    logger.info("Solving %d disks: %d moves", n, total)
    states = states_from_moves(n, moves)
    logger.info("Building frames...")
    frames = build_frames(n, states, moves)
    logger.info("Saving GIF to %s (%d frames @ %d fps)", args.output, len(frames), args.fps)
    save_gif(frames, args.output, args.fps)
    logger.info("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
