# ORM: Eloquent and Doctrine → Django ORM and SQLAlchemy

The key fact for a PHP developer: **the two PHP camps map onto the two Python camps.**

| Pattern | PHP | Python |
|---|---|---|
| Active Record | Eloquent (Laravel) | Django ORM |
| Data Mapper + Unit of Work | Doctrine (Symfony) | SQLAlchemy (FastAPI, Flask, standalone) |

A Laravel developer will feel at home in Django. A Symfony developer will feel at home
with SQLAlchemy. The architectural arguments from PHP carry over almost unchanged.

## The two patterns

**Active Record.** A model object is a row. It knows how to load and save itself
(`$user->save()`, `user.save()`). The class is coupled to the table and to the framework.
Fast to write, ideal for CRUD, harder to keep a rich domain model clean.

**Data Mapper.** Entities are plain objects that know nothing about the database. A separate
layer (Doctrine's `EntityManager`, SQLAlchemy's `Session`) maps them to tables, tracks
changes (unit of work), and guarantees one object per row per session (identity map).
More concepts to learn, but the domain model stays independent of persistence.

## Encapsulation: the Eloquent criticism

The standard Symfony-side criticism of Eloquent, and why it matters:

1. **Attributes are not properties.** Eloquent stores columns in an internal `$attributes`
   array exposed through `__get`/`__set`. A model has no declared fields, so there is
   nowhere to enforce invariants: any code anywhere can do `$order->total = -5`.
2. **Persistence is public API.** `save()`, `delete()`, `update()`, `Order::where()` are
   available to every caller: controllers, views, jobs. Nothing forces state changes to go
   through domain methods.
3. **Schema is implicit.** Columns come from the database at runtime. IDEs and static
   analysis need helpers (`laravel-ide-helper`, Larastan) to know what fields exist.
4. **Mass assignment.** `Order::create($request->all())` is safe only because of
   `$fillable`/`$guarded`, a framework-level patch for the missing encapsulation.
5. **Framework coupling.** The domain class extends `Model`; unit-testing it without the
   framework and usually a database is awkward.

Doctrine answers each point: private typed properties, behaviour methods that guard
invariants, no persistence methods on the entity, explicit mapping, entities that are plain
PHP objects you can `new` in a unit test.

The fair counterpoint: Eloquent trades purity for speed of delivery, and for CRUD-heavy apps
that trade is often right. Interviewers like candidates who can argue both sides.

### What changes in Python

Python has **no private members at all**. `_total` is a convention, `__total` is name
mangling, both are reachable. So even with SQLAlchemy you cannot get Doctrine-level
enforcement from the language. In Python, encapsulation is a team discipline: underscore
names, behaviour methods, a service layer, code review, and type checkers.

Django sits in an interesting middle position:

- Runtime is Active Record like Eloquent: `order.save()`, `Order.objects.filter(...)`,
  public mutable fields.
- But **fields are declared explicitly** on the class, like Doctrine mapping. The schema
  lives in code, type checkers (with `django-stubs`) know every field, and
- **migrations are generated** from model changes (`makemigrations`), like
  `doctrine:migrations:diff`, not hand-written like Laravel's.

## Same task in four ORMs

An order may be marked as paid only when it is new.

### Eloquent

```php
class Order extends Model
{
    protected $fillable = ['total'];
    protected $casts = ['status' => OrderStatus::class];

    public function markPaid(): void
    {
        if ($this->status !== OrderStatus::New) {
            throw new DomainException('Only new orders can be paid');
        }
        $this->status = OrderStatus::Paid;
        $this->save();
    }
}

$order = Order::findOrFail($id);
$order->markPaid();
$order->status = OrderStatus::Paid;   // also allowed: the invariant is bypassable
$order->save();
```

### Doctrine

```php
#[ORM\Entity(repositoryClass: OrderRepository::class)]
class Order
{
    #[ORM\Id, ORM\GeneratedValue, ORM\Column]
    private ?int $id = null;

    #[ORM\Column(enumType: OrderStatus::class)]
    private OrderStatus $status = OrderStatus::New;

    public function markPaid(): void
    {
        if ($this->status !== OrderStatus::New) {
            throw new DomainException('Only new orders can be paid');
        }
        $this->status = OrderStatus::Paid;   // no save(): the entity knows no database
    }
}

$order = $em->find(Order::class, $id);
$order->markPaid();
$em->flush();                             // unit of work computes and writes the change set
```

### Django ORM

```python
from django.db import models


class Order(models.Model):
    class Status(models.TextChoices):
        NEW = "new"
        PAID = "paid"

    status = models.CharField(max_length=10, choices=Status.choices, default=Status.NEW)
    total = models.DecimalField(max_digits=10, decimal_places=2)

    def mark_paid(self) -> None:
        if self.status != self.Status.NEW:
            raise ValueError("Only new orders can be paid")
        self.status = self.Status.PAID
        self.save(update_fields=["status"])


order = Order.objects.get(pk=order_id)
order.mark_paid()
order.status = Order.Status.PAID          # also allowed, exactly like Eloquent
```

### SQLAlchemy 2.0

```python
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    _status: Mapped[str] = mapped_column("status", String(10), default="new")

    @property
    def status(self) -> str:              # read-only from outside, by convention
        return self._status

    def mark_paid(self) -> None:
        if self._status != "new":
            raise ValueError("Only new orders can be paid")
        self._status = "paid"             # no save(): the session tracks the change


with Session(engine) as session, session.begin():
    order = session.get(Order, order_id)
    order.mark_paid()
# leaving session.begin() flushes and commits, like $em->flush() in a transaction
```

For a fully persistence-free domain class, SQLAlchemy also supports **imperative mapping**
(`registry.map_imperatively`), the equivalent of Doctrine's XML mapping.

## Concept map

| Concept | Eloquent | Doctrine | Django ORM | SQLAlchemy |
|---|---|---|---|---|
| Model base | `extends Model` | plain class + attributes | `models.Model` | `DeclarativeBase` or imperative |
| Field definitions | implicit (DB) + `$casts` | `#[ORM\Column]` | `models.CharField(...)` | `Mapped[...]` + `mapped_column` |
| Load by id | `Order::find($id)` | `$em->find(Order::class, $id)` | `Order.objects.get(pk=id)` | `session.get(Order, id)` |
| Query builder | `Order::where(...)->get()` | `QueryBuilder`, DQL | `Order.objects.filter(...)` | `select(Order).where(...)` |
| Save | `$order->save()` | `$em->persist(); $em->flush()` | `order.save()` | `session.add(); session.commit()` |
| Unit of work | no | yes | no | yes (`Session`) |
| Identity map | no | yes | **no** | yes |
| Repository | optional, DIY | `EntityRepository` | custom `Manager` / `QuerySet` | DIY, often a class wrapping `Session` |
| Eager loading | `with('lines')` | fetch join in DQL | `select_related` (JOIN), `prefetch_related` (2nd query) | `joinedload`, `selectinload` |
| Lazy loading | yes | proxies | yes | yes; disallowed in async (`raiseload`, eager load) |
| Transactions | `DB::transaction(fn ...)` | `$em->wrapInTransaction(...)` | `with transaction.atomic():` | `with session.begin():` |
| Migrations | hand-written | generated diff | generated (`makemigrations`) | Alembic autogenerate |
| Lifecycle hooks | model events, observers | lifecycle callbacks, listeners | signals (`pre_save`, `post_save`) | ORM events (`before_flush`, ...) |
| Scopes | `scopeActive()` | repository methods | custom `QuerySet` methods | functions returning `select()` |
| Soft deletes | `SoftDeletes` trait | Gedmo extension | DIY or `django-safedelete` | DIY |
| Raw SQL | `DB::select()` | `$conn->executeQuery()` | `.raw()`, `connection.cursor()` | `session.execute(text(...))` |

## Pitfalls when moving to Python ORMs

1. **No identity map in Django.** Coming from Doctrine: `Order.objects.get(pk=1)` twice gives
   two different objects; changing one does not change the other, and the last `save()` wins.
2. **`save()` writes every field** unless you pass `update_fields`. Two processes saving
   different fields of the same row can overwrite each other's changes. Doctrine and
   SQLAlchemy write only the change set.
3. **QuerySets are lazy and cached.** `qs = Order.objects.filter(...)` runs no SQL; iterating
   runs it and caches the result on that QuerySet. `qs.count()` and `len(qs)` behave differently.
4. **Bulk operations skip `save()` and signals.** `queryset.update(...)`, `bulk_create`,
   `queryset.delete()` (partially) bypass model logic, like Eloquent mass updates skip events.
5. **N+1 is the same problem** with new names: `select_related` for foreign keys (JOIN),
   `prefetch_related` for reverse and many-to-many (second query, like Eloquent `with()`).
6. **SQLAlchemy session scope.** One session per request or unit of work, never a global one.
   After commit, objects are expired by default and reload on access (`expire_on_commit`).
7. **Async SQLAlchemy forbids implicit lazy loading.** Accessing an unloaded relationship
   raises instead of querying; load relationships eagerly.
8. **Long-lived processes.** PHP threw away every object at the end of a request. A Python
   web worker lives on; a session or cache held in a module-level variable leaks data between
   requests and users.

## Which to choose

- Django project → Django ORM. Fighting it is not worth it.
- FastAPI, Flask, workers, scripts, rich domain model, DDD → SQLAlchemy 2.0 (+ Alembic).
- SQLModel (from the FastAPI author) combines Pydantic and SQLAlchemy models; convenient for
  simple APIs, but it mixes validation schema and persistence model, the same trade-off
  as Active Record.
