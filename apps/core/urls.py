from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("dummy/<slug:slug>/", views.dummy_page, name="dummy"),
]
