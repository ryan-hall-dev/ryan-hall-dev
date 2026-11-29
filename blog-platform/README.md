# Blog Platform

A Django blog I built to learn how web requests, forms, authentication, and databases work together.

Anyone can browse recent posts and open the full articles. Registered users can sign in, publish posts, and edit or delete their own posts. Django checks post ownership on the server before allowing edits or deletions.

## Built with

- Python 3.13
- Django 5.2
- SQLite
- Django templates and CSS

## Run locally

From the project folder, create a virtual environment and install the dependencies:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Generate a local Django secret key once per checkout:

```sh
(umask 077; python -c 'import secrets; print("export DJANGO_SECRET_KEY=" + secrets.token_urlsafe(48))' > .env)
```

Load the key, apply the database migrations, and start the development server:

```sh
source .env
python manage.py migrate
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). A fresh database starts empty. Select **Create an account**, then **New post** to publish your first article.

When you open a new terminal, activate `.venv` and run `source .env` again before starting Django. The secret key and SQLite database are kept local through `.gitignore`.

## What I learned

- How Django routes a URL to a view and renders the response with a template.
- How models and migrations define the SQLite database, and how QuerySets retrieve posts.
- How to reuse a `ModelForm` to create a new post or update an existing one.
- How login sessions identify the current user and how ownership checks protect edits and deletions.