from django.urls import path
from .views import ContribuicaoListView

urlpatterns = [
    path('', ContribuicaoListView.as_view(), name='contribuicao_list'),
]
