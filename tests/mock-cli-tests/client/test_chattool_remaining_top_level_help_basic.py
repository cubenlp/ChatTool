import pytest

from chattool.client.main import cli


pytestmark = pytest.mark.mock_cli


def test_chattool_remaining_top_level_help_entries(runner):
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "setup" not in result.output
    assert "tplogin" not in result.output

    result = runner.invoke(cli, ["dns", "--help"])
    assert result.exit_code != 0
    assert "No such command" in result.output

    result = runner.invoke(cli, ["pypi", "--help"])
    assert result.exit_code != 0
    assert "No such command" in result.output

    result = runner.invoke(cli, ["lark", "--help"])
    assert result.exit_code != 0
    assert "No such command" in result.output

    result = runner.invoke(cli, ["tplogin", "--help"])
    assert result.exit_code != 0
    assert "No such command" in result.output
    assert "tplogin" not in runner.invoke(cli, ["--tree"]).output

    result = runner.invoke(cli, ["cc", "--help"])
    assert result.exit_code == 0
    assert "cc-connect" in result.output
    assert "doctor" in result.output
    assert "init" in result.output
    assert "setup" not in result.output

    result = runner.invoke(cli, ["setup", "--help"])
    assert result.exit_code != 0
    assert "No such command" in result.output

    result = runner.invoke(cli, ["cc", "setup", "--help"])
    assert result.exit_code != 0
    assert "No such command" in result.output


def test_router_management_belongs_to_chatnet():
    import sys
    from pathlib import Path
    from chattool import config, tools

    if sys.version_info >= (3, 11):
        import tomllib
    else:
        import tomli as tomllib

    assert not hasattr(config, "TPLinkConfig")
    assert not hasattr(tools, "TPLogin")
    root = Path(__file__).resolve().parents[3]
    project = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    for extra in ("network", "arch"):
        assert "ChatNet>=0.2.7,<0.3.0" in project["optional-dependencies"][extra]
    assert not any(dep.lower().startswith("chatnet") for dep in project["dependencies"])
