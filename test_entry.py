"""Tests for the Black Opium-inspired perfume recipe entry."""

import ast
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")
OUT = "/output/entry.txt"

NOTES = (
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedarwood",
)


def run_main():
    return subprocess.run(
        [sys.executable, "-P", "-s", MAIN],
        capture_output=True,
        text=True,
        timeout=30,
    )


def read_output():
    with open(OUT, "rb") as f:
        raw = f.read()
    return raw, raw.decode("utf-8")


def test_output_exists_and_valid_utf8():
    assert run_main().returncode == 0
    assert os.path.exists(OUT)
    raw, text = read_output()
    assert raw.strip(), "output is only whitespace"
    assert 1 <= len(text) <= 1000, f"char count {len(text)} out of range"


def test_all_notes_with_grams():
    _, text = read_output()
    lower = text.lower()
    for note in NOTES:
        assert note in lower, f"missing note: {note}"
        tail = lower.split(note, 1)[1][:40]
        assert re.search(r"\d+(\.\d+)?", tail), f"no gram amount near {note}"


def test_deterministic():
    assert run_main().returncode == 0
    with open(OUT, "rb") as f:
        first = f.read()
    assert run_main().returncode == 0
    with open(OUT, "rb") as f:
        second = f.read()
    assert first == second, "output differs between runs"


def test_stdlib_only():
    with open(MAIN, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    allowed = set(sys.stdlib_module_names)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] in allowed, alias.name
        elif isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] in allowed, node.module


def test_steps_and_safety_present():
    _, text = read_output()
    lower = text.lower()
    assert "macerate" in lower
    assert "14 days" in lower
    assert "patch test" in lower
    assert "24 hours" in lower


if __name__ == "__main__":
    passed = 0
    for name in sorted(n for n in dir() if n.startswith("test_")):
        globals()[name]()
        print("PASS", name)
        passed += 1
    print(f"{passed} tests passed")
