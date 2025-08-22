from django.urls import path, include
from .views import authView, home, custom_logout, delete_post, custom_login
from . import views

urlpatterns = [
    path("", home, name="home"),
    path("signup/", authView, name="signup"),
    path("login/", custom_login, name="login"),
    path("create/", views.create_post, name="create_post"),
    path("delete/<int:post_id>/", delete_post, name="delete_post"),
    path("accounts/logout/", custom_logout, name="logout"),
    path("accounts/login/", custom_login, name="auth_login"),
]
