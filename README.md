# Towers of Hanoi

An animated solver that shows how a three-line recursive rule produces an exponentially long solution.

[![CI](https://github.com/GrahlmanMatthew/Towers-Of-Hanoi/actions/workflows/ci.yml/badge.svg)](https://github.com/GrahlmanMatthew/Towers-Of-Hanoi/actions/workflows/ci.yml)
![GitHub release](https://img.shields.io/github/v/release/GrahlmanMatthew/Towers-Of-Hanoi)

<!-- Demo GIF goes here — record after running `python -m towers_of_hanoi` and add output/hanoi.gif -->

## How it works

The puzzle has three pegs and a stack of disks of different sizes. The goal is to move
the entire stack to another peg, one disk at a time, never placing a larger disk on a
smaller one.

The recursive rule is three lines:

```
solve(n, source, aux, target):
    if n == 0: return
    solve(n-1, source, target, aux)   # move top n-1 disks out of the way
    move disk n from source to target  # move the largest remaining disk
    solve(n-1, aux, source, target)   # put the n-1 stack back on top
```

This generates exactly `2ⁿ − 1` moves. Four disks need 15 moves; ten need 1,023.

The solver generates the full move list first, then the renderer animates it. Each move
is broken into three phases — lift, slide, lower — with smoothstep easing so the motion
feels natural rather than mechanical. Every disk has a unique colour running warm
(largest) to cool (smallest), so each disk is easy to track across pegs.

## Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv)

## Installation and setup

```bash
git clone https://github.com/GrahlmanMatthew/Towers-Of-Hanoi.git
cd Towers-Of-Hanoi
uv python pin 3.12
uv venv
uv pip install -e ".[dev]"
```

## Usage

```bash
# Generate the default preview GIF (4 disks → output/hanoi.gif)
python -m towers_of_hanoi

# Custom disk count and output path
python -m towers_of_hanoi --disks 5 --output output/hanoi5.gif

# Adjust frame rate
python -m towers_of_hanoi --disks 4 --fps 15 --output output/hanoi.gif
```

## Configuration

| Flag | Env var | Default | Description |
|---|---|---|---|
| `--disks` | `N_DISKS` | `4` | Number of disks (1–10) |
| `--fps` | `FPS` | `20` | Frames per second |
| `--output` | `OUTPUT_PATH` | `output/hanoi.gif` | Output GIF path |

## Running the tests

```bash
source .venv/bin/activate
ruff check . && ruff format --check .
pytest
```

---

© 2024 Matthew Grahlman. All rights reserved.
