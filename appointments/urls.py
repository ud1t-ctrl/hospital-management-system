from django.urls import path
from . import views

urlpatterns = [
    path('', views.appointment_list, name='appointment_list'),
    path('book/', views.appointment_book, name='appointment_book'),
    path('<int:appointment_id>/status/<str:status>/', views.appointment_update_status, name='appointment_update_status'),
    path('prescription/<int:appointment_id>/', views.prescription_upload, name='prescription_upload'),
]