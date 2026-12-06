import argparse
import sys
from config import MAX_RANGE_SIZE
from raspredelenie import choose_split, run_split
from zadachi import expected_sum_squares, validate_range


def main():
    parser = argparse.ArgumentParser(description="Laptop + Android CPU prototype")
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--count", type=int, default=2_000_000)
    parser.add_argument("--repeats", type=int, default=3)
    args = parser.parse_args()
    if not 1 <= args.count <= MAX_RANGE_SIZE:
        parser.error(f"--count must be 1..{MAX_RANGE_SIZE}")
    if not 1 <= args.repeats <= 10:
        parser.error("--repeats must be 1..10")
    end = args.start + args.count
    try:
        validate_range(args.start, end)
        print(f"Measuring {args.repeats} runs per split...")
        best, measurements = choose_split(args.start, end, args.repeats)
        for share, item in measurements.items():
            print(f"Phone {share:>5.0%}: median {item['median_seconds']:.4f} s")
        result, elapsed = run_split(args.start, end, best)
        if result != expected_sum_squares(args.start, end): raise ArithmeticError("final result check failed")
        print(f"\nSelected: phone {best:.0%}, laptop {1-best:.0%}")
        print(f"Verified result: {result}\nFinal run: {elapsed:.4f} s")
    except (OSError, RuntimeError, ValueError, ArithmeticError) as exc:
        print(f"Failed: {exc}", file=sys.stderr)
        print("Start the Termux worker, connect USB, then run connect-phone.bat.", file=sys.stderr)
        return 1
    return 0
if __name__ == "__main__": raise SystemExit(main())
