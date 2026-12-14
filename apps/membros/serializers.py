from rest_framework_gis.serializers import GeoFeatureModelSerializer
from rest_framework import serializers
from .models import Membro

class MembroGeoSerializer(GeoFeatureModelSerializer):
    """Serializer GeoJSON para membros e visualização de congregações no mapa."""
    congregacao_nome = serializers.ReadOnlyField(source='congregacao.nome')
    cargo_display = serializers.CharField(source='get_cargo_display', read_only=True)
    situacao_display = serializers.CharField(source='get_situacao_display', read_only=True)
    idade_calculada = serializers.ReadOnlyField(source='idade')

    class Meta:
        model = Membro
        geo_field = 'localizacao'
        fields = (
            'id', 'codigo_legado', 'nome', 'sexo', 'data_nascimento', 'idade_calculada',
            'cargo', 'cargo_display', 'situacao', 'situacao_display',
            'congregacao', 'congregacao_nome', 'telefone_celular', 'email',
            'endereco', 'numero', 'bairro', 'cidade', 'uf',
            'batizado', 'data_batismo'
        )
