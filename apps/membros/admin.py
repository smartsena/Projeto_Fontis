from django.contrib.gis import admin
from .models import Membro

@admin.register(Membro)
class MembroAdmin(admin.GISModelAdmin):
    """
    Interface administrativa para membros com mapa interativo OpenStreetMap
    para definir a coordenada geográfica do endereço residencial.
    """
    list_display = ('nome', 'cargo', 'congregacao', 'situacao', 'telefone_celular', 'data_nascimento', 'idade', 'tem_geo')
    list_filter = ('situacao', 'cargo', 'congregacao', 'sexo', 'estado_civil', 'batizado')
    search_fields = ('nome', 'cpf', 'telefone_celular', 'endereco', 'bairro', 'cidade')
    date_hierarchy = 'data_cadastro'

    fieldsets = (
        ('Dados Pessoais', {
            'fields': ('codigo_legado', 'nome', 'foto', 'sexo', 'data_nascimento', 'estado_civil', 'nacionalidade', 'naturalidade')
        }),
        ('Filiação e Família', {
            'fields': ('nome_pai', 'nome_mae', 'conjuge', 'data_casamento')
        }),
        ('Documentos e Profissão', {
            'fields': ('cpf', 'rg', 'profissao')
        }),
        ('Endereço e Contatos', {
            'fields': ('endereco', 'numero', 'complemento', 'bairro', 'cidade', 'uf', 'cep', 'telefone_residencial', 'telefone_celular', 'email')
        }),
        ('Georreferenciamento Residencial (PostGIS)', {
            'description': 'Posicione no mapa a residência do membro para análises espaciais e rotas de visitas.',
            'fields': ('localizacao',)
        }),
        ('Dados Eclesiásticos', {
            'fields': ('congregacao', 'cargo', 'situacao', 'data_admissao', 'forma_admissao')
        }),
        ('Batismo', {
            'fields': ('batizado', 'data_batismo', 'pastor_batismo', 'local_batismo', 'batismo_espirito_santo')
        }),
        ('Observações Gerais', {
            'fields': ('observacoes',)
        }),
    )

    def tem_geo(self, obj):
        return bool(obj.localizacao)
    tem_geo.boolean = True
    tem_geo.short_description = 'Geo?'
