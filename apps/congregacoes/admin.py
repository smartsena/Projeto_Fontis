from django.contrib.gis import admin
from .models import Congregacao, Patrimonio

class PatrimonioInline(admin.TabularInline):
    model = Patrimonio
    extra = 1

@admin.register(Congregacao)
class CongregacaoAdmin(admin.GISModelAdmin):
    """
    Admin com suporte nativo ao mapa do OpenStreetMap via GeoDjango.
    Permite visualizar, clicar e marcar a localização no mapa.
    """
    list_display = ('nome', 'tipo', 'responsavel', 'cidade', 'uf', 'total_membros_ativos', 'ativo', 'tem_georreferenciamento')
    list_filter = ('tipo', 'uf', 'cidade', 'ativo')
    search_fields = ('nome', 'responsavel', 'endereco', 'bairro', 'cidade')
    inlines = [PatrimonioInline]

    fieldsets = (
        ('Identificação', {
            'fields': ('codigo_legado', 'nome', 'tipo', 'responsavel', 'ativo')
        }),
        ('Endereço e Contato', {
            'fields': ('endereco', 'numero', 'complemento', 'bairro', 'cidade', 'uf', 'cep', 'telefone', 'email')
        }),
        ('Georreferenciamento Espacial', {
            'description': 'Clique no mapa ou busque pelo endereço para posicionar a coordenada geográfica da congregação.',
            'fields': ('localizacao',)
        }),
        ('Informações Adicionais', {
            'fields': ('data_fundacao', 'observacoes')
        }),
    )

    def tem_georreferenciamento(self, obj):
        return bool(obj.localizacao)
    tem_georreferenciamento.boolean = True
    tem_georreferenciamento.short_description = 'Geo?'

@admin.register(Patrimonio)
class PatrimonioAdmin(admin.ModelAdmin):
    list_display = ('descricao', 'congregacao', 'quantidade', 'valor_estimado', 'imovel_proprio')
    list_filter = ('congregacao', 'imovel_proprio')
    search_fields = ('descricao', 'congregacao__nome')
