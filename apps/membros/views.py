from django.views.generic import ListView, DetailView
from rest_framework import viewsets
from .models import Membro
from .serializers import MembroGeoSerializer

class MembroListView(ListView):
    model = Membro
    template_name = 'membros/membro_list.html'
    context_object_name = 'membros'
    paginate_by = 25

    def get_queryset(self):
        qs = super().get_queryset()
        congregacao_id = self.request.GET.get('congregacao')
        if congregacao_id:
            qs = qs.filter(congregacao_id=congregacao_id)
        situacao = self.request.GET.get('situacao')
        if situacao:
            qs = qs.filter(situacao=situacao)
        return qs

class MembroDetailView(DetailView):
    model = Membro
    template_name = 'membros/ficha_membro.html'
    context_object_name = 'membro'

class CertificadoBatismoView(DetailView):
    """Emissão do Certificado de Batismo (antigo Relat_Ficha_Mem_CertBat.rav)"""
    model = Membro
    template_name = 'membros/certificado_batismo.html'
    context_object_name = 'membro'

# ViewSet REST Geoespacial
class MembroViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Membro.objects.all()
    serializer_class = MembroGeoSerializer
    filterset_fields = ['congregacao', 'cargo', 'situacao', 'sexo', 'batizado']
    search_fields = ['nome', 'cpf', 'bairro', 'cidade']
