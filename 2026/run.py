#!/usr/bin/env python
### Scaffolding slop
import argparse
import importlib.util
import time
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("day", type=int)
parser.add_argument("-d", "--debug", action="store_true")
args = parser.parse_args()

day_dir = Path(__file__).parent / f"{args.day:02d}"
spec = importlib.util.spec_from_file_location(f"day{args.day:02d}", day_dir / "main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

text = (day_dir / ("sample.txt" if args.debug else "input.txt")).read_text()
for part in ("part_01", "part_02"):
    if fn := getattr(module, part, None):
        start = time.perf_counter()
        answer = fn(text)
        print(f"Day {args.day:02d} {part}: {answer}  ({(time.perf_counter() - start) * 1000:.1f} ms)")
