"""The three pages of the chemistry site."""

from django.urls import include, path


urlpatterns = [path("", include("molecules.urls"))]
