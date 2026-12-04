def check_square(grid, i, j):
    squares = 0
    for y1 in range(j + 1, len(grid[0])):
        if grid[i][y1] != "#":
            continue
        diff = y1 - j
        if i + diff >= len(grid):
            continue
        if grid[i + diff][j] != "#":
            continue
        if grid[i + diff][y1] != "#":
            continue
        # print(i, j, i + diff, y1, i + diff, j, i, y1)
        squares += 1
    return squares


def part1(grid):
    ans = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == "#":
                ans += check_square(grid, i, j)
    return ans


def check_diag_square(grid, i, j):
    squares = 0
    for x1 in range(i + 1, len(grid)):
        for y1 in range(0, j):
            if grid[x1][y1] != "#":
                continue
            dx = abs(y1 - j)
            dy = abs(x1 - i)
            if (
                x1 + dx >= len(grid)
                or y1 + dy >= len(grid[0])
                or i + dx >= len(grid)
                or j + dy >= len(grid[0])
            ):
                continue
            if grid[x1 + dx][y1 + dy] != "#":
                continue
            if grid[i + dx][j + dy] != "#":
                continue
            squares += 1
    return squares


def part2(grid):
    ans = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == "#":
                ans += check_diag_square(grid, i, j)
    return ans


grid = []
with open("./inputs.txt", "r") as f:
    for line in f:
        line = list(line.strip())
        grid.append(line)

part1_ans = part1(grid)
part2_ans = part2(grid) + part1_ans
print(part1_ans)
print(part2_ans)
