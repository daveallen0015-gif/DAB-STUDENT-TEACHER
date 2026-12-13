from django.contrib import admin
from django.urls import include, path
from .views import dashboard

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", dashboard, name="dashboard"),
    path("students/", include("student.urls")),
    path("teachers/", include("teacher.urls")),
]
