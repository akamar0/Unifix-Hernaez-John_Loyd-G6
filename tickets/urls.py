from django.urls import path
from . import views

app_name = "tickets"

urlpatterns = [
    path("equipment/", views.equipment_request_list, name="equipment_request_list"),
    path("equipment/new/", views.equipment_request_create, name="equipment_request_create"),
    path("equipment/<int:pk>/", views.equipment_request_detail, name="equipment_request_detail"),
    path("equipment/<int:pk>/decide/", views.equipment_request_decide, name="equipment_request_decide"),
    path("equipment/<int:pk>/returned/", views.equipment_request_mark_returned, name="equipment_request_mark_returned"),
    path("", views.ticket_list, name="list"),
    path("new/", views.ticket_create, name="create"),
    path("<int:pk>/", views.ticket_detail, name="detail"),
    path("<int:pk>/edit/", views.ticket_edit, name="edit"),
    path("<int:pk>/delete/", views.ticket_delete, name="delete"),
    path("<int:pk>/manage/", views.ticket_manage, name="manage"),
    path("<int:pk>/work-update/", views.ticket_technician_update, name="technician_update"),
    path("<int:pk>/attachment/", views.ticket_attachment, name="attachment"),
]
