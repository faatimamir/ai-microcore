"""Tests for the MicroCore command-line entry point."""

import microcore as mc
from microcore.__main__ import test_llm as run_test_llm


def test_test_llm_reports_missing_env_file(tmp_path, capsys, monkeypatch):
    missing_env_file = tmp_path / ".env.missing"

    def fail_if_configured(**kwargs):
        raise AssertionError("MicroCore should not be configured for a missing .env file")

    monkeypatch.setattr(mc, "configure", fail_if_configured)

    result = run_test_llm(str(missing_env_file))

    assert result == 1
    assert f'File "{missing_env_file}" does not exist' in capsys.readouterr().out
