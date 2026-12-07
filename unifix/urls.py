from django.contrib import admin
from django.urls import include, path
from accounts import views as account_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", account_views.home, name="home"),
    path("accounts/", include(("accounts.urls", "accounts"), namespace="accounts")),
    path("tickets/", include(("tickets.urls", "tickets"), namespace="tickets")),
]

handler404 = "unifix.views.page_not_found"
handler500 = "unifix.views.server_error"
