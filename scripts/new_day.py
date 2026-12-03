"""Usage: python scripts/new_day.py 2025 3   (set AOC_SESSION to also download the input)"""
import os
import sys
import urllib.request
from pathlib import Path

TEMPLATE = '''import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from aoc import *


def part_1(data):
    return None


def part_2(data):
    return None


data = lines(read_input())
answer(1, part_1(data))
answer(2, part_2(data))
'''

if len(sys.argv) != 3:
    sys.exit(__doc__)
year, day = int(sys.argv[1]), int(sys.argv[2])
folder = Path(__file__).resolve().parents[1] / str(year) / f"Day {day:02d}"
folder.mkdir(parents=True, exist_ok=True)

files = {
    "script.py": TEMPLATE,
    "README.md": f"# Day {day}\n\n### Problem Statement: [{day:02d}](https://adventofcode.com/{year}/day/{day})\n",
    "sample.txt": "",
}
for name, content in files.items():
    if not (folder / name).exists():
        (folder / name).write_text(content)

session = os.environ.get("AOC_SESSION")
if session and not (folder / "inputs.txt").exists():
    req = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": "aoc-scaffold-script"},
    )
    (folder / "inputs.txt").write_bytes(urllib.request.urlopen(req).read())

print(f"Created {folder}")
