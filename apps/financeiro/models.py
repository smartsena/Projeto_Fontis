"""
Modelo de Contribuições e Dízimos.
Substitui a tabela 'Dizimos' do DISCIPULUS legado com suporte financeiro completo.
"""

from django.db import models
from apps.membros.models import Membro
from apps.congregacoes.models import Congregacao

class Contribuicao(models.Model):
    TIPO_CHOICES = [
        ('DIZIMO', 'Dízimo'),
        ('OFERTA_ALCADA', 'Oferta Alçada'),
        ('MISSOES', 'Oferta para Missões'),
        ('CONSTRUCAO', 'Fundo de Construção / Reforma'),
        ('OUTRO', 'Outra Contribuição'),
    ]

    FORMA_PAGTO_CHOICES = [
        ('PIX', 'PIX'),
        ('DINHEIRO', 'Dinheiro / Espécie'),
        ('TRANSFERENCIA', 'Transferência Bancária'),
        ('CARTAO', 'Cartão de Débito/Crédito'),
        ('CHEQUE', 'Cheque'),
    ]

    membro = models.ForeignKey(Membro, on_delete=models.SET_NULL, null=True, blank=True, related_name='contribuicoes', verbose_name='Membro Contribuinte')
    congregacao = models.ForeignKey(Congregacao, on_delete=models.CASCADE, related_name='contribuicoes', verbose_name='Congregação')
    tipo = models.CharField('Tipo de Contribuição', max_length=20, choices=TIPO_CHOICES, default='DIZIMO')
    valor = models.DecimalField('Valor (R$)', max_digits=12, decimal_places=2)
    data = models.DateField('Data da Entrada')
    competencia_mes = models.PositiveSmallIntegerField('Mês de Competência', blank=True, null=True)
    competencia_ano = models.PositiveIntegerField('Ano de Competência', blank=True, null=True)
    forma_pagamento = models.CharField('Forma de Pagamento', max_length=20, choices=FORMA_PAGTO_CHOICES, default='PIX')
    observacao = models.TextField('Observação', blank=True, null=True)

    data_registro = models.DateTimeField('Data do Registro', auto_now_add=True)

    class Meta:
        verbose_name = 'Contribuição / Dízimo'
        verbose_name_plural = 'Contribuições e Dízimos'
        ordering = ['-data', '-id']

    def __str__(self):
        nome_membro = self.membro.nome if self.membro else "Anônimo / Visitante"
        return f"{self.get_tipo_display()} - R$ {self.valor} ({nome_membro})"
