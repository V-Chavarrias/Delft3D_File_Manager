import re
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
BUILD_WORKFLOW = REPOSITORY_ROOT / ".github" / "workflows" / "build.yml"
QGIS_E2E_WORKFLOW = REPOSITORY_ROOT / ".github" / "workflows" / "qgis-e2e.yml"


def test_release_workflow_uses_shared_packager_and_single_tag_trigger():
    workflow = BUILD_WORKFLOW.read_text(encoding="utf-8")
    triggers, separator, jobs = workflow.partition("jobs:")

    assert separator
    assert re.search(r"(?m)^  push:\s*$", triggers)
    assert not re.search(r"(?m)^  release:\s*$", triggers)
    assert 'python-version: "3.12"' in workflow
    assert "python build_plugin.py" in workflow
    assert 'mv "Delft3D_File_Manager_v${PLUGIN_VERSION}.zip" build/' in workflow
    assert re.search(r"(?m)^permissions:\n  contents: read$", workflow)
    assert jobs.count("contents: write") == 1
    assert jobs.index("contents: write") > jobs.index("\n  release:")


def test_qgis_e2e_is_a_blocking_pull_request_check():
    workflow = QGIS_E2E_WORKFLOW.read_text(encoding="utf-8")

    assert "continue-on-error:" not in workflow


def test_qgis_e2e_runs_the_real_qgis_integration_tier():
    workflow = QGIS_E2E_WORKFLOW.read_text(encoding="utf-8")

    assert "--confcutdir=tests/integration" in workflow
    assert "tests/integration" in workflow
    assert "-m qgis_runtime" in workflow


def test_qgis_e2e_installs_netcdf4_before_runtime_tests():
    workflow = QGIS_E2E_WORKFLOW.read_text(encoding="utf-8")

    assert "python3-netcdf4" in workflow
    assert workflow.index("python3-netcdf4") < workflow.index("-m qgis_runtime")


def test_qgis_e2e_matrix_covers_pinned_qgis_3_and_4_images():
    workflow = QGIS_E2E_WORKFLOW.read_text(encoding="utf-8")

    assert "qgis/qgis:3.40.15-noble@sha256:" in workflow
    assert "qgis/qgis:4.0.3-trixie@sha256:" in workflow
