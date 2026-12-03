import time


def answer(part, value):
    print(f"Part {part}: {value}")


def timed(fn):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        print(f"{fn.__name__}: {(time.perf_counter() - start) * 1000:.1f} ms")
        return result
    return wrapper
