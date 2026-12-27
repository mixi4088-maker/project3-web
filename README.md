# Project 3 — Personal Blog (Django)

Author: **何秉宪 (He Bingxian)**, Student ID `2025681013`, Artificial Intelligence,
College of Artificial Intelligence, Shenzhen University.
Course: Python Programming (Instructor: 樊超).

A personal blog where visitors can meet the author and read every post without signing in,
while signed-in users can publish posts and only the owner of a post can edit it.

## Requirements

- Python 3.10+
- Django 5.1+ (see `requirements.txt`)

## Local run instructions

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Apply migrations (creates db.sqlite3)
python manage.py migrate

# 3. Create a Django superuser (for the admin site)
python manage.py createsuperuser

# 4. Create two ordinary accounts (example names used in the report)
python manage.py shell -c "from django.contrib.auth.models import User; User.objects.create_user('Mina', password='BlogPass123!'); User.objects.create_user('Kai', password='BlogPass123!')"

# 5. Start the development server
python manage.py runserver
```

Open:

- Public homepage: http://127.0.0.1:8000/
- Admin site: http://127.0.0.1:8000/admin/ — sign in with the superuser and add at least two short posts (set each post's **owner**).
- Sign in: http://127.0.0.1:8000/accounts/login/
- New post: http://127.0.0.1:8000/posts/new/ (sign-in required)
- Edit post: http://127.0.0.1:8000/posts/1/edit/ (replace `1` with the post's id; owner only, other signed-in users receive HTTP 403)

## Data model

`blogs.BlogPost`:

| Field | Type | Meaning |
|---|---|---|
| `title` | CharField(200) | Article heading |
| `text` | TextField | Full article |
| `date_added` | DateTimeField(auto_now_add=True) | When it was created |
| `owner` | ForeignKey(User) | The user who wrote it |

## Access rules

| Who | Action | Result |
|---|---|---|
| Guest | Open homepage / read a post | Public, all posts visible with dates |
| Guest | Add or edit a post | Redirected to sign-in (`@login_required`) |
| Mina (signed in) | Publish a post, then edit its title | Same post shows the new title; `owner` and `date_added` persist |
| Kai (signed in) | Edit Mina's post | Refused with HTTP 403 before the form is processed |

## Project layout

```
Blog/
├── manage.py
├── requirements.txt
├── Blog/            # project settings and root URLs
└── blogs/           # app: models, two forms, views, admin, templates, tests
```

Run the automated checks with `python manage.py test`.
