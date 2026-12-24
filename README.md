# php-veteran-to-python

[![verify](https://github.com/vadimlvov71/php-veteran-to-python/actions/workflows/verify.yml/badge.svg)](https://github.com/vadimlvov71/php-veteran-to-python/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**A Claude skill that teaches Python to experienced PHP developers by contrast with what they already know.**

You have shipped PHP for years. You know HTTP, SQL, OOP, testing, queues and production
incidents. Beginner Python courses waste your time on what a loop is, and skip the part that
actually hurts: code that looks exactly like PHP and behaves differently.

This skill turns Claude into a senior colleague who knows both worlds. Every lesson goes:

1. **In PHP**: the code you would write without thinking.
2. **Literal Python**: the same code, line by line, "with a PHP accent".
3. **Idiomatic Python**: how a Python developer writes it, and why.
4. **Pitfalls**: where your PHP habits break here.
5. **Exercise**: a short task that forces you to use exactly what differs. Claude reviews it.

See a full [sample lesson](examples/sample-lesson.md).

## What is inside

| | |
|---|---|
| **21-topic curriculum** | From `uv` and truthiness to Django, FastAPI and ORMs, each topic anchored to a PHP contrast |
| **32 pitfalls** | `"0"` is truthy, `round(2.5) == 2`, `-7 % 3 == 2`, assignment does not copy, type hints are not enforced, long-running workers keep state between requests... ([full list](skills/php-veteran-to-python/reference/pitfalls.md)) |
| **Eloquent and Doctrine → Django ORM and SQLAlchemy** | Active Record vs Data Mapper, the encapsulation critique of Eloquent, unit of work, identity map, the same domain rule in all four ORMs ([orm.md](skills/php-veteran-to-python/reference/orm.md)) |
| **Laravel and Symfony → Django and FastAPI** | Request lifecycle, DI container vs `Depends`, Form Requests vs Pydantic, queues, admin, migrations ([frameworks.md](skills/php-veteran-to-python/reference/frameworks.md)) |
| **PHP → Python cheat sheets** | Every common `array_*` and string function, OOP and magic methods, Composer/PHPUnit/PHPStan equivalents |
| **Code review** | Run your exercise, point out "PHP accent" line by line, log the pitfalls you hit |
| **Interview drill** | 34 questions, graded one by one, including ones where PHP experience is your advantage |
| **Progress tracking** | A `PROGRESS.md` in your practice folder: profile, completed topics, mistakes to revisit |

**Every claim is tested.** CI runs each pitfall as a test on Python 3.12 and 3.13, checks the
contrasting PHP behaviour on PHP 8.3, and syntax-checks every Python and PHP code block in the docs
([tests/](tests/)).

The skill adapts to you: a Symfony developer gets Doctrine and DI comparisons, a Laravel
developer gets Eloquent and facades. It replies in the language you write in.

### The core idea, in one table

| Pattern | PHP | Python |
|---|---|---|
| Active Record | Eloquent (Laravel) | Django ORM |
| Data Mapper + Unit of Work | Doctrine (Symfony) | SQLAlchemy |

If you came from Laravel, Django will feel familiar. If you came from Symfony, FastAPI with
SQLAlchemy will. Your architectural experience transfers; the skill shows you where.

## Install

### Claude Code, as a plugin

```
/plugin marketplace add vadimlvov71/php-veteran-to-python
/plugin install php-veteran-to-python@vadimlvov71
```

### Claude Code, manually

```bash
git clone https://github.com/vadimlvov71/php-veteran-to-python.git
cp -r php-veteran-to-python/skills/php-veteran-to-python ~/.claude/skills/
```

### Claude apps (claude.ai, desktop)

Zip the `skills/php-veteran-to-python` folder and upload it as a custom skill in Settings.

## Use

Just talk to Claude:

- "Next Python lesson" or `/php-veteran-to-python`
- "Lesson on dicts"
- "How do I do `array_column($rows, null, 'id')` in Python?"
- "Compare Doctrine and Django ORM"
- "Where is the service container in FastAPI?"
- "Check my exercise 04"
- "Prepare me for a Python interview"

The first session asks three questions (your PHP background, your goal, your practice folder)
and creates `PROGRESS.md` there.

## Curriculum

1. Setup: `uv`, REPL, `pyproject.toml`
2. Types, `None`, truthiness, comparisons
3. Strings
4. `list` and `tuple`
5. `dict` and `set`
6. Control flow and `match`
7. Slicing, unpacking, comprehensions
8. Functions, closures, scope
9. Modules and packages
10. Exceptions and `with`
11. Classes
12. Special methods
13. Dataclasses, enums, type hints, protocols
14. Iterators and generators
15. Decorators
16. Files, `pathlib`, `json`, `datetime`
17. Standard library power tools
18. `pytest`, `ruff`, `mypy`
19. Concurrency: threads, processes, `asyncio`, the GIL
20. Web: Django and FastAPI
21. ORM: Django ORM and SQLAlchemy

Examples target Python 3.12+.

## Contributing

Hit a PHP habit that bit you in Python? That is exactly what this skill collects.
See [CONTRIBUTING.md](CONTRIBUTING.md).

## Author

Vadim Podolyan, PHP developer since PHP 4 (Laravel, Symfony), now adding Python and Go.
[GitHub](https://github.com/vadimlvov71)

## License

[MIT](LICENSE)
