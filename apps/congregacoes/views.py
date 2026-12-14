from django.views.generic import ListView, DetailView
from rest_framework import viewsets
from .models import Congregacao
from .serializers import CongregacaoGeoSerializer

class CongregacaoListView(ListView):
    model = Congregacao
    template_name = 'congregacoes/congregacao_list.html'
    context_object_name = 'congregacoes'
    paginate_by = 20

class CongregacaoDetailView(DetailView):
    model = Congregacao
    template_name = 'congregacoes/ficha_congregacao.html'
    context_object_name = 'congregacao'

# ViewSet REST Geoespacial
class CongregacaoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Congregacao.objects.all()
    serializer_class = CongregacaoGeoSerializer
    filterset_fields = ['tipo', 'cidade', 'uf', 'ativo']
    search_fields = ['nome', 'responsavel', 'bairro', 'cidade']
