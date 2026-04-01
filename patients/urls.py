from django.urls import path
from . import views

urlpatterns = [
    path('', views.patient_list, name='patient_list'),
    path('register/', views.patient_register, name='patient_register'),
    path('<int:patient_id>/', views.patient_detail, name='patient_detail'),
    path('<int:patient_id>/edit/', views.patient_edit, name='patient_edit'),
    path('<int:patient_id>/delete/', views.patient_delete, name='patient_delete'),
]