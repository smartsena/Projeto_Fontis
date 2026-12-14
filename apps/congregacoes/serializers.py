from rest_framework_gis.serializers import GeoFeatureModelSerializer
from rest_framework import serializers
from .models import Congregacao, Patrimonio

class PatrimonioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patrimonio
        fields = '__all__'

class CongregacaoGeoSerializer(GeoFeatureModelSerializer):
    """Serializer GeoJSON para renderização direta em mapas web (Leaflet/MapLibre)."""
    patrimonios = PatrimonioSerializer(many=True, read_only=True)
    total_membros = serializers.ReadOnlyField(source='total_membros_ativos')

    class Meta:
        model = Congregacao
        geo_field = 'localizacao'
        fields = (
            'id', 'codigo_legado', 'nome', 'tipo', 'responsavel',
            'endereco', 'numero', 'bairro', 'cidade', 'uf', 'telefone',
            'total_membros', 'patrimonios', 'ativo'
        )
