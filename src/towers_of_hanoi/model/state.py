from dataclasses import dataclass


@dataclass(frozen=True)
class PegState:
    """Immutable snapshot of all three pegs.

    pegs maps peg name to a tuple of disk ids (ints 1..n) stored
    bottom-to-top, where 1 is the largest disk.
    """

    pegs: dict[str, tuple[int, ...]]


def initial_state(n: int) -> PegState:
    """All n disks stacked on peg 'A', largest (id=1) at bottom, id=n at top."""
    return PegState(pegs={"A": tuple(range(1, n + 1)), "B": (), "C": ()})


def apply_move(state: PegState, move: tuple[str, str]) -> PegState:
    """Return new state after moving the top disk of move[0] to move[1].

    Raises ValueError if the source peg is empty.
    """
    source, target = move
    if not state.pegs[source]:
        raise ValueError(f"Source peg '{source}' is empty")
    source_stack = list(state.pegs[source])
    target_stack = list(state.pegs[target])
    target_stack.append(source_stack.pop())
    return PegState(
        pegs={**state.pegs, source: tuple(source_stack), target: tuple(target_stack)}
    )


def is_valid_move(state: PegState, move: tuple[str, str]) -> bool:
    """True if source is non-empty and the top disk of source is smaller than the top of target.

    Higher disk id = smaller disk. Valid placement requires source_top > target_top,
    or the target peg is empty.
    """
    source, target = move
    if not state.pegs[source]:
        return False
    if not state.pegs[target]:
        return True
    return state.pegs[source][-1] > state.pegs[target][-1]


def states_from_moves(n: int, moves: list[tuple[str, str]]) -> list[PegState]:
    """Return len(moves)+1 states: initial_state(n) followed by state after each move."""
    states: list[PegState] = [initial_state(n)]
    for move in moves:
        states.append(apply_move(states[-1], move))
    return states
