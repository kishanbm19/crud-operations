from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_students),
    path('add/', views.add),
    path('update/<int:id>/', views.update),
    path('delete/<int:id>/', views.delete),
]
