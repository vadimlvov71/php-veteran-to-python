# Frameworks: Laravel and Symfony → Django and FastAPI

Rough orientation:

- **Laravel → Django.** Batteries included, conventions over configuration, Active Record ORM,
  built-in auth, admin-like tooling, CLI (`artisan` ↔ `manage.py`).
- **Symfony → FastAPI + SQLAlchemy.** Explicit components, dependency injection, typed request
  and response models, Data Mapper ORM, you assemble the stack yourself.

## The biggest difference: the request lifecycle

PHP-FPM is **shared-nothing**: every request boots the app, handles one request, and the
process forgets everything. Python web apps are **long-running**: the app boots once, then a
worker serves thousands of requests from the same memory.

Consequences:

- Module-level variables and class attributes persist between requests and users.
  Never keep request or user data there.
- Memory leaks accumulate instead of vanishing at the end of the request.
- Boot cost is paid once, so heavy initialization at startup is fine.
- Database connections, HTTP clients and caches are created once and reused (connection pools).
- Concurrency inside one process is real (threads or asyncio), so shared mutable state needs care.

Interfaces: **WSGI** (synchronous: Django classic, Flask; served by gunicorn) and **ASGI**
(async: FastAPI, Django async views; served by uvicorn). This is roughly what PHP-FPM is
for PHP, but the app stays in memory.

## Component map

| Concern | Laravel | Symfony | Django | FastAPI |
|---|---|---|---|---|
| Routing | `routes/web.php`, `Route::get` | `#[Route]` attributes, YAML | `urls.py`, `path()` | decorators `@app.get("/")`, `APIRouter` |
| Controllers | controller classes | controller classes, invokable | views: functions or class-based views | path operation functions |
| Dependency injection | service container, autowiring, facades | DI container, autowiring, compiled | none built in: imports, settings | `Depends()`, resolved per request |
| Validation | Form Requests, `Validator` | Validator constraints, Form component | Forms, DRF serializers | Pydantic models, automatic |
| Serialization / API | API Resources | Serializer, API Platform | Django REST Framework, django-ninja | Pydantic `response_model`, automatic |
| OpenAPI docs | Scramble, L5-Swagger | NelmioApiDoc, API Platform | drf-spectacular, ninja (built in) | built in (`/docs`) |
| Middleware | middleware classes | kernel event subscribers | middleware | ASGI middleware, dependencies |
| Events | events/listeners, observers | EventDispatcher | signals | none built in |
| ORM | Eloquent | Doctrine | Django ORM | SQLAlchemy, SQLModel — [orm.md](orm.md) |
| Migrations | hand-written | doctrine:migrations:diff | `makemigrations` (generated) | Alembic |
| Templates | Blade | Twig | Django templates | Jinja2 |
| CLI | `artisan`, commands | `bin/console`, Console | `manage.py`, management commands | Typer, Click |
| Queues | Queues, Horizon | Messenger | Celery, django-q, RQ | Celery, arq, `BackgroundTasks` (in-process) |
| Scheduler | `schedule()` | Scheduler component | Celery beat, cron | APScheduler, cron |
| Auth | Breeze, Sanctum, Passport | Security component | `django.contrib.auth` | security utilities, DIY or libraries |
| Admin panel | Nova, Filament (third party) | EasyAdmin | **built-in admin** | sqladmin (third party) |
| Config | `.env` + `config/*.php` | `.env` + YAML/PHP | `settings.py` (+ django-environ) | `pydantic-settings` |
| Cache | `Cache` facade | Cache component | cache framework | DIY, `redis` |
| Testing | PHPUnit/Pest, `RefreshDatabase` | PHPUnit, `WebTestCase` | `TestCase`, pytest-django | `TestClient` + pytest |
| Dev server | `php artisan serve` | `symfony serve` | `manage.py runserver` | `fastapi dev`, `uvicorn --reload` |

## Notes per framework

**Twig → Jinja2.** Twig was inspired by Jinja; syntax is nearly identical
(`{{ }}`, `{% for %}`, filters, inheritance). Django templates are similar but deliberately
less powerful (limited logic in templates).

**Facades → nothing.** Python has no service container in Django. Modules are singletons:
`from django.core.cache import cache` gives you the shared instance. Testing uses
`unittest.mock.patch` or Django settings overrides instead of container swaps.

**Symfony DI → FastAPI `Depends`.** Dependencies are declared as function parameters and
resolved per request, including generator dependencies with cleanup (like a session that is
closed after the response):

```python
from collections.abc import Iterator
from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

app = FastAPI()


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session            # code after yield runs after the response


@app.get("/orders/{order_id}")
def show_order(order_id: int, session: Session = Depends(get_session)) -> OrderOut:
    order = session.get(Order, order_id)
    if order is None:
        raise HTTPException(status_code=404)
    return OrderOut.model_validate(order, from_attributes=True)
```

**Form Requests → Pydantic.** A Pydantic model is the request DTO, the validator and the
OpenAPI schema at once:

```python
from pydantic import BaseModel, EmailStr, Field


class CreateUser(BaseModel):
    email: EmailStr
    name: str = Field(min_length=2, max_length=100)
    age: int | None = Field(default=None, ge=18)
```

**Django apps ≠ Laravel apps.** A Django project is split into "apps" (reusable modules with
their own models, views, migrations), closer to Symfony bundles than to anything in Laravel.

**Django admin** is the feature Laravel and Symfony developers most often envy: a full CRUD
back office generated from models in a few lines.
