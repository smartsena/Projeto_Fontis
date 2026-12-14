from django.views.generic import TemplateView
from apps.membros.models import Membro
from apps.financeiro.models import Contribuicao
from django.db.models import Sum
from datetime import date

class AniversariantesView(TemplateView):
    """Substitui o antigo relatório Aniversariantes.rav"""
    template_name = 'relatorios/aniversariantes.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        mes_param = self.request.GET.get('mes')
        mes = int(mes_param) if mes_param and mes_param.isdigit() else date.today().month

        membros = Membro.objects.filter(
            situacao='ATIVO',
            data_nascimento__month=mes
        ).order_by('data_nascimento__day')

        context['mes_selecionado'] = mes
        context['aniversariantes'] = membros
        return context

class ResumoFinanceiroView(TemplateView):
    """Substitui o antigo relatório Relat_Ficha_Mem_Lista_Dizimos.rav"""
    template_name = 'relatorios/resumo_financeiro.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ano = int(self.request.GET.get('ano', date.today().year))
        mes = int(self.request.GET.get('mes', date.today().month))

        contribuicoes = Contribuicao.objects.filter(
            data__year=ano,
            data__month=mes
        ).select_related('membro', 'congregacao')

        total = contribuicoes.aggregate(total=Sum('valor'))['total'] or 0

        context['ano'] = ano
        context['mes'] = mes
        context['contribuicoes'] = contribuicoes
        context['total'] = total
        return context

class FichaMembroBrancoView(TemplateView):
    """Ficha cadastral em branco para preenchimento manual (Relat_Ficha_Mem_branco.rav)"""
    template_name = 'membros/ficha_membro_branco.html'

class FichaCongregacaoBrancoView(TemplateView):
    """Ficha cadastral de congregação em branco (Relat_Ficha_Cong_branco.rav)"""
    template_name = 'congregacoes/ficha_congregacao_branco.html'
