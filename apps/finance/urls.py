from django.urls import path
from . import views

urlpatterns = [
    path('', views.FeeDashboardView.as_view(), name='fee_dashboard'),
    path('structures/', views.FeeStructureListView.as_view(), name='fee_structure_list'),
    path('structures/add/', views.FeeStructureCreateView.as_view(), name='fee_structure_add'),
    path('payments/', views.FeePaymentListView.as_view(), name='payment_list'),
    path('payments/add/', views.FeePaymentCreateView.as_view(), name='payment_add'),
    path('expenses/', views.ExpenseListView.as_view(), name='expense_list'),
    path('expenses/add/', views.ExpenseCreateView.as_view(), name='expense_add'),
]
