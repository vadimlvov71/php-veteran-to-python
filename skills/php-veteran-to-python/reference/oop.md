# OOP: PHP → Python

## A basic class

```php
class User
{
    private static int $count = 0;

    public function __construct(
        public readonly string $name,
        private int $age = 0,
    ) {
        self::$count++;
    }

    public function greet(): string
    {
        return "Hi, {$this->name}";
    }

    public static function count(): int
    {
        return self::$count;
    }
}

$u = new User('Ann', 30);
```

```python
class User:
    count = 0                          # class attribute, like a static property

    def __init__(self, name: str, age: int = 0) -> None:
        self.name = name               # instance attributes are created by assignment
        self._age = age                # leading underscore: "protected" by convention
        User.count += 1

    def greet(self) -> str:
        return f"Hi, {self.name}"

    @classmethod
    def total(cls) -> int:
        return cls.count


u = User("Ann", 30)                    # no `new`
```

## Mapping

| PHP | Python |
|---|---|
| `__construct` | `__init__` |
| `$this` | `self` (explicit first parameter) |
| `static function` | `@staticmethod` (no `cls`) or `@classmethod` (receives the class; respects inheritance like `static::`) |
| `self::` / `static::` | `ClassName.` / `cls.` |
| `parent::__construct()` | `super().__init__()` |
| `extends A` | `class B(A):` |
| `implements I` | subclass an `ABC`, or structural typing with `Protocol` |
| `abstract class`, `abstract function` | `class A(ABC):` with `@abstractmethod` |
| `trait` | mixin class via multiple inheritance: `class B(TimestampsMixin, A):` |
| `final` | `typing.final` (checked by type checkers only) |
| `private` / `protected` | `__x` / `_x`, conventions only |
| `readonly` property | `@property` without a setter, or `@dataclass(frozen=True)` |
| constructor property promotion | `@dataclass` |
| `enum Status: string` | `class Status(StrEnum):` (3.11+) or `class Status(str, Enum):` |
| `instanceof` | `isinstance(obj, Cls)` |
| `$obj::class`, `get_class($obj)` | `type(obj)`, `type(obj).__name__` |
| `clone $obj`, `__clone` | `copy.copy(obj)`, `copy.deepcopy(obj)`, `dataclasses.replace(obj, x=1)` |
| namespaces | modules and packages (a file is a module, a folder is a package) |
| attributes `#[Route('/x')]` | decorators `@route("/x")`; but a decorator runs at definition time and can replace the function, while a PHP attribute is passive metadata read via reflection |
| interfaces with constants | module-level constants or class attributes |
| method chaining returning `$this` | possible, but less idiomatic; prefer keyword arguments |

## Interfaces: ABC vs Protocol

```python
from abc import ABC, abstractmethod
from typing import Protocol


class PaymentGateway(ABC):             # nominal: must subclass explicitly, like `implements`
    @abstractmethod
    def charge(self, cents: int) -> str: ...


class Notifier(Protocol):              # structural: any class with this method fits
    def send(self, to: str, text: str) -> None: ...
```

`Protocol` has no PHP equivalent: a class satisfies it just by having the right methods,
like Go interfaces. The check happens in the type checker, not at runtime.

## Magic methods

| PHP | Python |
|---|---|
| `__toString` | `__str__` (for humans), `__repr__` (for debugging; define this one first) |
| `__get` / `__set` | `__getattr__` (only for missing attributes) / `__setattr__`; prefer `@property` |
| `__call` | `__getattr__` returning a function |
| `__callStatic` | a `@classmethod`, or `__getattr__` on a metaclass (rarely worth it) |
| `__invoke` | `__call__` |
| `__isset` | `__contains__` for `in`; `hasattr()` for attributes |
| `ArrayAccess` | `__getitem__`, `__setitem__`, `__delitem__` |
| `Countable` | `__len__` |
| `IteratorAggregate` / `Iterator` | `__iter__` (often a generator using `yield`) / `__next__` |
| `__destruct` | `__del__`; do not rely on it. For resources use `with` and `__enter__` / `__exit__` |
| `__serialize` / `JsonSerializable` | `__getstate__`; for JSON, `dataclasses.asdict` or Pydantic |
| object comparison `==` | `__eq__`; `<` and sorting need `__lt__` etc. (`functools.total_ordering`) |
| — | `__hash__`, required to use an object as a `dict` key or `set` member |
| — | `__bool__`, controls truthiness of the object |

## @property instead of getters and setters

```python
class Product:
    def __init__(self, price: float) -> None:
        self.price = price             # goes through the setter below

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("price must be non-negative")
        self._price = value


p = Product(10)
p.price = 20                           # looks like a field, runs validation
```

Start with a plain attribute. Add `@property` when logic is needed: callers do not change.
That is why Python code does not have `getPrice()` / `setPrice()`.

## @dataclass instead of DTOs

```python
from dataclasses import dataclass, field


@dataclass(frozen=True)                # frozen: every field is read-only
class Order:
    id: int
    items: list[str] = field(default_factory=list)   # never `items = []`
    total: float = 0.0
```

Generates `__init__`, `__repr__` and `__eq__`. For validating external input (the role of
Laravel Form Requests or Symfony Validator), use Pydantic models.

## Multiple inheritance and MRO

Python allows `class C(A, B)`. Method lookup follows the MRO (method resolution order,
`C.__mro__`), and `super()` follows the MRO, not just the direct parent. Use it for small
mixins, the way you would use traits, and keep hierarchies shallow.
