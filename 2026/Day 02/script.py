from collections import Counter
from pathlib import Path

ORDER = "roygbv"
POS = {c: i for i, c in enumerate(ORDER)}


def dist(a, b):
    return (POS[b] - POS[a] - 1) % len(ORDER) + 1


def total_dist(path):
    return sum(dist(a, b) for a, b in zip("r" + path, path))


def part_1(path):
    return total_dist(path)


def rearrange_path(path):
    # Max forward step = one step back in the cycle, so visit each
    # color's group in reverse cycle order, starting from r.
    counts = Counter(path)
    return "".join(c * counts[c] for c in "r" + ORDER[:0:-1])


def part_2(path):
    return total_dist(rearrange_path(path))


if __name__ == "__main__":
    path = (Path(__file__).parent / "inputs.txt").read_text().strip()
    print(f"Part 1 ans: {part_1(path)}")
    print(f"Part 2 ans: {part_2(path)}")
