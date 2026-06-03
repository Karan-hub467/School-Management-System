from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q, Sum
from django.db.models.functions import TruncMonth
from .models import FeeStructure, FeePayment, Expense
from .forms import FeeStructureForm, FeePaymentForm, ExpenseForm
from apps.students.models import Student


class FeeDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'finance/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_collected'] = FeePayment.objects.aggregate(
            total=Sum('amount_paid'))['total'] or 0
        context['total_outstanding'] = Student.objects.aggregate(
            total=Sum('fee_balance'))['total'] or 0
        context['total_expenses'] = Expense.objects.aggregate(
            total=Sum('amount'))['total'] or 0
        context['recent_payments'] = FeePayment.objects.select_related(
            'student__user', 'fee_structure')[:10]
        context['recent_expenses'] = Expense.objects.all()[:5]
        return context


class FeeStructureListView(LoginRequiredMixin, ListView):
    model = FeeStructure
    template_name = 'finance/fee_structure_list.html'
    context_object_name = 'fee_structures'

    def get_queryset(self):
        queryset = FeeStructure.objects.select_related('class_grade')
        class_id = self.request.GET.get('class', '')
        term = self.request.GET.get('term', '')
        year = self.request.GET.get('year', '')
        if class_id:
            queryset = queryset.filter(class_grade_id=class_id)
        if term:
            queryset = queryset.filter(term=term)
        if year:
            queryset = queryset.filter(academic_year=year)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from apps.academics.models import ClassGrade
        context['classes'] = ClassGrade.objects.all()
        context['years'] = FeeStructure.objects.values_list(
            'academic_year', flat=True).distinct().order_by('-academic_year')
        return context


class FeeStructureCreateView(LoginRequiredMixin, CreateView):
    model = FeeStructure
    form_class = FeeStructureForm
    template_name = 'finance/fee_structure_form.html'
    success_url = reverse_lazy('fee_structure_list')

    def form_valid(self, form):
        messages.success(self.request, 'Fee structure created successfully.')
        return super().form_valid(form)


class FeePaymentListView(LoginRequiredMixin, ListView):
    model = FeePayment
    template_name = 'finance/payment_list.html'
    context_object_name = 'payments'
    paginate_by = 20

    def get_queryset(self):
        queryset = FeePayment.objects.select_related('student__user', 'fee_structure', 'recorded_by')
        search = self.request.GET.get('search', '')
        method = self.request.GET.get('method', '')
        if search:
            queryset = queryset.filter(
                Q(student__user__first_name__icontains=search) |
                Q(student__user__last_name__icontains=search) |
                Q(receipt_number__icontains=search) |
                Q(transaction_id__icontains=search)
            )
        if method:
            queryset = queryset.filter(payment_method=method)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['payment_methods'] = FeePayment.PAYMENT_METHODS
        return context


class FeePaymentCreateView(LoginRequiredMixin, CreateView):
    model = FeePayment
    form_class = FeePaymentForm
    template_name = 'finance/payment_form.html'
    success_url = reverse_lazy('payment_list')

    def form_valid(self, form):
        form.instance.recorded_by = self.request.user
        messages.success(self.request, 'Payment recorded successfully.')
        return super().form_valid(form)


class ExpenseListView(LoginRequiredMixin, ListView):
    model = Expense
    template_name = 'finance/expense_list.html'
    context_object_name = 'expenses'
    paginate_by = 20

    def get_queryset(self):
        queryset = Expense.objects.all()
        category = self.request.GET.get('category', '')
        if category:
            queryset = queryset.filter(category=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Expense.EXPENSE_CATEGORIES
        return context


class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    form_class = ExpenseForm
    template_name = 'finance/expense_form.html'
    success_url = reverse_lazy('expense_list')

    def form_valid(self, form):
        form.instance.recorded_by = self.request.user
        messages.success(self.request, 'Expense recorded successfully.')
        return super().form_valid(form)
