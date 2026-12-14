"""
Modelo completo de Membros da Igreja.
Mantém fidelidade a todos os campos da tabela 'Membros' do DISCIPULUS legado,
acrescentando georreferenciamento espacial via PostGIS (PointField) e campos modernos.
"""

from django.contrib.gis.db import models
from django.urls import reverse
from datetime import date
from apps.congregacoes.models import Congregacao

class Membro(models.Model):
    # Situação e Vínculo
    SITUACAO_CHOICES = [
        ('ATIVO', 'Ativo / Em Comunhão'),
        ('INATIVO', 'Inativo / Ausente'),
        ('TRANSFERIDO', 'Transferido para outra Congregação'),
        ('DISCIPLINADO', 'Em Disciplina'),
        ('FALECIDO', 'Falecido'),
    ]

    ESTADO_CIVIL_CHOICES = [
        ('SOLTEIRO', 'Solteiro(a)'),
        ('CASADO', 'Casado(a)'),
        ('VIUVO', 'Viúvo(a)'),
        ('DIVORCIADO', 'Divorciado(a)'),
        ('OUTRO', 'Outro'),
    ]

    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
    ]

    CARGO_CHOICES = [
        ('MEMBRO', 'Membro'),
        ('COOPERADOR', 'Cooperador / Auxiliar'),
        ('DIACONO', 'Diácono / Diaconisa'),
        ('PRESBITERO', 'Presbítero'),
        ('EVANGELISTA', 'Evangelista'),
        ('MISSIONARIO', 'Missionário(a)'),
        ('PASTOR', 'Pastor'),
        ('PASTOR_PRESIDENTE', 'Pastor Presidente'),
        ('DIRIGENTE', 'Dirigente de Congregação'),
    ]

    codigo_legado = models.CharField('Código Legado (Mcodigo)', max_length=20, blank=True, null=True, unique=True)
    nome = models.CharField('Nome Completo', max_length=150)
    sexo = models.CharField('Sexo', max_length=1, choices=SEXO_CHOICES, default='M')
    data_nascimento = models.DateField('Data de Nascimento', blank=True, null=True)
    estado_civil = models.CharField('Estado Civil', max_length=20, choices=ESTADO_CIVIL_CHOICES, default='SOLTEIRO')
    nacionalidade = models.CharField('Nacionalidade', max_length=50, default='Brasileira')
    naturalidade = models.CharField('Naturalidade (Cidade/UF)', max_length=100, blank=True, null=True)

    # Filiação e Família
    nome_pai = models.CharField('Nome do Pai', max_length=150, blank=True, null=True)
    nome_mae = models.CharField('Nome da Mãe', max_length=150, blank=True, null=True)
    conjuge = models.CharField('Nome do Cônjuge', max_length=150, blank=True, null=True)
    data_casamento = models.DateField('Data de Casamento', blank=True, null=True)

    # Documentos
    cpf = models.CharField('CPF', max_length=14, blank=True, null=True)
    rg = models.CharField('RG / Órgão Emissor', max_length=30, blank=True, null=True)
    profissao = models.CharField('Profissão', max_length=100, blank=True, null=True)

    # Endereço
    endereco = models.CharField('Logradouro / Rua', max_length=200, blank=True, null=True)
    numero = models.CharField('Número', max_length=20, blank=True, null=True)
    complemento = models.CharField('Complemento', max_length=100, blank=True, null=True)
    bairro = models.CharField('Bairro', max_length=100, blank=True, null=True)
    cidade = models.CharField('Cidade', max_length=100, default='Curitiba')
    uf = models.CharField('UF', max_length=2, default='PR')
    cep = models.CharField('CEP', max_length=10, blank=True, null=True)

    # Contatos
    telefone_residencial = models.CharField('Telefone Fixo', max_length=20, blank=True, null=True)
    telefone_celular = models.CharField('Celular / WhatsApp', max_length=20, blank=True, null=True)
    email = models.EmailField('E-mail', blank=True, null=True)

    # Dados Eclesiásticos
    congregacao = models.ForeignKey(Congregacao, on_delete=models.SET_NULL, related_name='membros', null=True, blank=True, verbose_name='Congregação')
    cargo = models.CharField('Cargo / Função Eclesiástica', max_length=30, choices=CARGO_CHOICES, default='MEMBRO')
    situacao = models.CharField('Situação do Membro', max_length=20, choices=SITUACAO_CHOICES, default='ATIVO')

    # Batismo e Admissão
    batizado = models.BooleanField('Batizado nas Águas?', default=True)
    data_batismo = models.DateField('Data do Batismo nas Águas', blank=True, null=True)
    pastor_batismo = models.CharField('Pastor que Batizou', max_length=150, blank=True, null=True)
    local_batismo = models.CharField('Igreja / Local do Batismo', max_length=150, blank=True, null=True)

    batismo_espirito_santo = models.BooleanField('Batismo com Espírito Santo?', default=False)
    data_admissao = models.DateField('Data de Admissão no Rol', blank=True, null=True)
    forma_admissao = models.CharField('Forma de Admissão', max_length=50, blank=True, null=True, default='Batismo')

    # Foto e Observações
    foto = models.ImageField('Foto do Membro', upload_to='membros_fotos/', blank=True, null=True)
    observacoes = models.TextField('Observações / Histórico', blank=True, null=True)

    # Georreferenciamento Espacial PostGIS (WGS84 - SRID 4326)
    localizacao = models.PointField('Localização Residencial (PostGIS)', srid=4326, blank=True, null=True)

    data_cadastro = models.DateTimeField('Data de Cadastro', auto_now_add=True)
    data_atualizacao = models.DateTimeField('Última Atualização', auto_now=True)

    class Meta:
        verbose_name = 'Membro'
        verbose_name_plural = 'Membros'
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.get_cargo_display()})"

    @property
    def idade(self):
        if not self.data_nascimento:
            return None
        hoje = date.today()
        return hoje.year - self.data_nascimento.year - (
            (hoje.month, hoje.day) < (self.data_nascimento.month, self.data_nascimento.day)
        )

    @property
    def latitude(self):
        return self.localizacao.y if self.localizacao else None

    @property
    def longitude(self):
        return self.localizacao.x if self.localizacao else None

    def get_absolute_url(self):
        return reverse('membro_detail', kwargs={'pk': self.pk})
