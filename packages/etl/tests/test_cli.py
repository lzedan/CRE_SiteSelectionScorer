import pytest

from cre_sites_etl.cli import STEPS, build_parser, main


def test_parser_accepts_every_step() -> None:
    parser = build_parser()
    for step in STEPS:
        args = parser.parse_args([step, "fdot_aadt", "--vintage", "2025"])
        assert args.step == step
        assert args.vintage == "2025"


def test_parser_rejects_unknown_step() -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["scrape", "loopnet"])


def test_unimplemented_step_exits_nonzero() -> None:
    assert main(["fetch", "fdot_aadt"]) == 2
