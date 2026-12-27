"""Automated checks for the Project 3 access and persistence rules."""
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import BlogPost


class BlogRulesTests(TestCase):
    def setUp(self):
        self.mina = User.objects.create_user(username="Mina", password="BlogPass123!")
        self.kai = User.objects.create_user(username="Kai", password="BlogPass123!")
        self.post = BlogPost.objects.create(
            title="Why I started this blog", text="A short first post.", owner=self.mina
        )

    def test_homepage_is_public_and_lists_posts_by_date(self):
        self.client.logout()
        response = self.client.get(reverse("blogs:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.post.title)
        self.assertContains(response, "He Bingxian")

    def test_guest_cannot_add_or_edit(self):
        add_url = reverse("blogs:new_post")
        edit_url = reverse("blogs:edit_post", args=[self.post.pk])
        self.assertRedirects(self.client.get(add_url), f"/accounts/login/?next={add_url}")
        self.assertRedirects(self.client.get(edit_url), f"/accounts/login/?next={edit_url}")
        self.assertEqual(BlogPost.objects.count(), 1)

    def test_owner_can_publish_and_edit_and_data_persists(self):
        self.client.login(username="Mina", password="BlogPass123!")
        response = self.client.post(
            reverse("blogs:new_post"),
            {"title": "Learning Django step by step", "text": "Models, views, templates."},
        )
        new = BlogPost.objects.get(title="Learning Django step by step")
        self.assertRedirects(response, new.get_absolute_url())
        self.assertEqual(new.owner, self.mina)

        edit_url = reverse("blogs:edit_post", args=[self.post.pk])
        self.assertContains(self.client.get(edit_url), "A short first post.")
        response = self.client.post(
            edit_url, {"title": "Why I started this blog (revised)", "text": "Updated body."}
        )
        self.assertRedirects(response, self.post.get_absolute_url())
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Why I started this blog (revised)")
        self.assertEqual(self.post.owner, self.mina)
        self.assertEqual(self.post.text, "Updated body.")

    def test_other_account_cannot_edit(self):
        self.client.login(username="Kai", password="BlogPass123!")
        edit_url = reverse("blogs:edit_post", args=[self.post.pk])
        response = self.client.post(
            edit_url, {"title": "Hacked title", "text": "Hacked body"}
        )
        self.assertEqual(response.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Why I started this blog")
        self.assertEqual(self.post.owner, self.mina)
