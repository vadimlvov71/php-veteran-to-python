"""Executable proof of the Python behaviour claimed in reference/pitfalls.md and basics.md.

Test names carry the pitfall number from pitfalls.md, so a failing test points at the text
that needs fixing.
"""

import sys
from datetime import datetime, timezone
from decimal import ROUND_HALF_UP, Decimal

import pytest


def test_01_assignment_does_not_copy() -> None:
    a = [1]
    b = a
    b.append(2)
    assert a == [1, 2]
    assert a is b


def test_02_multiplied_nested_list_shares_inner_list() -> None:
    grid = [[0] * 3] * 3
    grid[0][0] = 1
    assert grid == [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
    fixed = [[0] * 3 for _ in range(3)]
    fixed[0][0] = 1
    assert fixed == [[1, 0, 0], [0, 0, 0], [0, 0, 0]]


def test_03_mutable_default_is_shared() -> None:
    def add(item: int, items: list[int] = []) -> list[int]:  # noqa: B006 - the pitfall itself
        items.append(item)
        return items

    add(1)
    assert add(2) == [1, 2]


def test_04_strings_are_immutable() -> None:
    s = "abc"
    with pytest.raises(TypeError):
        s[0] = "X"  # type: ignore[index]


def test_05_in_place_methods_return_none() -> None:
    a = [3, 1, 2]
    assert a.sort() is None  # type: ignore[func-returns-value]
    assert a == [1, 2, 3]


def test_06_truthiness() -> None:
    assert bool("0") is True
    assert bool("0.0") is True
    for falsy in ("", 0, 0.0, None, False, [], {}, set(), ()):
        assert not falsy


def test_07_equality_never_coerces() -> None:
    assert (1 == "1") is False  # type: ignore[comparison-overlap]
    assert ("10" == "1e1") is False
    assert 1 == 1.0
    assert True == 1  # noqa: E712


def test_08_true_and_one_are_the_same_key() -> None:
    d = {1: "a", True: "b"}  # noqa: F601
    assert d == {1: "b"}
    assert len(d) == 1


def test_10_and_or_return_operands() -> None:
    assert ([] or "x") == "x"
    assert (0 and 5) == 0
    count = 0
    assert (count or 10) == 10


def test_11_floor_division_and_modulo() -> None:
    assert -7 // 2 == -4
    assert -7 % 3 == 2


def test_12_round_half_to_even() -> None:
    assert round(2.5) == 2
    assert round(3.5) == 4
    assert Decimal("2.5").quantize(Decimal("1"), rounding=ROUND_HALF_UP) == Decimal("3")


def test_13_no_implicit_conversion() -> None:
    with pytest.raises(ValueError):
        int("12abc")
    with pytest.raises(TypeError):
        "5" + 3  # type: ignore[operator]


def test_14_missing_key_or_index_raises() -> None:
    with pytest.raises(KeyError):
        {}["missing"]
    with pytest.raises(IndexError):
        [][100]


def test_15_iterating_dict_yields_keys() -> None:
    assert list({"a": 1, "b": 2}) == ["a", "b"]


def test_16_mutating_while_iterating() -> None:
    items = [0, 0, 5]
    for v in items:
        if v == 0:
            items.remove(v)
    assert items == [0, 5]  # one zero was skipped

    d = {"a": 1}
    with pytest.raises(RuntimeError):
        for _ in d:
            d["b"] = 2


def test_18_assignment_makes_name_local() -> None:
    namespace: dict[str, object] = {}
    exec(
        "x = 1\n"
        "def read(): return x\n"
        "def broken():\n"
        "    print(x)\n"
        "    x = 2\n",
        namespace,
    )
    assert namespace["read"]() == 1  # type: ignore[operator]
    with pytest.raises(UnboundLocalError):
        namespace["broken"]()  # type: ignore[operator]


def test_19_closures_capture_variables() -> None:
    late = [lambda: i for i in range(3)]  # noqa: B023
    assert [f() for f in late] == [2, 2, 2]
    bound = [lambda i=i: i for i in range(3)]
    assert [f() for f in bound] == [0, 1, 2]


def test_20_no_overloading() -> None:
    def f(a: int) -> str:
        return "first"

    def f(a: int, b: int = 0) -> str:  # type: ignore[no-redef]  # noqa: F811
        return "second"

    assert f(1) == "second"


def test_21_type_hints_are_not_enforced() -> None:
    def double(x: int) -> int:
        return x * 2

    assert double("ab") == "abab"  # type: ignore[arg-type]


def test_22_class_body_attribute_is_shared() -> None:
    class Cart:
        items: list[int] = []

    Cart().items.append(1)
    assert Cart().items == [1]


def test_24_double_underscore_is_name_mangling() -> None:
    class Account:
        def __init__(self) -> None:
            self.__secret = 42

    acc = Account()
    assert not hasattr(acc, "__secret")
    assert acc._Account__secret == 42  # type: ignore[attr-defined]


def test_30_naive_and_aware_datetimes_do_not_compare() -> None:
    with pytest.raises(TypeError):
        datetime.now() < datetime.now(timezone.utc)  # noqa: B015, DTZ005


def test_31_match_bare_name_captures_everything() -> None:
    status = "paid"
    expected = "new"

    def check(value: str) -> str:
        match value:
            case expected:  # noqa: F841 - capture pattern, not a comparison
                return "matched"

    assert check(status) == "matched"
    assert expected == "new"


# basics.md

def test_basics_strings() -> None:
    assert "abc".find("x") == -1
    assert len("привет") == 6
    assert len("привет".encode()) == 12
    assert ", ".join(["a", "b"]) == "a, b"
    x = 5
    assert f"{x=}" == "x=5"


def test_basics_collections() -> None:
    from collections import Counter

    assert list(range(1, 4)) == [1, 2, 3]
    assert {"a": 1} | {"b": 2} == {"a": 1, "b": 2}
    assert dict.fromkeys(["a", "b"], 0) == {"a": 0, "b": 0}
    assert Counter(["x", "y", "x"])["x"] == 2
    first, *rest = [1, 2, 3]
    assert (first, rest) == (1, [2, 3])
    rows = [{"id": 7, "name": "Ann"}]
    assert {r["id"]: r for r in rows} == {7: {"id": 7, "name": "Ann"}}


@pytest.mark.skipif(sys.version_info < (3, 12), reason="itertools.batched is 3.12+")
def test_basics_batched() -> None:
    from itertools import batched  # type: ignore[attr-defined]

    assert list(batched([1, 2, 3, 4, 5], 2)) == [(1, 2), (3, 4), (5,)]
