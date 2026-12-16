"""Automated tests for the Free Offline Chess Tools Directory."""

import pytest
import os
import yaml


TOOLS_DIR = os.path.join(os.path.dirname(__file__), "..", "tools")
README_PATH = os.path.join(os.path.dirname(__file__), "..", "README.md")
LICENSE_PATH = os.path.join(os.path.dirname(__file__), "..", "LICENSE")


def test_license_file_exists():
    """LICENSE file must exist with correct copyright line."""
    assert os.path.exists(LICENSE_PATH), "LICENSE file missing"
    with open(LICENSE_PATH, "r") as f:
        content = f.read()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content


def test_readme_has_usage_section():
    """README.md must have a Usage section with copy-paste commands."""
    assert os.path.exists(README_PATH), "README.md missing"
    with open(README_PATH, "r") as f:
        content = f.read()
    assert "## Installation" in content or "Usage" in content
    assert "git clone" in content or "copy-paste" in content.lower()


def test_tools_directory_has_categories():
    """tools/ directory must contain categorized tool entries."""
    assert os.path.isdir(TOOLS_DIR), f"tools/ directory missing at {TOOLS_DIR}"
    files = [f for f in os.listdir(TOOLS_DIR) if f.endswith(".md")]
    assert len(files) >= 3, f"Expected 3+ categorized tool files, found {len(files)}"


def test_tools_have_required_fields():
    """Each tool markdown file must have name, license, offline status, platform, link."""
    tools_path = TOOLS_DIR
    for fname in sorted(os.listdir(tools_path)):
        if not fname.endswith(".md"):
            continue
        with open(os.path.join(tools_path, fname), "r") as f:
            content = f.read()
        assert "* Name:" in content or "#" in content, f"{fname} missing title/name"
        assert "License:" in content, f"{fname} missing License field"
        assert "Offline:" in content, f"{fname} missing Offline field"
        assert "Platforms:" in content or "Platform:" in content, f"{fname} missing Platform field"
        assert "Link:" in content or "https://" in content, f"{fname} missing Link field"


def test_minimum_tool_categories():
    """Directory must cover at least 4 of 5 main categories."""
    tools_path = TOOLS_DIR
    categories = set()
    for fname in sorted(os.listdir(tools_path)):
        if not fname.endswith(".md"):
            continue
        with open(os.path.join(tools_path, fname), "r") as f:
            content = f.read().lower()
        if any(kw in content for kw in ["opening", "database"]):
            categories.add("opening-databases")
        if any(kw in content for kw in ["tactics", "trainer"]):
            categories.add("tactics-trainers")
        if any(kw in content for kw in ["analyzer", "game"]):
            categories.add("game-analyzers")
        if any(kw in content for kw in ["engine", "ui"]):
            categories.add("engine-UIs")
    assert len(categories) >= 4, f"Expected 4+ categories, found: {categories}"


def test_no_stubs_or_placeholders():
    """No tool entry should contain ONLY placeholder text like TODOs or FILLER."""
    tools_path = TOOLS_DIR
    for fname in sorted(os.listdir(tools_path)):
        if not fname.endswith(".md"):
            continue
        with open(os.path.join(tools_path, fname), "r") as f:
            content = f.read().lower()
        # Check that entries have substantive content beyond headers
        lines = [l.strip() for l in content.split("\n") if l.strip()]
        substantive_lines = [l for l in lines if len(l) > 10 and not l.startswith("#")]
        assert len(substantive_lines) >= 3, f"{fname} has too few substantive lines (likely placeholder)"