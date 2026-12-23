import pytest
from typer.testing import CliRunner

from rvce_cli.main import app


@pytest.mark.parametrize("command", ["attendance", "cgpa", "contests"])
def test_command_is_discovered(command):
    result = CliRunner().invoke(app, [command, "--help"])
    assert result.exit_code == 0


def test_top_level_help_lists_every_command():
    result = CliRunner().invoke(app, ["--help"])
    assert result.exit_code == 0
    for command in ("attendance", "cgpa", "contests"):
        assert command in result.output


def test_contests_placeholder():
    result = CliRunner().invoke(app, ["contests"])
    assert result.exit_code == 1
    assert "hasn't been built yet" in result.output
