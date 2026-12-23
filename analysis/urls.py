
from django.urls import path
from . import views

app_name = "analysis"

urlpatterns = [
    path(
        "dashboard/",
        views.analysis_dashboard,
        name="dashboard"
    ),
]

