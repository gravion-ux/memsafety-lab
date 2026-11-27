from memsafety_lab.cli import main


def test_missing_file_returns_usage_error(capsys):
    assert main(["definitely-missing.c"]) == 2
    assert "cannot read" in capsys.readouterr().err
