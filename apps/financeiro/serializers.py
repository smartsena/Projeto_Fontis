from rest_framework import serializers
from .models import Contribuicao

class ContribuicaoSerializer(serializers.ModelSerializer):
    membro_nome = serializers.ReadOnlyField(source='membro.nome')
    congregacao_nome = serializers.ReadOnlyField(source='congregacao.nome')
    tipo_display = serializers.CharField(source='get_tipo_display', read_only=True)

    class Meta:
        model = Contribuicao
        fields = '__all__'
