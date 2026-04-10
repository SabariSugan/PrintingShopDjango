from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name="dashboard"),
    path('add/', views.add_order, name="add_order"),
    path('orders/', views.orders_view, name="orders"),
    path('update/<int:id>/', views.update_status, name="update_status"),
    path('delete/<int:id>/', views.delete_order, name="delete_order"),
]