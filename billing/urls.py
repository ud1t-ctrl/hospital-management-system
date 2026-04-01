from django.urls import path
from . import views

urlpatterns = [
    path('', views.bill_list, name='bill_list'),
    path('create/', views.bill_create, name='bill_create'),
    path('pay/<int:bill_id>/', views.bill_pay, name='bill_pay'),
    path('print/<int:bill_id>/', views.bill_print, name='bill_print'),
]