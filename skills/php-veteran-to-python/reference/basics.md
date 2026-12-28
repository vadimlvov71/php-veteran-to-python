# Basics: PHP → Python

## Syntax

| PHP | Python | Note |
|---|---|---|
| `$x = 1;` | `x = 1` | No `$`, no `;`. Blocks are defined by indentation (4 spaces) |
| `null` | `None` | Test with `x is None`, not `x == None` |
| `true` / `false` | `True` / `False` | Capitalized. `bool` is a subclass of `int`: `True + True == 2` |
| `echo $x;` | `print(x)` | |
| `var_dump($x)` / `dd($x)` | `print(repr(x))`, `pprint(x)`, `breakpoint()` | `breakpoint()` drops into the pdb debugger |
| `"Hi $name"` | `f"Hi {name}"` | Any expression inside: `f"{price * 1.2:.2f}"`, `f"{x=}"` for debugging |
| `'a' . 'b'` | `'a' + 'b'` | `"a" + 1` is a `TypeError`; use `"a" + str(1)` |
| `$a ? $b : $c` | `b if a else c` | Different order |
| `$a ?: $b` | `a or b` | `or` returns an operand, not a `bool` |
| `$a ?? $b` | `a if a is not None else b`, `d.get(k, b)` | No `??` operator |
| `$obj?->name` | `getattr(obj, "name", None)` or an explicit check | No nullsafe operator |
| `$i++` | `i += 1` | No `++` |
| `&&` `\|\|` `!` | `and` `or` `not` | |
| `===` | `==` | `==` never converts between unrelated types: `1 == "1"` is `False`. Numbers compare by value across numeric types: `1 == 1.0 == True` |
| `<=>` | no operator | Sorting uses `key=` functions instead of comparators |
| `intdiv(7, 2)` | `7 // 2` | `-7 // 2 == -4` (floors), but `intdiv(-7, 2) == -3` |
| `2 ** 10` | `2 ** 10` | `int` is arbitrary precision; there is no `PHP_INT_MAX` |
| `// comment`, `/* */` | `# comment` | A `"""docstring"""` documents a module, class or function |
| `define('X', 1)`, `const X = 1` | `X = 1` | Constants are a naming convention only (`typing.Final` for checkers) |

## Arrays

PHP has one `array` for everything. Python has four types:

| Need | Python | PHP analogue |
|---|---|---|
| Ordered sequence | `list`: `[1, 2, 3]` | `[1, 2, 3]` |
| Immutable sequence, record | `tuple`: `(1, 2)` | none (often used to return several values) |
| Key → value | `dict`: `{"a": 1}` | `['a' => 1]` |
| Unique values | `set`: `{1, 2}` | `array_unique`, `array_flip` tricks |

`dict` preserves insertion order (guaranteed since 3.7), like PHP arrays.

| PHP | Python |
|---|---|
| `$a[] = $x` | `a.append(x)` |
| `array_push($a, ...$xs)` | `a.extend(xs)` |
| `array_pop`, `array_shift` | `a.pop()`, `a.pop(0)` (slow; use `collections.deque`) |
| `count($a)` | `len(a)` |
| `in_array($x, $a)` | `x in a` |
| `array_search($x, $a)` | `a.index(x)` (raises `ValueError` if missing) |
| `isset($d['k'])`, `array_key_exists` | `'k' in d` |
| `$d['k'] ?? 'def'` | `d.get('k', 'def')` |
| `unset($d['k'])` | `del d['k']`, `d.pop('k', None)` |
| `array_merge($a, $b)` (lists) | `a + b`, `[*a, *b]` |
| `array_merge($d1, $d2)` (maps) | `d1 \| d2`, `{**d1, **d2}` |
| `array_map(fn($x) => $x * 2, $a)` | `[x * 2 for x in a]` |
| `array_filter($a, fn($x) => $x > 0)` | `[x for x in a if x > 0]` |
| `array_keys($d)`, `array_values($d)` | `list(d)`, `list(d.values())` |
| `foreach ($d as $k => $v)` | `for k, v in d.items():` |
| `foreach ($a as $i => $v)` | `for i, v in enumerate(a):` |
| `array_slice($a, 1, 3)` | `a[1:4]` |
| `array_reverse($a)` | `a[::-1]`, `reversed(a)` |
| `implode(', ', $a)` | `', '.join(a)` (a method of the separator; items must be strings) |
| `explode(',', $s)` | `s.split(',')` |
| `sort($a)` | `a.sort()` (in place, returns `None`) or `sorted(a)` (new list) |
| `usort($a, fn($x, $y) => $x->age <=> $y->age)` | `a.sort(key=lambda x: x.age)` |
| `array_sum`, `max`, `min` | `sum`, `max`, `min` |
| `range(1, 10)` | `range(1, 11)` (end is exclusive) |
| `[$a, $b] = $arr` | `a, b = arr`; `first, *rest = arr` |
| `array_combine($k, $v)` | `dict(zip(k, v))` |
| `array_column($rows, 'name')` | `[r['name'] for r in rows]` |
| `array_column($rows, null, 'id')` | `{r['id']: r for r in rows}` |
| `array_count_values($a)` | `collections.Counter(a)` |
| `array_chunk($a, 3)` | `itertools.batched(a, 3)` (3.12+) |
| `array_fill_keys($k, 0)` | `dict.fromkeys(k, 0)` |
| Laravel `collect($a)->groupBy('x')` | `itertools.groupby` (on sorted data), or a `defaultdict(list)` loop |

## Strings

Most PHP string functions are methods in Python:

| PHP | Python |
|---|---|
| `trim`, `ltrim`, `rtrim` | `s.strip()`, `s.lstrip()`, `s.rstrip()` |
| `strtolower`, `strtoupper`, `ucfirst` | `s.lower()`, `s.upper()`, `s.capitalize()` |
| `str_replace('a', 'b', $s)` | `s.replace('a', 'b')` |
| `str_contains($s, 'x')` | `'x' in s` |
| `str_starts_with`, `str_ends_with` | `s.startswith()`, `s.endswith()` (accept a tuple of options) |
| `substr($s, 1, 3)` | `s[1:4]` |
| `strpos($s, 'x')` | `s.find('x')` (returns `-1`, not `false`) or `s.index('x')` (raises) |
| `strlen`, `mb_strlen` | `len(s)` counts code points; `len(s.encode())` counts bytes |
| `str_pad` | `s.ljust()`, `s.rjust()`, `s.center()`, `s.zfill()` |
| `sprintf('%05.2f', $x)` | `f"{x:05.2f}"` |
| `number_format($x, 2)` | `f"{x:,.2f}"` |
| `str_repeat('-', 10)` | `'-' * 10` |
| `nl2br`, `htmlspecialchars` | `html.escape()`; templates escape automatically |
| `preg_match`, `preg_replace` | `re.search`, `re.sub` (raw strings: `r"\d+"`) |
| `json_encode`, `json_decode($s, true)` | `json.dumps`, `json.loads` |
| heredoc `<<<EOT` | triple-quoted string `"""..."""`, `textwrap.dedent` |

## Functions

| PHP | Python |
|---|---|
| `function f(int $a, string $b = 'x'): bool` | `def f(a: int, b: str = 'x') -> bool:` |
| `f(b: 'y', a: 1)` | `f(b='y', a=1)` |
| `function f(...$args)` | `def f(*args)` |
| named variadics | `def f(**kwargs)` (keyword arguments as a `dict`) |
| `f(...$arr)` | `f(*arr)`, `f(**d)` |
| — | `def f(a, /, b, *, c)`: `a` positional-only, `c` keyword-only |
| `fn($x) => $x * 2` | `lambda x: x * 2` (a single expression only) |
| `function () use ($x) { ... }` | nested `def`; sees outer variables automatically |
| `global $x` | reading globals needs nothing; assigning needs `global x` |
| `static $count` inside a function | none; use a closure, a class, or `functools.cache` |
| `strlen(...)` (first-class callable, 8.1) | `len`: functions are ordinary objects |
| `callable` type | `collections.abc.Callable[[int], str]` |

## Exceptions

| PHP | Python |
|---|---|
| `try {} catch (E $e) {} finally {}` | `try: ... except E as e: ... finally: ...` |
| `throw new E('msg')` | `raise E('msg')` |
| `catch (A \| B $e)` | `except (A, B) as e:` |
| — | `else:` runs when no exception was raised |
| `throw new E('msg', previous: $e)` | `raise E('msg') from e` |
| `Exception` / `Throwable` | `Exception` / `BaseException` (subclass `Exception` for your own) |
| warnings, notices, `false` returns | exceptions: `KeyError`, `IndexError`, `ValueError`, `TypeError`, `ZeroDivisionError` |
| `@` error suppression | `contextlib.suppress(SomeError)` (explicit, typed) |
