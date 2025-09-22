from django.urls import path

from . import views

urlpatterns = [
    path("callWorkflow/", views.callWorkflow, name="callWorkflow"),
]
