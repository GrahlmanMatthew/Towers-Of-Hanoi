import pytest

from towers_of_hanoi.model.state import (
    PegState,
    apply_move,
    initial_state,
    is_valid_move,
    states_from_moves,
)


def test_initial_state_four_disks():
    state = initial_state(4)
    assert state == PegState(pegs={"A": (1, 2, 3, 4), "B": (), "C": ()})


def test_apply_move_single_disk():
    result = apply_move(initial_state(1), ("A", "C"))
    assert result == PegState(pegs={"A": (), "B": (), "C": (1,)})


def test_apply_move_empty_source_raises():
    empty = PegState(pegs={"A": (), "B": (), "C": (1,)})
    with pytest.raises(ValueError):
        apply_move(empty, ("A", "C"))


def test_is_valid_move_true():
    state = PegState(pegs={"A": (2,), "B": (), "C": (1,)})
    assert is_valid_move(state, ("A", "C")) is True


def test_is_valid_move_false_empty_source():
    state = PegState(pegs={"A": (), "B": (2,), "C": (1,)})
    assert is_valid_move(state, ("A", "C")) is False


def test_is_valid_move_false_larger_onto_smaller():
    state = PegState(pegs={"A": (1,), "B": (2,), "C": ()})
    assert is_valid_move(state, ("A", "B")) is False


def test_states_from_moves_single_disk():
    moves = [("A", "C")]
    states = states_from_moves(1, moves)
    assert len(states) == 2
    assert states[0] == PegState(pegs={"A": (1,), "B": (), "C": ()})
    assert states[1] == PegState(pegs={"A": (), "B": (), "C": (1,)})


def test_states_from_moves_two_disks_all_on_c():
    moves = [("A", "B"), ("A", "C"), ("B", "C")]
    states = states_from_moves(2, moves)
    assert len(states) == 4
    assert states[-1].pegs["C"] == (1, 2)
    assert states[-1].pegs["A"] == ()
    assert states[-1].pegs["B"] == ()
