from __future__ import annotations

import logging
import os
import sys

logging.basicConfig(
    level=logging.DEBUG if os.environ.get("DEBUG") else logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger(__name__)


def main(argv: list[str] | None = None) -> int:
    """Entry point. Parse CLI args, run solver, build frames, save GIF."""
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
