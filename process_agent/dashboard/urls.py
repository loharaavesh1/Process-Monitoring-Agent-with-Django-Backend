from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("systems_list/", views.systems_list, name="systems_list"),
    path("system_info/<int:system_id>/", views.system_info, name="system_info"),
    path("system_processes/<int:system_id>/", views.system_processes, name="system_processes"),
    path("api/agent-data/", views.agent_data, name="agent_data"),
]
