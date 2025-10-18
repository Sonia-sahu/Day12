from django.urls import path
from . import views

urlpatterns = [
    path('', views.department_list, name='department_list'),
    path('department/<int:id>/', views.department_detail, name='department_detail'),
    path('department/add/', views.department_create, name='department_create'),
    path('department/edit/<int:id>/', views.department_update, name='department_update'),
    path('department/delete/<int:id>/', views.department_delete, name='department_delete'),
]
