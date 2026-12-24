# Sample lesson: lists and the copy you did not make

This is what a lesson from the skill looks like (topic 4 of the curriculum).
The learner typed: `/php-veteran-to-python lists`.

---

## In PHP

```php
function addDiscountLine(array $lines): array
{
    $lines[] = ['sku' => 'DISCOUNT', 'price' => -10];
    return $lines;
}

$cart = [['sku' => 'A1', 'price' => 100]];
$preview = addDiscountLine($cart);

echo count($cart);     // 1: the function got its own copy
echo count($preview);  // 2
```

You never had to think about it: PHP arrays have value semantics.

## Literal Python

```python
def add_discount_line(lines):
    lines.append({"sku": "DISCOUNT", "price": -10})
    return lines


cart = [{"sku": "A1", "price": 100}]
preview = add_discount_line(cart)

print(len(cart))       # 2  <- the cart changed
print(len(preview))    # 2
print(preview is cart) # True: one list, two names
```

Nothing was copied. `lines` inside the function is the same list object as `cart`.

## Idiomatic Python

```python
def with_discount_line(lines: list[dict]) -> list[dict]:
    return [*lines, {"sku": "DISCOUNT", "price": -10}]
```

Build and return a new list instead of mutating the argument. The name says so too:
`with_...` returns a new value, a verb like `add_...` suggests mutation in place. If a function
does mutate its argument, the Python convention is to return `None`, as `list.sort()` does,
so nobody mistakes it for a copy.

## Pitfalls

1. **`b = a` is not a copy.** Use `a.copy()`, `list(a)` or `a[:]`.
2. **`.copy()` is shallow.** The dicts inside are still shared: changing
   `copy[0]["price"]` changes the original too. Use `copy.deepcopy()` for nested data.
3. **Mutable default arguments.** `def f(lines=[])` shares one list across all calls.
   Use `None` as the default.
4. **`[[]] * 3` is three references to one list.** Use `[[] for _ in range(3)]`.

## Exercise

Create `~/python-learn/04-lists/task.py`:

1. Write `apply_coupon(cart, percent)` that returns a new cart with each price reduced,
   and prove with `assert` that the original cart, including its nested dicts, is unchanged.
2. Write `remove_free_items(cart)` that removes items with price `0`. First write it the
   "PHP way" with a `for` loop and `remove()`, run it on `[0, 0, 5]`, and explain the result.
   Then fix it.

When you are done, say "check exercise 04".
