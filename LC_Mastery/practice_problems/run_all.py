"""Run every problem's tests.

    python3 run_all.py              # your solutions
    python3 run_all.py --solutions  # reference solutions (spoilers!)
"""
import importlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

use_solutions = "--solutions" in sys.argv
total_passed = total = 0
for path in sorted(HERE.glob("p[0-9][0-9]_*.py")):
    name = path.stem
    module_name = f"solutions.s{name[1:]}" if use_solutions else name
    module = importlib.import_module(module_name)
    print(f"{name:<28}", end=" ")
    passed, count = module.check(quiet=True)
    total_passed += passed
    total += count

print(f"\nTOTAL {total_passed}/{total}")
