from django.urls import path
from . import views

urlpatterns = [
    path('pago/', views.pago_view, name='pago'),
    path('reporte_ventas/',views.reporte_admin_view,name='reporte_ventas'),
    path('reporte_web/',views.reporte_web_view,name='reporte_web')
]
