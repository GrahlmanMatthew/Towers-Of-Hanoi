import os
from pathlib import Path

import pytest

from towers_of_hanoi.__main__ import main


def test_main_smoke(tmp_path: Path) -> None:
    out = str(tmp_path / "out.gif")
    result = main(["--disks", "2", "--output", out])
    assert result == 0
    assert os.path.isfile(out)
    assert os.path.getsize(out) > 0


def test_main_default_disks(tmp_path: Path) -> None:
    out = str(tmp_path / "default.gif")
    result = main(["--output", out])
    assert result == 0
    assert os.path.isfile(out)


def test_main_invalid_disks(tmp_path: Path) -> None:
    out = str(tmp_path / "bad.gif")
    with pytest.raises(SystemExit) as exc_info:
        main(["--disks", "11", "--output", out])
    assert exc_info.value.code != 0


def test_main_one_disk(tmp_path: Path) -> None:
    out = str(tmp_path / "one.gif")
    result = main(["--disks", "1", "--output", out])
    assert result == 0
    assert os.path.isfile(out)
