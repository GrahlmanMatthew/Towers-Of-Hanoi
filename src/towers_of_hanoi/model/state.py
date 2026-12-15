from dataclasses import dataclass


@dataclass(frozen=True)
class PegState:
    """Immutable snapshot of all three pegs.

    pegs maps peg name to a tuple of disk ids (ints 1..n) stored
    bottom-to-top, where 1 is the largest disk.
    """

    pegs: dict[str, tuple[int, ...]]


def initial_state(n: int) -> PegState:
    """All n disks stacked on peg 'A', largest at bottom."""
    raise NotImplementedError


def apply_move(state: PegState, move: tuple[str, str]) -> PegState:
    """Return new state after moving the top disk of move[0] to move[1].

    Raises ValueError if the source peg is empty.
    """
    raise NotImplementedError


def is_valid_move(state: PegState, move: tuple[str, str]) -> bool:
    """True if source is non-empty and top of source is smaller than top of target."""
    raise NotImplementedError


def states_from_moves(n: int, moves: list[tuple[str, str]]) -> list[PegState]:
    """Return len(moves)+1 states: initial state plus the state after each move."""
    raise NotImplementedError
