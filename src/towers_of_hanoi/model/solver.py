def solve(n: int, source: str, aux: str, target: str) -> list[tuple[str, str]]:
    """Return the ordered move list for n-disk Towers of Hanoi.

    Length is exactly 2**n - 1. n=0 returns [].
    """
    if n == 0:
        return []
    return (
        solve(n - 1, source, target, aux)
        + [(source, target)]
        + solve(n - 1, aux, source, target)
    )
