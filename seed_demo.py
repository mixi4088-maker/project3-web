"""Optional helper: create demo accounts and the two initial posts via the admin site.

Run after `python manage.py migrate`:
    python seed_demo.py

Demo credentials (local use only):
    superuser: admin / AdminPass123!
    Mina:      Mina  / BlogPass123!
    Kai:       Kai   / BlogPass123!
"""
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Blog.settings")

import django

django.setup()

from django.contrib.auth.models import User
from django.test import Client

from blogs.models import BlogPost


def ensure_user(username, password, is_superuser=False):
    user, created = User.objects.get_or_create(username=username)
    if created or not user.check_password(password):
        user.set_password(password)
    if is_superuser:
        user.is_staff = True
        user.is_superuser = True
    user.save()
    return user


def main():
    admin = ensure_user("admin", "AdminPass123!", is_superuser=True)
    mina = ensure_user("Mina", "BlogPass123!")
    kai = ensure_user("Kai", "BlogPass123!")

    client = Client()
    assert client.login(username=admin.username, password="AdminPass123!"), "admin login failed"

    initial_posts = [
        {
            "title": "Why I Started This Blog",
            "text": (
                "I am He Bingxian (何秉宪), an Artificial Intelligence student at Shenzhen "
                "University. I write about Python programming, Django web development, and "
                "the small machine-learning experiments I build along the way."
            ),
            "owner": mina.pk,
        },
        {
            "title": "Building a Django Blog Step by Step",
            "text": (
                "My first Django project has one model, BlogPost, with a title, full text, "
                "creation date and owner. A public homepage lists every post by date, while "
                "the edit view checks that the signed-in user owns the post before saving."
            ),
            "owner": kai.pk,
        },
    ]

    for data in initial_posts:
        if BlogPost.objects.filter(title=data["title"]).exists():
            continue
        response = client.post("/admin/blogs/blogpost/add/", data)
        if response.status_code != 302:
            raise RuntimeError(f"admin add failed: {response.status_code} {response.content[:500]}")
        print("Created via admin site:", data["title"])

    print("Accounts ready: admin, Mina, Kai")
    for post in BlogPost.objects.all():
        print(f"  #{post.pk} {post.title} | owner={post.owner.username} | {post.date_added}")


if __name__ == "__main__":
    main()
