"""Two separate forms: one for creating a post, one for editing a post."""
from django import forms

from .models import BlogPost


class NewPostForm(forms.ModelForm):
    """Accepts only title and text; the view assigns the owner."""

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        labels = {"title": "Title", "text": "Text"}
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Article heading", "class": "field"}),
            "text": forms.Textarea(attrs={"placeholder": "Full article", "rows": 10, "class": "field"}),
        }


class EditPostForm(forms.ModelForm):
    """Loads the existing title and text and updates that same post on save."""

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        labels = {"title": "Title", "text": "Text"}
        widgets = {
            "title": forms.TextInput(attrs={"class": "field"}),
            "text": forms.Textarea(attrs={"rows": 10, "class": "field"}),
        }
