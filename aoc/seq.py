def windows(seq, n):
    return [tuple(seq[i:i + n]) for i in range(len(seq) - n + 1)]


def binary_search(pred, lo, hi):
    """First value in [lo, hi) where pred is True (pred goes False..True). hi if none."""
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def find_cycle(start, step):
    """Returns (first, length, history): history[first] is where the loop starts."""
    seen, history, state = {}, [], start
    while state not in seen:
        seen[state] = len(history)
        history.append(state)
        state = step(state)
    first = seen[state]
    return first, len(history) - first, history


def nth_state(start, step, n):
    """State after n steps, skipping ahead using the cycle."""
    first, length, history = find_cycle(start, step)
    if n < len(history):
        return history[n]
    return history[first + (n - first) % length]
