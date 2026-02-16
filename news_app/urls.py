from django.urls import path
from . import views

urlpatterns = [
    path("", views.info, name="info"),
    path('<slug:news>', views.news_detail, name="one_new"),
    path("contact/", views.contact_us, name="contact")
]