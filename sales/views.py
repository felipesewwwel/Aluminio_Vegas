from rest_framework import viewsets
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.utils import timezone
from django.urls import reverse_lazy
from .models import Client, Cotizacion, Ventana, Proyecto
from .serializers import ClientSerializer, CotizacionSerializer, VentanaSerializer, ProyectoSerializer
from .forms import ProyectoForm, ClientForm, CotizacionForm

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer

class CotizacionViewSet(viewsets.ModelViewSet):
    queryset = Cotizacion.objects.all()
    serializer_class = CotizacionSerializer

class VentanaViewSet(viewsets.ModelViewSet):
    queryset = Ventana.objects.all()
    serializer_class = VentanaSerializer

class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer

class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'sales/client_list.html'
    context_object_name = 'clients'

class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'sales/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'sales/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = 'sales/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')

class CotizacionListView(LoginRequiredMixin, ListView):
    model = Cotizacion
    template_name = 'sales/cotizacion_list.html'
    context_object_name = 'cotizaciones'

class CotizacionCreateView(LoginRequiredMixin, CreateView):
    model = Cotizacion
    form_class = CotizacionForm
    template_name = 'sales/cotizacion_form.html'
    success_url = reverse_lazy('cotizacion_list')

class CotizacionUpdateView(LoginRequiredMixin, UpdateView):
    model = Cotizacion
    form_class = CotizacionForm
    template_name = 'sales/cotizacion_form.html'
    success_url = reverse_lazy('cotizacion_list')

class CotizacionDeleteView(LoginRequiredMixin, DeleteView):
    model = Cotizacion
    template_name = 'sales/cotizacion_confirm_delete.html'
    success_url = reverse_lazy('cotizacion_list')

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'sales/dashboard.html'

class ProjectListView(LoginRequiredMixin, ListView):
    model = Proyecto
    template_name = 'sales/project_list.html'
    context_object_name = 'projects'

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'sales/project_form.html'
    success_url = reverse_lazy('project_list')

class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'sales/project_form.html'
    success_url = reverse_lazy('project_list')

class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Proyecto
    template_name = 'sales/project_confirm_delete.html'
    success_url = reverse_lazy('project_list')

class EarningsView(LoginRequiredMixin, UserPassesTestMixin, TemplateView):
    template_name = 'sales/earnings.html'

    def test_func(self):
        return self.request.user.is_superuser or (hasattr(self.request.user, 'employee') and self.request.user.employee.is_admin)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        projects = Proyecto.objects.all() # Consider filtering by status if needed
        
        total_earnings = sum(p.total_value for p in projects)
        
        now = timezone.now()
        current_month_projects = [p for p in projects if p.start_date.month == now.month and p.start_date.year == now.year]
        current_month_earnings = sum(p.total_value for p in current_month_projects)
        
        last_month = now.month - 1 if now.month > 1 else 12
        last_month_year = now.year if now.month > 1 else now.year - 1
        last_month_projects = [p for p in projects if p.start_date.month == last_month and p.start_date.year == last_month_year]
        last_month_earnings = sum(p.total_value for p in last_month_projects)

        context['total_earnings'] = total_earnings
        context['current_month_earnings'] = current_month_earnings
        context['last_month_earnings'] = last_month_earnings
        
        # Simple chart data (last 6 months)
        labels = []
        data = []
        for i in range(5, -1, -1):
            month = now.month - i
            year = now.year
            if month <= 0:
                month += 12
                year -= 1
            labels.append(f"{month}/{year}")
            month_projects = [p for p in projects if p.start_date.month == month and p.start_date.year == year]
            data.append(sum(p.total_value for p in month_projects))
            
        context['chart_labels'] = labels
        context['chart_data'] = data
        
        return context
