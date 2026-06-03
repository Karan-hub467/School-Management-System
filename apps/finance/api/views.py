from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from apps.finance.models import FeeStructure, FeePayment, Expense
from .serializers import FeeStructureSerializer, FeePaymentSerializer, ExpenseSerializer


class FeeStructureViewSet(viewsets.ModelViewSet):
    queryset = FeeStructure.objects.all()
    serializer_class = FeeStructureSerializer
    filterset_fields = ['class_grade', 'term', 'academic_year', 'is_optional']


class FeePaymentViewSet(viewsets.ModelViewSet):
    queryset = FeePayment.objects.all()
    serializer_class = FeePaymentSerializer
    filterset_fields = ['student', 'payment_method', 'term', 'academic_year']
    search_fields = ['receipt_number', 'transaction_id', 'student__user__first_name']


class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all()
    serializer_class = ExpenseSerializer
    filterset_fields = ['category']
