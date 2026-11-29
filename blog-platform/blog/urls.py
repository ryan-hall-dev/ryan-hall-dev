from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [
    path("", views.homepage, name="homepage"),
    path("posts/<int:post_id>/", views.post_detail, name="post_detail"),
    path("signup/", views.signup, name="signup"),
    path("login/",
    auth_views.LoginView.as_view(
        template_name="blog/login.html",
        next_page="homepage",),
    name="login",),
path(
    "logout/",
    auth_views.LogoutView.as_view(next_page="homepage"),
    name="logout",),
path("posts/new/", views.post_create, name="post_create"),
path("posts/<int:post_id>/edit/", views.post_edit, name="post_edit"),
path("posts/<int:post_id>/delete/", views.post_delete, name="post_delete"),]