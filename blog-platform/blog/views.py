from django.shortcuts import get_object_or_404, render

from .models import Post
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required

from .forms import PostForm

def homepage(request):
    posts = Post.objects.order_by("-created_at")
    return render(request, "blog/home.html", {"posts": posts})
def post_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    return render(request, "blog/post_detail.html", {"post": post})
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("homepage")
    else:
        form = UserCreationForm()

    return render(request, "blog/signup.html", {"form": form})
@login_required(login_url="login")
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect("post_detail", post_id=post.pk)
    else:
        form = PostForm()

    return render(request, "blog/post_form.html", {"form": form})


@login_required(login_url="login")
def post_edit(request, post_id):
    post = get_object_or_404(Post, pk=post_id, author=request.user)

    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect("post_detail", post_id=post.pk)
    else:
        form = PostForm(instance=post)

    return render(request, "blog/post_form.html", {"form": form, "editing": True})

@login_required(login_url="login")
def post_delete(request, post_id):
    post = get_object_or_404(Post, pk=post_id, author=request.user)

    if request.method == "POST":
        post.delete()
        return redirect("homepage")

    return render(request, "blog/post_confirm_delete.html", {"post": post})