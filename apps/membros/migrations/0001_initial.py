from django.db import migrations, models
import django.contrib.gis.db.models.fields
import django.db.models.deletion

class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('congregacoes', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Membro',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('codigo_legado', models.CharField(blank=True, max_length=20, null=True, unique=True, verbose_name='Código Legado (Mcodigo)')),
                ('nome', models.CharField(max_length=150, verbose_name='Nome Completo')),
                ('sexo', models.CharField(choices=[('M', 'Masculino'), ('F', 'Feminino')], default='M', max_length=1, verbose_name='Sexo')),
                ('data_nascimento', models.DateField(blank=True, null=True, verbose_name='Data de Nascimento')),
                ('estado_civil', models.CharField(choices=[('SOLTEIRO', 'Solteiro(a)'), ('CASADO', 'Casado(a)'), ('VIUVO', 'Viúvo(a)'), ('DIVORCIADO', 'Divorciado(a)'), ('OUTRO', 'Outro')], default='SOLTEIRO', max_length=20, verbose_name='Estado Civil')),
                ('nacionalidade', models.CharField(default='Brasileira', max_length=50, verbose_name='Nacionalidade')),
                ('naturalidade', models.CharField(blank=True, max_length=100, null=True, verbose_name='Naturalidade (Cidade/UF)')),
                ('nome_pai', models.CharField(blank=True, max_length=150, null=True, verbose_name='Nome do Pai')),
                ('nome_mae', models.CharField(blank=True, max_length=150, null=True, verbose_name='Nome da Mãe')),
                ('conjuge', models.CharField(blank=True, max_length=150, null=True, verbose_name='Nome do Cônjuge')),
                ('data_casamento', models.DateField(blank=True, null=True, verbose_name='Data de Casamento')),
                ('cpf', models.CharField(blank=True, max_length=14, null=True, verbose_name='CPF')),
                ('rg', models.CharField(blank=True, max_length=30, null=True, verbose_name='RG / Órgão Emissor')),
                ('profissao', models.CharField(blank=True, max_length=100, null=True, verbose_name='Profissão')),
                ('endereco', models.CharField(blank=True, max_length=200, null=True, verbose_name='Logradouro / Rua')),
                ('numero', models.CharField(blank=True, max_length=20, null=True, verbose_name='Número')),
                ('complemento', models.CharField(blank=True, max_length=100, null=True, verbose_name='Complemento')),
                ('bairro', models.CharField(blank=True, max_length=100, null=True, verbose_name='Bairro')),
                ('cidade', models.CharField(default='Curitiba', max_length=100, verbose_name='Cidade')),
                ('uf', models.CharField(default='PR', max_length=2, verbose_name='UF')),
                ('cep', models.CharField(blank=True, max_length=10, null=True, verbose_name='CEP')),
                ('telefone_residencial', models.CharField(blank=True, max_length=20, null=True, verbose_name='Telefone Fixo')),
                ('telefone_celular', models.CharField(blank=True, max_length=20, null=True, verbose_name='Celular / WhatsApp')),
                ('email', models.EmailField(blank=True, max_length=254, null=True, verbose_name='E-mail')),
                ('cargo', models.CharField(choices=[('MEMBRO', 'Membro'), ('COOPERADOR', 'Cooperador / Auxiliar'), ('DIACONO', 'Diácono / Diaconisa'), ('PRESBITERO', 'Presbítero'), ('EVANGELISTA', 'Evangelista'), ('MISSIONARIO', 'Missionário(a)'), ('PASTOR', 'Pastor'), ('PASTOR_PRESIDENTE', 'Pastor Presidente'), ('DIRIGENTE', 'Dirigente de Congregação')], default='MEMBRO', max_length=30, verbose_name='Cargo / Função Eclesiástica')),
                ('situacao', models.CharField(choices=[('ATIVO', 'Ativo / Em Comunhão'), ('INATIVO', 'Inativo / Ausente'), ('TRANSFERIDO', 'Transferido para outra Congregação'), ('DISCIPLINADO', 'Em Disciplina'), ('FALECIDO', 'Falecido')], default='ATIVO', max_length=20, verbose_name='Situação do Membro')),
                ('batizado', models.BooleanField(default=True, verbose_name='Batizado nas Águas?')),
                ('data_batismo', models.DateField(blank=True, null=True, verbose_name='Data do Batismo nas Águas')),
                ('pastor_batismo', models.CharField(blank=True, max_length=150, null=True, verbose_name='Pastor que Batizou')),
                ('local_batismo', models.CharField(blank=True, max_length=150, null=True, verbose_name='Igreja / Local do Batismo')),
                ('batismo_espirito_santo', models.BooleanField(default=False, verbose_name='Batismo com Espírito Santo?')),
                ('data_admissao', models.DateField(blank=True, null=True, verbose_name='Data de Admissão no Rol')),
                ('forma_admissao', models.CharField(blank=True, default='Batismo', max_length=50, null=True, verbose_name='Forma de Admissão')),
                ('foto', models.ImageField(blank=True, null=True, upload_to='membros_fotos/', verbose_name='Foto do Membro')),
                ('observacoes', models.TextField(blank=True, null=True, verbose_name='Observações / Histórico')),
                ('localizacao', django.contrib.gis.db.models.fields.PointField(blank=True, null=True, srid=4326, verbose_name='Localização Residencial (PostGIS)')),
                ('data_cadastro', models.DateTimeField(auto_now_add=True, verbose_name='Data de Cadastro')),
                ('data_atualizacao', models.DateTimeField(auto_now=True, verbose_name='Última Atualização')),
                ('congregacao', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='membros', to='congregacoes.congregacao', verbose_name='Congregação')),
            ],
            options={
                'verbose_name': 'Membro',
                'verbose_name_plural': 'Membros',
                'ordering': ['nome'],
            },
        ),
    ]
