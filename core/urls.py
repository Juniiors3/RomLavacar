from django.urls import path
from django.contrib.auth.views import LogoutView

from . import views

urlpatterns = [
    path("", views.login_view, name="home"),
    path("login/", views.login_view, name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("agendamento/", views.agendamento_create_view, name="agendamento_create"),
    path("agendamentos/", views.agendamento_list_view, name="agendamento_list"),
    path("agendamentos/<int:pk>/<str:status>/", views.agendamento_status_view, name="agendamento_status"),
]
