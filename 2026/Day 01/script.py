from collections import Counter


def part_1(ids):
    ans = 1
    top3 = ids.most_common(3)
    for key in top3:
        ans *= key[0]
    return ans


def part_2(ids):
    ans = 1
    bottom3 = ids.most_common()[:-4:-1]  # Get the 3 smallest elements
    for key in bottom3:
        ans *= key[0]
    return ans


ids = Counter()

with open("./inputs.txt", "r") as f:
    for line in f:
        line = line.strip()
        ids[int(line)] += 1


ans1 = part_1(ids)
print(ans1)
ans2 = part_2(ids)
print(ans2)
