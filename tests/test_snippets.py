"""Every fenced code block in the docs must at least be valid syntax.

Python blocks are parsed with `ast`; PHP blocks are linted with `php -l` when PHP is available.
"""

import ast
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = sorted([*ROOT.glob("skills/**/*.md"), *ROOT.glob("examples/*.md"), ROOT / "README.md"])
FENCE = re.compile(r"^```(\w+)\n(.*?)^```", re.MULTILINE | re.DOTALL)


def code_blocks(language: str) -> list[tuple[str, str]]:
    blocks = []
    for doc in DOCS:
        text = doc.read_text(encoding="utf-8")
        for match in FENCE.finditer(text):
            if match.group(1) == language:
                line = text.count("\n", 0, match.start()) + 1
                blocks.append((f"{doc.relative_to(ROOT)}:{line}", match.group(2)))
    return blocks


PYTHON_BLOCKS = code_blocks("python")
PHP_BLOCKS = code_blocks("php")


def test_docs_contain_code() -> None:
    assert len(PYTHON_BLOCKS) >= 10
    assert len(PHP_BLOCKS) >= 3


@pytest.mark.parametrize(("where", "code"), PYTHON_BLOCKS, ids=[w for w, _ in PYTHON_BLOCKS])
def test_python_block_is_valid_syntax(where: str, code: str) -> None:
    ast.parse(code, filename=where)


@pytest.mark.skipif(shutil.which("php") is None, reason="php is not installed")
@pytest.mark.parametrize(("where", "code"), PHP_BLOCKS, ids=[w for w, _ in PHP_BLOCKS])
def test_php_block_is_valid_syntax(where: str, code: str, tmp_path: Path) -> None:
    source = tmp_path / "snippet.php"
    source.write_text("<?php\n" + code, encoding="utf-8")
    result = subprocess.run(["php", "-l", str(source)], capture_output=True, text=True)
    assert result.returncode == 0, f"{where}\n{result.stdout}{result.stderr}"


@pytest.mark.skipif(shutil.which("php") is None, reason="php is not installed")
def test_php_behaviour_claims() -> None:
    result = subprocess.run(
        ["php", str(ROOT / "tests" / "php_claims.php")], capture_output=True, text=True
    )
    assert result.returncode == 0, result.stdout + result.stderr
