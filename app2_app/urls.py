from django.urls import path

from app2_app import views

urlpatterns = [
  path("",views.profile, name="profile"),
  path("index",views.index,  name="index")
]