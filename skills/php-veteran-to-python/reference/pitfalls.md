# Pitfalls for PHP developers

Selected for one property: the code looks like PHP but behaves differently.
Each entry says what happens and what to do instead. ORM-specific pitfalls are in
[orm.md](orm.md).

## Data and assignment

1. **Assignment does not copy.** PHP copies arrays on assignment and when passing them to
   a function (copy-on-write). In Python `b = a` gives two names for the same list:
   `b.append(1)` changes `a` too, and a function can modify the list you passed in.
   Copy explicitly: `a.copy()`, `list(a)`, `a[:]`, and `copy.deepcopy(a)` for nested data.
2. **`[[0] * 3] * 3`** creates three references to one inner list. Use
   `[[0] * 3 for _ in range(3)]`.
3. **Mutable default arguments.** `def f(items=[])` creates the list once, when the function
   is defined, and shares it across calls. Use `def f(items=None)` and
   `if items is None: items = []`.
4. **Strings are immutable.** `$s[0] = 'X'` has no Python equivalent: `s = 'X' + s[1:]`.
   Building a string with `+=` in a loop is slow; collect parts and `''.join(parts)`.
5. **`a = a.sort()` sets `a` to `None`.** Methods that mutate in place (`sort`, `append`,
   `reverse`, `extend`, `update`) return `None`.

## Comparisons and truthiness

6. **`"0"` is truthy.** PHP treats `"0"` as false. In Python only `""`, `0`, `0.0`, `None`,
   `False` and empty containers (`[]`, `{}`, `set()`, `()`) are falsy.
7. **`==` never coerces types.** `1 == "1"` is `False`, `"10" == "1e1"` is `False`.
   Python `==` behaves like PHP `===` for scalars. But `1 == 1.0` and `True == 1` are `True`.
8. **`True` and `1` are the same `dict` key**: `{1: 'a', True: 'b'}` is `{1: 'b'}`.
   (PHP has a cousin of this: keys `"1"` and `1` collide.)
9. **`is` is identity, not strict equality.** Use it only with `None`, `True`, `False`.
   `a is b` on numbers or strings sometimes works by accident (small-int cache, interning);
   never rely on it.
10. **`and` / `or` return an operand**, not a `bool`: `[] or "x"` is `"x"`, `0 and 5` is `0`.
    Handy for defaults, but `count or 10` also replaces a legitimate `0`.

## Numbers

11. **`//` and `%` floor towards negative infinity**: `-7 // 2 == -4`, `-7 % 3 == 2`.
    PHP gives `intdiv(-7, 2) == -3` and `-7 % 3 == -1`.
12. **`round(2.5) == 2`.** Python rounds half to even (banker's rounding); PHP rounds half up
    (`round(2.5) == 3`). For money use `decimal.Decimal` with `ROUND_HALF_UP`.
13. **No implicit conversion.** `int("12abc")` raises `ValueError`; PHP's `(int)"12abc"`
    gives `12`. `"5" + 3` raises `TypeError`; PHP gives `8`.

## Dicts and lists

14. **A missing key raises.** `d['missing']` raises `KeyError`, `a[100]` raises `IndexError`.
    PHP emits a warning and returns `null`. Use `d.get('k')`, `'k' in d`, `collections.defaultdict`.
15. **Iterating a `dict` yields keys**, not values. Use `d.items()` for pairs, `d.values()` for values.
16. **Mutating a collection while iterating over it.** PHP's `foreach` iterates over a copy.
    In Python, removing from a list during iteration skips elements, and changing a dict's
    size raises `RuntimeError`. Iterate over a copy (`for x in list(a):`) or build a new collection.
17. **`list` and `dict` are different types.** There is no "array that is both". A JSON array
    becomes a `list`, a JSON object becomes a `dict`, and `[]` vs `{}` matters.

## Functions and scope

18. **Globals are readable without `global`**, but assigning to a name anywhere in a function
    makes it local for the whole function, so reading it before the assignment raises
    `UnboundLocalError`. In PHP, globals are invisible inside functions altogether.
19. **Closures capture variables, not values.** PHP `use ($x)` and arrow functions copy the
    value. In Python `[lambda: i for i in range(3)]` returns three functions that all give `2`.
    Bind the value with a default: `lambda i=i: i`. To reassign an outer variable, use `nonlocal`.
20. **No overloading.** A second `def f` with the same name silently replaces the first.

## Types

21. **Type hints are not enforced at runtime.** In PHP 7+, `function f(int $x)` throws
    `TypeError` when called with an array. In Python `def f(x: int)` accepts anything; only a
    static checker (`mypy`, `pyright`) or a library such as Pydantic validates types.
    Without one, hints are documentation.

## Classes

22. **Attributes declared in the class body are shared by all instances.**
    `class A: items = []` gives one list for every object, unlike PHP property defaults,
    which are per instance. Create mutable attributes in `__init__`: `self.items = []`.
23. **`self` is explicit**: it is the first parameter of every method, and fields are always
    accessed as `self.x`. A bare `x` is a local variable, not `$this->x`.
24. **No `private` / `protected`.** `_name` is a "do not touch" convention; `__name` triggers
    name mangling (`_Class__name`), not real privacy.
25. **No `new`.** `user = User()`. Forgetting the parentheses, `user = User`, binds the class itself.

## Modules and runtime

26. **Indentation is syntax.** Mixing tabs and spaces raises `TabError`. Use 4 spaces.
27. **Your file name can shadow a module.** A local `json.py` or `random.py` breaks
    `import json` for everything in that folder.
28. **A module runs once, on first import.** It is not lazy autoloading like PSR-4.
    Circular imports are a common error when coming from autoloaded PHP.
29. **Long-running processes.** PHP-FPM throws away all state after every request. A Python
    web worker (Django, FastAPI) lives for thousands of requests: module-level variables and
    class attributes survive between requests and between users. Leaks and cross-request
    data bleed are real risks.
30. **Naive datetimes.** `datetime.now()` has no time zone. Use `datetime.now(timezone.utc)`;
    comparing naive and aware datetimes raises `TypeError`.
31. **Python `match` is not PHP `match`.** It is a statement, not an expression (it returns
    nothing), it matches structure, and a bare name in `case x:` is a capture pattern that
    matches everything and binds it. The default branch is `case _:`. To compare against a
    constant, use a dotted name (`case Status.PAID:`) or a literal.
32. **No `exit` at the end of the request.** `sys.exit()` in a web view raises `SystemExit`
    inside a long-running worker. Return a response or raise an HTTP exception instead.
