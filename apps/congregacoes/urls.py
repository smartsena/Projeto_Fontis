from django.urls import path
from .views import CongregacaoListView, CongregacaoDetailView

urlpatterns = [
    path('', CongregacaoListView.as_view(), name='congregacao_list'),
    path('<int:pk>/', CongregacaoDetailView.as_view(), name='congregacao_detail'),
]
