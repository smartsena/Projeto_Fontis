"""
URL configuration for fontis_project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.core.views import MapaGeralView, DashboardView

# Personalização do Django Admin
admin.site.site_header = "Fontis_v01 - Administração Eclesiástica Espacial"
admin.site.site_title = "Fontis_v01 Portal"
admin.site.index_title = "Gestão de Congregações, Membros e Finanças"

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Dashboard e Mapa Geral
    path('', DashboardView.as_view(), name='dashboard'),
    path('mapa/', MapaGeralView.as_view(), name='mapa_geral'),

    # Módulos Principais
    path('congregacoes/', include('apps.congregacoes.urls')),
    path('membros/', include('apps.membros.urls')),
    path('financeiro/', include('apps.financeiro.urls')),
    path('relatorios/', include('apps.relatorios.urls')),

    # APIs REST e GeoJSON
    path('api/congregacoes/', include('apps.congregacoes.api_urls')),
    path('api/membros/', include('apps.membros.api_urls')),
    path('api/financeiro/', include('apps.financeiro.api_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
