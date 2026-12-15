import pytest

from towers_of_hanoi.model.solver import solve


def test_solve_zero_disks_returns_empty():
    assert solve(0, "A", "B", "C") == []


def test_solve_one_disk_returns_single_move():
    assert solve(1, "A", "B", "C") == [("A", "C")]


def test_solve_two_disks_returns_three_moves():
    assert solve(2, "A", "B", "C") == [("A", "B"), ("A", "C"), ("B", "C")]


@pytest.mark.parametrize("n", range(1, 11))
def test_solve_move_count_equals_formula(n):
    moves = solve(n, "A", "B", "C")
    assert len(moves) == 2**n - 1


@pytest.mark.parametrize("n", range(1, 6))
def test_solve_no_illegal_move(n):
    moves = solve(n, "A", "B", "C")
    pegs: dict[str, list[int]] = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    for src, dst in moves:
        assert pegs[src], f"Source peg {src} is empty"
        moving = pegs[src][-1]
        if pegs[dst]:
            assert moving < pegs[dst][-1], (
                f"Illegal: disk {moving} placed on disk {pegs[dst][-1]}"
            )
        pegs[dst].append(pegs[src].pop())
