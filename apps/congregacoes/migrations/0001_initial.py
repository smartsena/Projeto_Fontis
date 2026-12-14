from django.db import migrations, models
import django.contrib.gis.db.models.fields
import django.db.models.deletion

class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Congregacao',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('codigo_legado', models.CharField(blank=True, max_length=20, null=True, unique=True, verbose_name='Código Legado (Fcodigo)')),
                ('nome', models.CharField(max_length=150, verbose_name='Nome da Congregação')),
                ('tipo', models.CharField(choices=[('SEDE', 'Igreja Sede'), ('CONGREGACAO', 'Congregação / Filial'), ('PONTO_PREGACAO', 'Ponto de Pregação')], default='CONGREGACAO', max_length=20, verbose_name='Tipo de Unidade')),
                ('responsavel', models.CharField(blank=True, max_length=150, null=True, verbose_name='Pastor / Dirigente Responsável')),
                ('endereco', models.CharField(blank=True, max_length=200, null=True, verbose_name='Logradouro / Endereço')),
                ('numero', models.CharField(blank=True, max_length=20, null=True, verbose_name='Número')),
                ('complemento', models.CharField(blank=True, max_length=100, null=True, verbose_name='Complemento')),
                ('bairro', models.CharField(blank=True, max_length=100, null=True, verbose_name='Bairro')),
                ('cidade', models.CharField(default='Curitiba', max_length=100, verbose_name='Cidade')),
                ('uf', models.CharField(default='PR', max_length=2, verbose_name='UF')),
                ('cep', models.CharField(blank=True, max_length=10, null=True, verbose_name='CEP')),
                ('telefone', models.CharField(blank=True, max_length=30, null=True, verbose_name='Telefone de Contato')),
                ('email', models.EmailField(blank=True, max_length=254, null=True, verbose_name='E-mail')),
                ('data_fundacao', models.DateField(blank=True, null=True, verbose_name='Data de Inauguração / Fundação')),
                ('localizacao', django.contrib.gis.db.models.fields.PointField(blank=True, null=True, srid=4326, verbose_name='Coordenadas Geográficas (PostGIS)')),
                ('observacoes', models.TextField(blank=True, null=True, verbose_name='Observações Gerais')),
                ('ativo', models.BooleanField(default=True, verbose_name='Ativa?')),
                ('data_cadastro', models.DateTimeField(auto_now_add=True, verbose_name='Data de Cadastro')),
                ('data_atualizacao', models.DateTimeField(auto_now=True, verbose_name='Última Atualização')),
            ],
            options={
                'verbose_name': 'Congregação / Filial',
                'verbose_name_plural': 'Congregações e Filiais',
                'ordering': ['nome'],
            },
        ),
        migrations.CreateModel(
            name='Patrimonio',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('descricao', models.CharField(max_length=200, verbose_name='Descrição do Bem / Patrimônio')),
                ('quantidade', models.PositiveIntegerField(default=1, verbose_name='Quantidade')),
                ('valor_estimado', models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, verbose_name='Valor Estimado (R$)')),
                ('imovel_proprio', models.BooleanField(default=True, verbose_name='Imóvel / Bem Próprio?')),
                ('data_aquisicao', models.DateField(blank=True, null=True, verbose_name='Data de Aquisição')),
                ('observacoes', models.TextField(blank=True, null=True, verbose_name='Detalhes / Observações')),
                ('congregacao', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='patrimonios', to='congregacoes.congregacao', verbose_name='Congregação')),
            ],
            options={
                'verbose_name': 'Item Patrimonial',
                'verbose_name_plural': 'Bens e Patrimônio',
                'ordering': ['descricao'],
            },
        ),
    ]
