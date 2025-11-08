from django.urls import path
from .views import stitch_view
urlpatterns = [path("stitch/", stitch_view)]
