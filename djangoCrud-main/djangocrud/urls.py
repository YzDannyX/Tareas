
from django.contrib import admin
from django.urls import path
from tasks import views
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("tasks/", views.tasks, name="tasks"),
    path("signin/", views.signin, name="signin"),
    path("signout/", views.signout, name="signout"),
    path("tasks/create/", views.create_task, name="create_task"),
    path("tasks/toggle_complete/<int:task_id>/", views.toggle_complete, name="toggle_complete"),
    path("tasks/edit/<int:task_id>/", views.edit_task, name="edit_task"),
    path("tasks/delete/<int:task_id>/", views.delete_task, name="delete_task"),
]

