# Tooling: the PHP world → the Python world

| PHP | Python | Note |
|---|---|---|
| Composer | `uv` | Packages, virtual environments and Python versions in one tool |
| `composer.json` | `pyproject.toml` | |
| `composer.lock` | `uv.lock` | |
| `vendor/` | `.venv/` | A virtual environment: one per project |
| `composer require x` | `uv add x` | |
| `composer require --dev x` | `uv add --dev x` | |
| `composer install` | `uv sync` | |
| `vendor/bin/tool` | `uv run tool` | |
| `composer global require` | `uv tool install` | |
| Packagist | PyPI | |
| PSR-4 autoload | packages and `import` | A file is a module, a folder is a package |
| `php script.php` | `uv run script.py` | |
| `php -a`, `artisan tinker` | `python` REPL, `ipython`, `manage.py shell` | |
| `php -S localhost:8000` | `python -m http.server`, `uvicorn app:app --reload` | |
| PHP-FPM + nginx | gunicorn / uvicorn + nginx | |
| `php.ini` | environment variables, app settings | |
| PHPUnit / Pest | `pytest` | A test is a function `test_*` using plain `assert` |
| Mockery, Prophecy | `unittest.mock`, `pytest-mock` | |
| PHP-CS-Fixer, PHP_CodeSniffer | `ruff format`, `ruff check` | |
| PHPStan, Psalm | `mypy`, `pyright` | |
| Rector | `ruff check --fix`, `pyupgrade` | |
| Xdebug | `breakpoint()` (pdb), VS Code debugger | |
| PSR-12 | PEP 8 | `snake_case` for functions and variables, `PascalCase` for classes |
| PHPDoc | docstrings and type hints | |
| `vlucas/phpdotenv` | `python-dotenv`, `pydantic-settings` | |
| Guzzle | `httpx`, `requests` | |
| Carbon | `datetime` + `zoneinfo`, `pendulum` | |
| Monolog | `logging`, `structlog` | |
| Symfony Console | `argparse`, `typer`, `click` | |
| Laravel Collections | comprehensions, `itertools`, `functools` | |
| Faker (PHP) | Faker (Python), `factory_boy` | |
| PsySH | `ipython` | |

## Starting a project

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh   # once
uv init myproject && cd myproject                 # pyproject.toml, main.py, .python-version
uv python pin 3.13                                # or newer; uv downloads it if needed
uv add httpx                                      # runtime dependency
uv add --dev pytest ruff mypy                     # dev dependencies
uv run main.py
uv run pytest
uv run ruff check . && uv run mypy .
```

Do not touch the system Python (`/usr/bin/python3`) and never `sudo pip install`:
the operating system depends on it.

## Minimal quality setup in `pyproject.toml`

```toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "SIM"]   # pycodestyle, pyflakes, isort, bugbear, pyupgrade, simplify

[tool.mypy]
strict = true
```

`ruff` with the `B` (bugbear) rules catches several PHP-habit pitfalls automatically,
for example mutable default arguments (`B006`) and late-binding closures in loops (`B023`).
