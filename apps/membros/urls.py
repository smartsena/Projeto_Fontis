from django.urls import path
from .views import MembroListView, MembroDetailView, CertificadoBatismoView

urlpatterns = [
    path('', MembroListView.as_view(), name='membro_list'),
    path('<int:pk>/', MembroDetailView.as_view(), name='membro_detail'),
    path('<int:pk>/certificado-batismo/', CertificadoBatismoView.as_view(), name='membro_certificado_batismo'),
]
