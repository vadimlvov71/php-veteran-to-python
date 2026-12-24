# Interview drill: Python for PHP developers

Ask one question at a time. Grade the answer: what was right, what was missing, what a
real interviewer would ask next. Mix language questions with experience questions, where
a PHP veteran's background is an advantage.

## Language core

1. What is the difference between a `list` and a `tuple`? When would you use each?
2. Mutable vs immutable types: name examples. Why can a `list` not be a `dict` key?
3. What happens here, and how do you fix it: `def add(item, items=[]): items.append(item); return items`?
4. Shallow vs deep copy. What does `b = a` do for a list, compared with PHP arrays?
5. `is` vs `==`. Why does `x is None` work but `x is 1000` is a bug?
6. Explain `*args` and `**kwargs`. What do `/` and `*` mean in a function signature?
7. What is a generator? How does it differ from returning a list? Compare with PHP generators.
8. What is a decorator? Write one that times a function. How is it different from a PHP 8 attribute?
9. What is a context manager? Write one with `contextlib.contextmanager`.
10. Explain the LEGB scope rule and `nonlocal`. Why does `UnboundLocalError` happen?
11. What is the MRO? What does `super()` really call with multiple inheritance?
12. `@staticmethod` vs `@classmethod`. Which one corresponds to PHP's `static::` behaviour?
13. `@dataclass` vs Pydantic `BaseModel`: when to use each?
14. Are type hints enforced at runtime? How do you get type safety comparable to PHP 8?
15. What are `__repr__` and `__str__`? Which one should you always define?

## Concurrency and runtime

16. What is the GIL? Which workloads do threads help with, and which need processes?
    (Mention that free-threaded builds exist since 3.13 but are not the default.)
17. `asyncio`: what is an event loop? What happens if you call a blocking function inside `async def`?
18. WSGI vs ASGI. Where do gunicorn and uvicorn fit?
19. How does the request lifecycle of a Python web app differ from PHP-FPM? What bugs does
    that create? (Global state, leaks, connection pools.)
20. How would you run background jobs in Django or FastAPI? Compare with Laravel queues or
    Symfony Messenger.

## Django and ORM

21. What is the N+1 problem? `select_related` vs `prefetch_related`.
22. When is a QuerySet evaluated? What does QuerySet caching mean?
23. `queryset.update()` vs `obj.save()`: what is skipped?
24. How do migrations work in Django? Compare with Laravel and Doctrine.
25. Active Record vs Data Mapper. Where do Django ORM and SQLAlchemy stand? Which would you
    choose for a domain-heavy service, and why? (A PHP veteran who has used both Eloquent and
    Doctrine can give a strong, experience-based answer here.)
26. How do you make a set of writes atomic in Django? What about `select_for_update`?
27. Signals: when are they useful, and why do many teams avoid them?

## FastAPI

28. How does `Depends` work? How do you provide a database session per request?
29. How does FastAPI validate input and produce OpenAPI docs?
30. Sync `def` vs `async def` path operations: what does FastAPI do with each?

## Experience questions (play to PHP strengths)

31. You are migrating a legacy PHP service to Python. How do you plan it? (Strangler fig,
    shared database period, contract tests, feature parity checks, observability.)
32. Tell us about a performance problem you solved in PHP. How would you approach the same
    problem in Python? (Profiling: `cProfile`, `py-spy`; DB query analysis is the same skill.)
33. What do you miss from PHP in Python, and what do you prefer in Python? (A thoughtful
    answer shows real understanding of both ecosystems.)
34. How do you keep a codebase maintainable when the language has no `private` and no
    runtime type checks? (Conventions, `mypy --strict`, `ruff`, review, tests, module boundaries.)

## Live coding warm-ups

- Group a list of dicts by a key, without and with `itertools.groupby`.
- Count word frequencies in a text, then return the top 3 (`collections.Counter`).
- Flatten a nested list of arbitrary depth (recursion, then a generator).
- Implement an LRU cache by hand, then show `functools.lru_cache`.
- Parse a log file lazily and yield only error lines (generators, `with open`).
