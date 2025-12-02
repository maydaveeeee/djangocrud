from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # BankAccount URLs
    path('accounts/', views.bankaccount_list, name='bankaccount_list'),
    path('accounts/new/', views.bankaccount_create, name='bankaccount_create'),
    path('accounts/edit/<int:pk>/', views.bankaccount_edit, name='bankaccount_edit'),
    path('accounts/delete/<int:pk>/', views.bankaccount_delete, name='bankaccount_delete'),

    # Payment URLs
    path('payments/', views.payment_list, name='payment_list'),
    path('payments/new/', views.payment_create, name='payment_create'),
    path('payments/edit/<int:pk>/', views.payment_edit, name='payment_edit'),
    path('payments/delete/<int:pk>/', views.payment_delete, name='payment_delete'),
]
