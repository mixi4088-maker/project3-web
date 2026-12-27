"""Page flow: public reading, sign-in required to write, owner-only editing."""
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditPostForm, NewPostForm
from .models import BlogPost


def home(request):
    """Public homepage: meet the author and read every post without signing in."""
    posts = BlogPost.objects.select_related("owner").all()
    return render(request, "blogs/home.html", {"posts": posts})


def post_detail(request, pk):
    """Public full text of one post."""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def new_post(request):
    """Signed-in users create a post whose owner is the signed-in user."""
    if request.method == "POST":
        form = NewPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            return redirect(post.get_absolute_url())
    else:
        form = NewPostForm()
    return render(request, "blogs/new_post.html", {"form": form})


@login_required
def edit_post(request, pk):
    """Only the post's owner may edit it; check owner BEFORE processing the form."""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)
    if post.owner != request.user:
        return HttpResponseForbidden(
            render(
                request,
                "blogs/forbidden.html",
                {"post": post},
            )
        )

    if request.method == "POST":
        form = EditPostForm(request.POST, instance=post)
        if form.is_valid():
            saved = form.save()
            return redirect(saved.get_absolute_url())
    else:
        form = EditPostForm(instance=post)
    return render(request, "blogs/edit_post.html", {"form": form, "post": post})
