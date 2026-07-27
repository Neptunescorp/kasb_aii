from django.urls import path
from . import views

urlpatterns = [
    path("", views.parent_dashboard, name="parent_dashboard"),

    path("manage/", views.ParentListView.as_view(), name="parent_list"),
    path("add/", views.ParentCreateView.as_view(), name="parent_add"),
    path("<int:pk>/edit/", views.ParentUpdateView.as_view(), name="parent_edit"),
    path("<int:pk>/delete/", views.ParentDeleteView.as_view(), name="parent_delete"),
]