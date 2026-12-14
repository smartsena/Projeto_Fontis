from django.urls import path
from .views import (
    AniversariantesView, ResumoFinanceiroView,
    FichaMembroBrancoView, FichaCongregacaoBrancoView
)

urlpatterns = [
    path('aniversariantes/', AniversariantesView.as_view(), name='relatorio_aniversariantes'),
    path('financeiro/', ResumoFinanceiroView.as_view(), name='relatorio_financeiro'),
    path('ficha-membro-branco/', FichaMembroBrancoView.as_view(), name='ficha_membro_branco'),
    path('ficha-congregacao-branco/', FichaCongregacaoBrancoView.as_view(), name='ficha_congregacao_branco'),
]
