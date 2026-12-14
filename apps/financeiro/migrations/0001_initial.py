from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('congregacoes', '0001_initial'),
        ('membros', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Contribuicao',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('tipo', models.CharField(choices=[('DIZIMO', 'Dízimo'), ('OFERTA_ALCADA', 'Oferta Alçada'), ('MISSOES', 'Oferta para Missões'), ('CONSTRUCAO', 'Fundo de Construção / Reforma'), ('OUTRO', 'Outra Contribuição')], default='DIZIMO', max_length=20, verbose_name='Tipo de Contribuição')),
                ('valor', models.DecimalField(decimal_places=2, max_digits=12, verbose_name='Valor (R$)')),
                ('data', models.DateField(verbose_name='Data da Entrada')),
                ('competencia_mes', models.PositiveSmallIntegerField(blank=True, null=True, verbose_name='Mês de Competência')),
                ('competencia_ano', models.PositiveIntegerField(blank=True, null=True, verbose_name='Ano de Competência')),
                ('forma_pagamento', models.CharField(choices=[('PIX', 'PIX'), ('DINHEIRO', 'Dinheiro / Espécie'), ('TRANSFERENCIA', 'Transferência Bancária'), ('CARTAO', 'Cartão de Débito/Crédito'), ('CHEQUE', 'Cheque')], default='PIX', max_length=20, verbose_name='Forma de Pagamento')),
                ('observacao', models.TextField(blank=True, null=True, verbose_name='Observação')),
                ('data_registro', models.DateTimeField(auto_now_add=True, verbose_name='Data do Registro')),
                ('congregacao', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='contribuicoes', to='congregacoes.congregacao', verbose_name='Congregação')),
                ('membro', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='contribuicoes', to='membros.membro', verbose_name='Membro Contribuinte')),
            ],
            options={
                'verbose_name': 'Contribuição / Dízimo',
                'verbose_name_plural': 'Contribuições e Dízimos',
                'ordering': ['-data', '-id'],
            },
        ),
    ]
