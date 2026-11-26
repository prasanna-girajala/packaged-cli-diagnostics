import os

from machine_diagnostics.diagnostics import (
    check_developer_tools,
    check_disk_space,
    check_environment_variables,
    check_python_version,
    run_all_checks,
)


def test_python_version_check_has_expected_fields():
    result = check_python_version()
    assert result["name"] == "Python version"
    assert result["status"] in {"PASS", "FAIL"}
    assert "details" in result


def test_disk_space_success_for_existing_directory(tmp_path):
    result = check_disk_space(str(tmp_path))
    assert result["name"] == "Disk space"
    assert result["status"] in {"PASS", "WARN"}


def test_malformed_or_missing_disk_path_fails(tmp_path):
    result = check_disk_space(str(tmp_path / "does-not-exist"))
    assert result["status"] == "FAIL"
    assert "Path does not exist" in result["details"]


def test_environment_variable_missing(monkeypatch):
    monkeypatch.delenv("DIAGNOSTICS_TEST_MISSING", raising=False)
    result = check_environment_variables(("DIAGNOSTICS_TEST_MISSING",))
    assert result["status"] == "FAIL"
    assert "DIAGNOSTICS_TEST_MISSING" in result["details"]


def test_environment_variable_present(monkeypatch):
    monkeypatch.setenv("DIAGNOSTICS_TEST_PRESENT", "yes")
    result = check_environment_variables(("DIAGNOSTICS_TEST_PRESENT",))
    assert result["status"] == "PASS"


def test_missing_dependency_or_tool(monkeypatch):
    monkeypatch.setattr("machine_diagnostics.diagnostics.shutil.which", lambda name: None)
    result = check_developer_tools(("tool_that_is_not_installed",))
    assert result["status"] == "FAIL"
    assert "tool_that_is_not_installed" in result["details"]


def test_report_structure():
    report = run_all_checks()
    assert set(report) == {"summary", "checks"}
    assert report["summary"]["total"] == 4
    assert len(report["checks"]) == 4
