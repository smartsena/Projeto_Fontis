"""
Modelos para Congregações, Filiais e seus Bens Patrimoniais.
Inclui suporte a georreferenciamento nativo com PostGIS (PointField).
"""

from django.contrib.gis.db import models
from django.urls import reverse

class Congregacao(models.Model):
    """
    Representa a Sede ou uma Congregação/Filial da Igreja.
    Correspondente à tabela 'Filiais' do DISCIPULUS legado, enriquecida com PostGIS.
    """
    TIPO_CHOICES = [
        ('SEDE', 'Igreja Sede'),
        ('CONGREGACAO', 'Congregação / Filial'),
        ('PONTO_PREGACAO', 'Ponto de Pregação'),
    ]

    codigo_legado = models.CharField('Código Legado (Fcodigo)', max_length=20, blank=True, null=True, unique=True)
    nome = models.CharField('Nome da Congregação', max_length=150)
    tipo = models.CharField('Tipo de Unidade', max_length=20, choices=TIPO_CHOICES, default='CONGREGACAO')
    responsavel = models.CharField('Pastor / Dirigente Responsável', max_length=150, blank=True, null=True)

    # Endereço
    endereco = models.CharField('Logradouro / Endereço', max_length=200, blank=True, null=True)
    numero = models.CharField('Número', max_length=20, blank=True, null=True)
    complemento = models.CharField('Complemento', max_length=100, blank=True, null=True)
    bairro = models.CharField('Bairro', max_length=100, blank=True, null=True)
    cidade = models.CharField('Cidade', max_length=100, default='Curitiba')
    uf = models.CharField('UF', max_length=2, default='PR')
    cep = models.CharField('CEP', max_length=10, blank=True, null=True)

    # Contatos
    telefone = models.CharField('Telefone de Contato', max_length=30, blank=True, null=True)
    email = models.EmailField('E-mail', blank=True, null=True)

    # Datas
    data_fundacao = models.DateField('Data de Inauguração / Fundação', blank=True, null=True)

    # Georreferenciamento PostGIS
    # Ponto espacial (Longitude, Latitude) no sistema de coordenadas WGS84 (SRID 4326)
    localizacao = models.PointField('Coordenadas Geográficas (PostGIS)', srid=4326, blank=True, null=True)

    observacoes = models.TextField('Observações Gerais', blank=True, null=True)
    ativo = models.BooleanField('Ativa?', default=True)

    data_cadastro = models.DateTimeField('Data de Cadastro', auto_now_add=True)
    data_atualizacao = models.DateTimeField('Última Atualização', auto_now=True)

    class Meta:
        verbose_name = 'Congregação / Filial'
        verbose_name_plural = 'Congregações e Filiais'
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.get_tipo_display()})"

    @property
    def latitude(self):
        return self.localizacao.y if self.localizacao else None

    @property
    def longitude(self):
        return self.localizacao.x if self.localizacao else None

    @property
    def total_membros_ativos(self):
        return self.membros.filter(situacao='ATIVO').count()

    def get_absolute_url(self):
        return reverse('congregacao_detail', kwargs={'pk': self.pk})


class Patrimonio(models.Model):
    """
    Itens de patrimônio e bens da congregação.
    Correspondente aos relatórios e dados patrimoniais do sistema legado.
    """
    congregacao = models.ForeignKey(Congregacao, on_delete=models.CASCADE, related_name='patrimonios', verbose_name='Congregação')
    descricao = models.CharField('Descrição do Bem / Patrimônio', max_length=200)
    quantidade = models.PositiveIntegerField('Quantidade', default=1)
    valor_estimado = models.DecimalField('Valor Estimado (R$)', max_digits=12, decimal_places=2, blank=True, null=True)
    imovel_proprio = models.BooleanField('Imóvel / Bem Próprio?', default=True)
    data_aquisicao = models.DateField('Data de Aquisição', blank=True, null=True)
    observacoes = models.TextField('Detalhes / Observações', blank=True, null=True)

    class Meta:
        verbose_name = 'Item Patrimonial'
        verbose_name_plural = 'Bens e Patrimônio'
        ordering = ['descricao']

    def __str__(self):
        return f"{self.descricao} - {self.congregacao.nome}"
