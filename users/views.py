from rest_framework import viewsets
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Employee
from .serializers import EmployeeSerializer
from .forms import EmployeeForm

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser or (hasattr(self.request.user, 'employee') and self.request.user.employee.is_admin)

class EmployeeListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Employee
    template_name = 'users/employee_list.html'
    context_object_name = 'employees'

class EmployeeCreateView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'users/employee_form.html'
    success_url = reverse_lazy('employee_list')

class EmployeeUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'users/employee_form.html'
    success_url = reverse_lazy('employee_list')

class EmployeeDeleteView(LoginRequiredMixin, AdminRequiredMixin, DeleteView):
    model = Employee
    template_name = 'users/employee_confirm_delete.html'
    success_url = reverse_lazy('employee_list')
