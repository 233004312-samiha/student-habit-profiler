from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("predictor/", include("predictor.urls")),
    path("accounts/", include("accounts.urls")),
    path("analysis/", include("analysis.urls")),
]
