"""Basic tests for CargoLink Voice Note Assistant – Task 5 CI."""

from pathlib import Path


def test_project_structure():
    """Key project files must exist."""
    assert Path("app.py").exists()
    assert Path("transcription.py").exists()
    assert Path("requirements.txt").exists()
    assert Path("README.md").exists()


def test_requirements_not_empty():
    """requirements.txt should list packages."""
    content = Path("requirements.txt").read_text(encoding="utf-8")
    assert len(content.strip()) > 0
    assert "streamlit" in content.lower()


def test_readme_contains_required_sections():
    """README must contain the hand-over sections required by the brief."""
    content = Path("README.md").read_text(encoding="utf-8").lower()
    required = [
        "architecture",
        "security checklist",
        "cost estimate",
        "limitations",
        "deployment",
    ]
    for section in required:
        assert section in content, f"Missing README section: {section}"


def test_workflow_file_exists():
    """GitHub Actions workflow must be present."""
    workflow = Path(".github/workflows/deploy.yml")
    assert workflow.exists()
    text = workflow.read_text(encoding="utf-8")
    assert "pytest" in text
    assert "flake8" in text


def test_flake8_config_exists():
    """flake8 configuration must be present."""
    assert Path(".flake8").exists()
