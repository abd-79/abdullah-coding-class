def fibonacci_series(n: int) -> list[int]:
    """Return the first n numbers of the Fibonacci sequence."""
    if n <= 0:
        return []
    if n == 1:
        return [0]

    series = [0, 1]
    while len(series) < n:
        series.append(series[-1] + series[-2])
    return series