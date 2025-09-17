from django.urls import include, path

urlpatterns = [
    path("v1/", include("app.user.v1.urls")),
    path("v1/", include("app.server_time.v1.urls")),
    path("v1/", include("app.action_guide.v1.urls")),
]
