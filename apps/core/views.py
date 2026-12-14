from django.views.generic import TemplateView
from apps.congregacoes.models import Congregacao
from apps.membros.models import Membro
from apps.financeiro.models import Contribuicao
from django.db.models import Sum
from django.utils import timezone

class DashboardView(TemplateView):
    """Visão geral gerencial do sistema com métricas e contadores."""
    template_name = 'core/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        hoje = timezone.now().date()
        primeiro_dia_mes = hoje.replace(day=1)

        context['total_congregacoes'] = Congregacao.objects.count()
        context['total_membros'] = Membro.objects.filter(situacao='ATIVO').count()
        context['total_membros_geral'] = Membro.objects.count()
        context['arrecadacao_mes'] = Contribuicao.objects.filter(
            data__gte=primeiro_dia_mes
        ).aggregate(total=Sum('valor'))['total'] or 0

        # Aniversariantes do mês atual
        context['aniversariantes_mes'] = Membro.objects.filter(
            situacao='ATIVO',
            data_nascimento__month=hoje.month
        ).order_by('data_nascimento__day')[:10]

        # Últimas congregações cadastradas
        context['ultimas_congregacoes'] = Congregacao.objects.order_by('-id')[:5]
        return context

class MapaGeralView(TemplateView):
    """Página de mapa interativo integrando congregações e membros georreferenciados."""
    template_name = 'core/mapa_geral.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['congregacoes'] = Congregacao.objects.filter(localizacao__isnull=False)
        context['membros_georreferenciados'] = Membro.objects.filter(localizacao__isnull=False)
        return context
