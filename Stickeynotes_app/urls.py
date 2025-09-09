from django.urls import path

from . import views

urlpatterns = [
    path("", views.list_notes, name="list_notes"),
    path("create/", views.create_note, name="create_note"),
    path("update/<int:note_id>/", views.update_note, name="update_note"),
    path("delete/<int:note_id>/", views.delete_note, name="delete_note"),
]
