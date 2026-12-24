# Contributing

The most valuable contributions are **pitfalls**: places where a PHP habit produces wrong
Python code that still runs, or fails in a confusing way.

## Adding a pitfall

Add it to the matching section of
[skills/php-veteran-to-python/reference/pitfalls.md](skills/php-veteran-to-python/reference/pitfalls.md)
(or [orm.md](skills/php-veteran-to-python/reference/orm.md) for ORM behaviour). A good entry:

- names the trap in bold, in one line;
- says what PHP does and what Python does;
- gives the correct Python form;
- has been verified by running the code on Python 3.12+ (and PHP 8, if it states PHP behaviour).

Keep it short: 2-4 sentences. If it needs more, it is probably a lesson topic.

## Other changes

- Mapping tables (`basics.md`, `oop.md`, `tooling.md`, `frameworks.md`): add rows; keep the
  existing column format.
- `SKILL.md`: changes to the teaching method; explain the reason in the pull request.
- Write in English, in plain language. Many readers are not native English speakers.

## Tests

Every pitfall should have a test in [tests/test_pitfalls.py](tests/test_pitfalls.py) named after its
number, and every PHP behaviour you claim should be checked in [tests/php_claims.php](tests/php_claims.php).

```bash
uv run pytest           # Python claims + syntax of every code block
php tests/php_claims.php
```

## Pull requests

One topic per pull request. Describe what you verified and how.
