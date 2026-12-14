from django.views.generic import ListView
from rest_framework import viewsets
from .models import Contribuicao
from .serializers import ContribuicaoSerializer
from django.db.models import Sum

class ContribuicaoListView(ListView):
    model = Contribuicao
    template_name = 'financeiro/contribuicao_list.html'
    context_object_name = 'contribuicoes'
    paginate_by = 30

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        qs = self.get_queryset()
        context['total_periodo'] = qs.aggregate(total=Sum('valor'))['total'] or 0
        return context

class ContribuicaoViewSet(viewsets.ModelViewSet):
    queryset = Contribuicao.objects.all()
    serializer_class = ContribuicaoSerializer
    filterset_fields = ['congregacao', 'tipo', 'forma_pagamento', 'data']
    search_fields = ['membro__nome', 'observacao']
