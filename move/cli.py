"""Move command line."""
import argparse
import json

from .acquire import acquire, size
from .config import root
from .pipeline import build


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("acquire", "process", "storage"))
    parser.add_argument("--mode", choices=("DEMO", "REAL_PARTIAL", "REAL"), default="DEMO")
    args = parser.parse_args()
    if args.command == "acquire":
        result = acquire()
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == "process":
        print(build(args.mode))
    else:
        print(json.dumps({"total_bytes": size(root()), "bronze_bytes": size(root() / "bronze"),
                          "processed_bytes": size(root() / "profiles")}, indent=2))


if __name__ == "__main__":
    main()
