# Advent-of-Code
This repo conatians my solutions for the Advent of code 2024 challange.

Link to challanges: https://adventofcode.com/

## Layout

```
aoc/                shared helpers, reused every year
  parse.py          read_input, lines, blocks, ints, grid, grid_dict, find, find_all
  grids.py          directions, neighbors, turns, add/sub, manhattan, show
  graph.py          bfs, dijkstra, topsort, UnionFind
  seq.py            windows, binary_search, find_cycle, nth_state
  run.py            answer, timed
scripts/new_day.py  create a new day folder
2024/Day NN/        solutions
```

## Usage

Create a new day (set `AOC_SESSION` to your adventofcode.com session cookie to also download the input):

```bash
python scripts/new_day.py 2025 1
```

Run a solution from any folder. It reads `inputs.txt` next to the script, or `sample.txt` with `sample`:

```bash
python "2025/Day 01/script.py" sample
```
