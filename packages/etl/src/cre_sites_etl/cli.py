"""`cre-etl <step> <source>` entry point. Steps are implemented from M1 onwards."""

import argparse
from collections.abc import Sequence

STEPS = ("fetch", "normalize", "score", "load", "tiles")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cre-etl", description=__doc__)
    parser.add_argument("step", choices=STEPS)
    parser.add_argument("source", help="source key from config/sources.yaml")
    parser.add_argument("--vintage", help="override the configured vintage/release")
    parser.add_argument("--counties", nargs="+", help="county FIPS codes to restrict to")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    print(f"cre-etl: step '{args.step}' is not implemented yet (M1).")
    return 2
