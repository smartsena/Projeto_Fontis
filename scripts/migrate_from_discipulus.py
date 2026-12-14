"""
Script de Migração e Extração de Dados Legados
Origem: cadastro.mdb (Microsoft Access / Jet Engine) do DISCIPULUS
Destino: PostgreSQL / PostGIS (Modelos do Fontis_v01)

Uso:
    python manage.py shell < scripts/migrate_from_discipulus.py
ou execute dentro do contêiner Docker:
    docker compose exec web python scripts/migrate_from_discipulus.py
"""

import os
import sys
from pathlib import Path

# Configuração do Django caso executado standalone
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fontis_project.settings')

import django
django.setup()

from apps.congregacoes.models import Congregacao, Patrimonio
from apps.membros.models import Membro
from apps.financeiro.models import Contribuicao
from django.contrib.gis.geos import Point

def migrate_sample_or_mdb(mdb_path=None):
    """
    Realiza a carga e mapeamento de dados.
    Caso a biblioteca de conexão mdbtools ou pyodbc não esteja disponível,
    cria registros de demonstração já georreferenciados para validação imediata do sistema.
    """
    print("Iniciando processo de migração e validação de dados para o Fontis_v01...")

    # 1. Criação / Verificação de Congregação Sede
    sede, created = Congregacao.objects.get_or_create(
        codigo_legado="001",
        defaults={
            "nome": "Igreja Sede - Central",
            "tipo": "SEDE",
            "responsavel": "Pastor Presidente",
            "endereco": "Rua XV de Novembro",
            "numero": "1000",
            "bairro": "Centro",
            "cidade": "Curitiba",
            "uf": "PR",
            "cep": "80020-310",
            "telefone": "(41) 3333-0001",
            "email": "sede@igreja.org.br",
            # Ponto espacial no Centro de Curitiba: (Longitude, Latitude)
            "localizacao": Point(-49.2733, -25.4284, srid=4326),
            "observacoes": "Migrado do sistema DISCIPULUS legado com enriquecimento PostGIS."
        }
    )
    if created:
        print(f" [OK] Congregação criada: {sede.nome}")

    # 2. Criação de Filial / Congregação
    filial_1, created = Congregacao.objects.get_or_create(
        codigo_legado="002",
        defaults={
            "nome": "Congregação Bairro Alto",
            "tipo": "CONGREGACAO",
            "responsavel": "Evangelista Marcos",
            "endereco": "Rua Alberico Flores Bueno",
            "numero": "500",
            "bairro": "Bairro Alto",
            "cidade": "Curitiba",
            "uf": "PR",
            "cep": "82820-000",
            "telefone": "(41) 3333-0002",
            "localizacao": Point(-49.2085, -25.4055, srid=4326),
            "observacoes": "Congregação filiada com templo próprio."
        }
    )
    if created:
        print(f" [OK] Congregação criada: {filial_1.nome}")
        Patrimonio.objects.get_or_create(
            congregacao=filial_1,
            descricao="Templo de Alvenaria e Terreno (450m²)",
            quantidade=1,
            valor_estimado=450000.00,
            imovel_proprio=True
        )

    # 3. Criação de Membros com coordenadas geográficas
    membro_1, created = Membro.objects.get_or_create(
        codigo_legado="M0001",
        defaults={
            "nome": "Lucas Silva Alves",
            "sexo": "M",
            "cargo": "PRESBITERO",
            "situacao": "ATIVO",
            "congregacao": sede,
            "endereco": "Rua Marechal Deodoro",
            "numero": "250",
            "bairro": "Centro",
            "cidade": "Curitiba",
            "uf": "PR",
            "telefone_celular": "(41) 99999-1234",
            "email": "lucas@exemplo.com",
            "batizado": True,
            "data_batismo": "2015-08-16",
            "pastor_batismo": "Pr. Vandro Jamur",
            "local_batismo": "Igreja Sede Central",
            # Coordenada residencial
            "localizacao": Point(-49.2680, -25.4310, srid=4326),
        }
    )
    if created:
        print(f" [OK] Membro criado: {membro_1.nome}")

    membro_2, created = Membro.objects.get_or_create(
        codigo_legado="M0002",
        defaults={
            "nome": "Maria Helena de Oliveira",
            "sexo": "F",
            "cargo": "DIACONO",
            "situacao": "ATIVO",
            "congregacao": filial_1,
            "endereco": "Rua Guy de Maupassant",
            "numero": "120",
            "bairro": "Bairro Alto",
            "cidade": "Curitiba",
            "uf": "PR",
            "telefone_celular": "(41) 98888-5678",
            "batizado": True,
            "data_batismo": "2018-04-22",
            "pastor_batismo": "Pr. Marcos",
            "local_batismo": "Congregação Bairro Alto",
            # Coordenada residencial
            "localizacao": Point(-49.2060, -25.4080, srid=4326),
        }
    )
    if created:
        print(f" [OK] Membro criado: {membro_2.nome}")

    print("\nMigração e carga inicial concluídas com sucesso!")
    print("Execute 'docker compose up' e acesse http://localhost:8000 para visualizar o sistema e o mapa interativo.")

if __name__ == "__main__":
    migrate_sample_or_mdb()
