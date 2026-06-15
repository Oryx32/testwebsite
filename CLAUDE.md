# testwebsite

A minimal Flask web application for testing PostgreSQL connectivity. Supports creating and listing posts (name, title, body).

## Stack

- **Python 3.13** with a `.venv` virtualenv
- **Flask** — web framework
- **Flask-SQLAlchemy** — ORM layer
- **Flask-WTF / WTForms** — form handling and CSRF
- **PostgreSQL** — database (via SQLAlchemy's `postgresql+psycopg2` driver)

## Project layout

```
app/
  __init__.py       # Flask app factory (create_app)
  extension.py      # SQLAlchemy and other extension instances
  model.py          # SQLAlchemy models (Post)
  form.py           # WTForms form classes (PostForm)
  router.py         # Blueprint with all routes
  public/
    view/
      base.html     # Jinja2 base template
      index.html    # Post list page
      login.html    # (reserved, not wired yet)
```

No `run.py` or `wsgi.py` yet — create one at the project root if needed.

## Running the app

```bash
source .venv/bin/activate
flask --app app run --debug
```

Set `FLASK_APP=app` or pass `--app app` so Flask finds the package.

## Environment / config

All sensitive values come from environment variables. Export them before running:

```bash
export DATABASE_URL="postgresql+psycopg2://user:password@localhost:5432/testdb"
export SECRET_KEY="change-me"
```

`create_app()` in `__init__.py` reads these via `os.environ` or `app.config.from_prefixed_env()`.

## Database

- The single model is **Post** (`app/model.py`): `id`, `name`, `title`, `body`, `created_at`.
- Tables are created with `db.create_all()` inside an app context on first run (no migration tool wired yet).
- Connection string format: `postgresql+psycopg2://<user>:<password>@<host>:<port>/<dbname>`

## Key conventions

- Extensions (db) are instantiated in `extension.py` and registered on the app inside `create_app()`.
- Routes live in a Blueprint registered in `router.py` and imported in `__init__.py`.
- Templates extend `base.html` and live under `app/public/view/`. Flask's template folder is pointed at `app/public/view`.
- Forms are defined in `form.py` using Flask-WTF's `FlaskForm`.

## Routes (target)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | List all posts |
| GET/POST | `/post/new` | Create a new post |

## What to build

The app files are empty shells. Implement in this order:

1. `extension.py` — instantiate `SQLAlchemy`
2. `model.py` — define `Post` model
3. `form.py` — define `PostForm` (name, title, body fields)
4. `__init__.py` — `create_app()` factory: configure app, init extensions, register blueprint, call `db.create_all()`
5. `router.py` — Blueprint with index (list posts) and new-post (render/submit form) routes
6. Templates — fill in `base.html`, `index.html`, and a `post_form.html`
