"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from users.views import EmployeeViewSet, EmployeeListView, EmployeeCreateView, EmployeeUpdateView, EmployeeDeleteView
from sales.views import (
    ClientViewSet, CotizacionViewSet, VentanaViewSet, ProyectoViewSet, 
    DashboardView, ProjectListView, EarningsView, ProjectCreateView, 
    ProjectUpdateView, ProjectDeleteView, ClientListView, ClientCreateView, 
    ClientUpdateView, ClientDeleteView, CotizacionListView, CotizacionCreateView, 
    CotizacionUpdateView, CotizacionDeleteView
)
from inventory.views import ProductoViewSet

router = DefaultRouter()
router.register(r'employees', EmployeeViewSet)
router.register(r'clients', ClientViewSet)
router.register(r'cotizaciones', CotizacionViewSet)
router.register(r'ventanas', VentanaViewSet)
router.register(r'proyectos', ProyectoViewSet)
router.register(r'productos', ProductoViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', DashboardView.as_view(), name='dashboard'),
    path('projects/', ProjectListView.as_view(), name='project_list'),
    path('projects/add/', ProjectCreateView.as_view(), name='project_add'),
    path('projects/<int:pk>/edit/', ProjectUpdateView.as_view(), name='project_edit'),
    path('projects/<int:pk>/delete/', ProjectDeleteView.as_view(), name='project_delete'),
    path('clients/', ClientListView.as_view(), name='client_list'),
    path('clients/add/', ClientCreateView.as_view(), name='client_add'),
    path('clients/<int:pk>/edit/', ClientUpdateView.as_view(), name='client_edit'),
    path('clients/<int:pk>/delete/', ClientDeleteView.as_view(), name='client_delete'),
    path('cotizaciones/', CotizacionListView.as_view(), name='cotizacion_list'),
    path('cotizaciones/add/', CotizacionCreateView.as_view(), name='cotizacion_add'),
    path('cotizaciones/<int:pk>/edit/', CotizacionUpdateView.as_view(), name='cotizacion_edit'),
    path('cotizaciones/<int:pk>/delete/', CotizacionDeleteView.as_view(), name='cotizacion_delete'),
    path('earnings/', EarningsView.as_view(), name='earnings'),
    path('employees/', EmployeeListView.as_view(), name='employee_list'),
    path('employees/add/', EmployeeCreateView.as_view(), name='employee_add'),
    path('employees/<int:pk>/edit/', EmployeeUpdateView.as_view(), name='employee_edit'),
    path('employees/<int:pk>/delete/', EmployeeDeleteView.as_view(), name='employee_delete'),
]
