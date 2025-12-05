from django.contrib.auth.views import LogoutView
from django.urls import path

from user_management.views import web_views as web_view

urlpatterns = [
    path("login", web_view.login, name="login_user"),
    path("logout", LogoutView.as_view(), name="logout_user"),
    path("switch/role", web_view.switch_role, name="switch_role"),
]
