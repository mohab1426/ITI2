# Lab 2 — Django Template Language (DTL)

Three mini projects built with Django, each demonstrating a different DTL
concept, and each styled with its own CSS file served via `{% static %}`.

| # | Project        | URL         | DTL focus              |
|---|----------------|-------------|-------------------------|
| 1 | Profile Card   | `/profile/` | **Variables** (dot notation, list indexing) |
| 2 | Mini Store     | `/store/`   | **Filters** (`upper`, `title`, `floatformat`, `truncatewords`, `date`, `default`) |
| 3 | Quiz Game      | `/quiz/`    | **Tags** (`for`, `if/elif/else`, `with`, `csrf_token`, `url`) |

A home page at `/` links to all three.

## How to run

```bash
# 1. (optional) create a virtual environment
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. install Django
pip install django

# 3. run migrations (creates the local sqlite db, not actually used by
#    these pages, but required by Django itself)
python manage.py migrate

# 4. start the dev server
python manage.py runserver
```

Then open **http://127.0.0.1:8000/** in your browser.

## Project structure

```
lab2project/            # Django project settings & urls
dtl_lab/                # The app containing all 3 pages
    views.py            # 3 views: profile_card, store, quiz
    urls.py             # app-level routes
    templates/dtl_lab/  # base.html + 4 page templates
    static/dtl_lab/css/ # base.css + one CSS file per project
manage.py
```

## Where each DTL concept is used

- **Variables** — `templates/dtl_lab/profile_card.html`
  (`{{ student.name }}`, `{{ student.skills.0 }}`, `{{ student.skills|length }}`)
- **Filters** — `templates/dtl_lab/store.html`
  (`|default`, `|title`, `|floatformat:2`, `|truncatewords:10`, `|date:"d M Y"`, `|upper`)
- **Tags** — `templates/dtl_lab/quiz.html`
  (`{% for %}`, `{% if %}/{% elif %}/{% else %}`, `{% with %}`, `{% csrf_token %}`, `{% url %}`, `forloop.counter`)
- **Static CSS** — every page loads `{% static %}` files from
  `dtl_lab/static/dtl_lab/css/` (`base.css` is shared, plus one CSS file per project).
