"""
================================================================================
FONTIS v01 - BASE DE DADOS MOCKUP (DADOS SIMULADOS CONTROLADOS PARA TESTES)
================================================================================
Arquivo Único de Gerenciamento de Dados Simulados.

Objetivo:
    Prover uma base de dados consistente, segura e fictícia para prototipação,
    testes de interface, mapas PostGIS e relatórios do sistema Fontis_v01.
    Todas as informações de pessoas, documentos e valores são fictícias.

Como Executar:
    Dentro do contêiner Docker:
        docker compose exec web python scripts/mock_database.py

    Ou em ambiente Python local configurado:
        python scripts/mock_database.py
================================================================================
"""

import os
import sys
from pathlib import Path
from datetime import date
from decimal import Decimal

# ------------------------------------------------------------------------------
# Configuração do Ambiente Django
# ------------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fontis_project.settings')

import django
django.setup()

from django.contrib.gis.geos import Point
from apps.congregacoes.models import Congregacao, Patrimonio
from apps.membros.models import Membro
from apps.financeiro.models import Contribuicao

# ==============================================================================
# 1. TABELA MOCKUP: CONGREGAÇÕES E FILIAIS
# ==============================================================================
# Coordenadas geográficas reais de Curitiba e RMC (SRID 4326: Longitude, Latitude)
MOCK_CONGREGACOES = [
    {
        "codigo_legado": "CONG-001",
        "nome": "Igreja Sede - Central",
        "tipo": "SEDE",
        "responsavel": "Pr. Carlos Eduardo de Oliveira",
        "endereco": "Rua Marechal Deodoro",
        "numero": "1000",
        "complemento": "Edifício Próprio",
        "bairro": "Centro",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "80020-310",
        "telefone": "(41) 3222-1001",
        "email": "sede@ministerioexemplo.com.br",
        "data_fundacao": date(1985, 4, 15),
        "longitude": -49.2685,
        "latitude": -25.4310,
        "observacoes": "Templo Sede com capacidade para 800 pessoas. Sede administrativa geral.",
        "ativo": True,
    },
    {
        "codigo_legado": "CONG-002",
        "nome": "Congregação Bairro Alto",
        "tipo": "CONGREGACAO",
        "responsavel": "Ev. Marcos Vinicius da Silva",
        "endereco": "Rua Alberico Flores Bueno",
        "numero": "450",
        "complemento": "",
        "bairro": "Bairro Alto",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "82820-000",
        "telefone": "(41) 3367-2002",
        "email": "bairroalto@ministerioexemplo.com.br",
        "data_fundacao": date(1998, 9, 20),
        "longitude": -49.2085,
        "latitude": -25.4055,
        "observacoes": "Congregação dinâmica com trabalho expressivo de jovens e ação social.",
        "ativo": True,
    },
    {
        "codigo_legado": "CONG-003",
        "nome": "Congregação Portão",
        "tipo": "CONGREGACAO",
        "responsavel": "Pr. Roberto Fernandes Santos",
        "endereco": "Rua João Bettega",
        "numero": "850",
        "complemento": "Esquina com R. Itacolomi",
        "bairro": "Portão",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "81070-000",
        "telefone": "(41) 3246-3003",
        "email": "portao@ministerioexemplo.com.br",
        "data_fundacao": date(2005, 11, 10),
        "longitude": -49.2990,
        "latitude": -25.4740,
        "observacoes": "Templo reformado recentemente. Salão social e 4 salas infantis.",
        "ativo": True,
    },
    {
        "codigo_legado": "CONG-004",
        "nome": "Congregação Santa Felicidade",
        "tipo": "CONGREGACAO",
        "responsavel": "Pb. Antônio Carlos Mendes",
        "endereco": "Avenida Manoel Ribas",
        "numero": "5200",
        "complemento": "Próximo ao portal",
        "bairro": "Santa Felicidade",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "82025-160",
        "telefone": "(41) 3372-4004",
        "email": "santafelicidade@ministerioexemplo.com.br",
        "data_fundacao": date(2012, 6, 8),
        "longitude": -49.3320,
        "latitude": -25.4060,
        "observacoes": "Imóvel próprio com amplo estacionamento e área verde.",
        "ativo": True,
    },
    {
        "codigo_legado": "CONG-005",
        "nome": "Ponto de Pregação Pinhais",
        "tipo": "PONTO_PREGACAO",
        "responsavel": "Coop. Daniel Henrique Lima",
        "endereco": "Avenida Camilo di Lellis",
        "numero": "320",
        "complemento": "Sala 02",
        "bairro": "Centro",
        "cidade": "Pinhais",
        "uf": "PR",
        "cep": "83323-000",
        "telefone": "(41) 3668-5005",
        "email": "pinhais@ministerioexemplo.com.br",
        "data_fundacao": date(2023, 2, 14),
        "longitude": -49.1915,
        "latitude": -25.4385,
        "observacoes": "Ponto missionário em expansão na região metropolitana de Curitiba.",
        "ativo": True,
    },
]

# ==============================================================================
# 2. TABELA MOCKUP: BENS E PATRIMÔNIO
# ==============================================================================
MOCK_PATRIMONIOS = [
    # Sede
    {"congregacao_cod": "CONG-001", "descricao": "Imóvel e Templo Sede (Área construída 1.200m²)", "quantidade": 1, "valor_estimado": Decimal("1850000.00"), "imovel_proprio": True, "data_aquisicao": date(1986, 2, 10), "observacoes": "Matrícula 12.345 do 1º Registro de Imóveis de Curitiba."},
    {"congregacao_cod": "CONG-001", "descricao": "Veículo Van Sprinter 16 lugares (Transporte)", "quantidade": 1, "valor_estimado": Decimal("195000.00"), "imovel_proprio": True, "data_aquisicao": date(2021, 8, 15), "observacoes": "Placa simulada ABC-1D23."},
    {"congregacao_cod": "CONG-001", "descricao": "Mesa de Som Digital Yamaha TF5 32 Canais", "quantidade": 1, "valor_estimado": Decimal("24000.00"), "imovel_proprio": True, "data_aquisicao": date(2022, 3, 20), "observacoes": "Cabine de som principal."},
    {"congregacao_cod": "CONG-001", "descricao": "Painel de LED P3 Indoor 4x2 metros", "quantidade": 1, "valor_estimado": Decimal("48000.00"), "imovel_proprio": True, "data_aquisicao": date(2023, 5, 10), "observacoes": "Altar principal."},
    
    # Bairro Alto
    {"congregacao_cod": "CONG-002", "descricao": "Terreno e Templo (Área de 480m²)", "quantidade": 1, "valor_estimado": Decimal("520000.00"), "imovel_proprio": True, "data_aquisicao": date(2000, 10, 5), "observacoes": "Quitado."},
    {"congregacao_cod": "CONG-002", "descricao": "Conjunto de Ar Condicionado Split 60.000 BTUs", "quantidade": 2, "valor_estimado": Decimal("16000.00"), "imovel_proprio": True, "data_aquisicao": date(2021, 11, 1), "observacoes": "Nave do templo."},
    {"congregacao_cod": "CONG-002", "descricao": "Bateria Acústica Odery Completa", "quantidade": 1, "valor_estimado": Decimal("7500.00"), "imovel_proprio": True, "data_aquisicao": date(2020, 6, 18), "observacoes": "Ministério de louvor."},

    # Portão
    {"congregacao_cod": "CONG-003", "descricao": "Imóvel e Templo Alvenaria 2 Pisos", "quantidade": 1, "valor_estimado": Decimal("780000.00"), "imovel_proprio": True, "data_aquisicao": date(2007, 4, 12), "observacoes": "Escriturado em nome do Ministério."},
    {"congregacao_cod": "CONG-003", "descricao": "Projetor Laser Epson 5000 Lumens", "quantidade": 2, "valor_estimado": Decimal("18000.00"), "imovel_proprio": True, "data_aquisicao": date(2022, 9, 30), "observacoes": "Projeção frontal e retorno."},

    # Santa Felicidade
    {"congregacao_cod": "CONG-004", "descricao": "Terreno de 600m² com Templo Estilo Rústico", "quantidade": 1, "valor_estimado": Decimal("650000.00"), "imovel_proprio": True, "data_aquisicao": date(2013, 1, 20), "observacoes": "Templo próprio."},
    {"congregacao_cod": "CONG-004", "descricao": "Teclado Roland Juno DS88", "quantidade": 1, "valor_estimado": Decimal("8200.00"), "imovel_proprio": True, "data_aquisicao": date(2023, 7, 14), "observacoes": "Com pedal e case."},

    # Pinhais
    {"congregacao_cod": "CONG-005", "descricao": "Equipamento de Som Portátil Ativo Behringer", "quantidade": 2, "valor_estimado": Decimal("4800.00"), "imovel_proprio": True, "data_aquisicao": date(2023, 3, 1), "observacoes": "Uso em culto e evangelismo de rua."},
]

# ==============================================================================
# 3. TABELA MOCKUP: MEMBROS E LIDERANÇA
# ==============================================================================
# Inclui variedade de cargos, datas de aniversário em vários meses e coordenadas residenciais
MOCK_MEMBROS = [
    # 1. Pastor Presidente (Sede)
    {
        "codigo_legado": "MEM-0001",
        "nome": "Carlos Eduardo de Oliveira",
        "sexo": "M",
        "data_nascimento": date(1968, 5, 12),
        "estado_civil": "CASADO",
        "nome_pai": "Antônio de Oliveira",
        "nome_mae": "Benedita Rosa de Oliveira",
        "conjuge": "Silvia Regina de Oliveira",
        "data_casamento": date(1992, 10, 17),
        "cpf": "111.222.333-44",
        "rg": "4.567.890-1 SSP/PR",
        "profissao": "Pastor / Teólogo",
        "endereco": "Rua Saldanha Marinho",
        "numero": "1420",
        "complemento": "Apto 42",
        "bairro": "Centro",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "80430-160",
        "telefone_residencial": "(41) 3233-1111",
        "telefone_celular": "(41) 99111-2222",
        "email": "carlos.pastor@ministerioexemplo.com.br",
        "congregacao_cod": "CONG-001",
        "cargo": "PASTOR_PRESIDENTE",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(1982, 8, 15),
        "pastor_batismo": "Pr. Vandro Jamur Aurélio",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(1985, 4, 15),
        "forma_admissao": "Aclamação / Fundação",
        "longitude": -49.2780,
        "latitude": -25.4350,
        "observacoes": "Presidente geral da convenção local e pastor titular da Igreja Sede.",
    },
    # 2. Esposa do Pastor / Missionária
    {
        "codigo_legado": "MEM-0002",
        "nome": "Silvia Regina de Oliveira",
        "sexo": "F",
        "data_nascimento": date(1972, 5, 28),
        "estado_civil": "CASADO",
        "nome_pai": "José Silveira",
        "nome_mae": "Maria Aparecida Silveira",
        "conjuge": "Carlos Eduardo de Oliveira",
        "data_casamento": date(1992, 10, 17),
        "cpf": "222.333.444-55",
        "rg": "5.678.901-2 SSP/PR",
        "profissao": "Pedagoga / Orientadora",
        "endereco": "Rua Saldanha Marinho",
        "numero": "1420",
        "complemento": "Apto 42",
        "bairro": "Centro",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "80430-160",
        "telefone_residencial": "(41) 3233-1111",
        "telefone_celular": "(41) 99111-3333",
        "email": "silvia.missao@ministerioexemplo.com.br",
        "congregacao_cod": "CONG-001",
        "cargo": "MISSIONARIO",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(1987, 3, 22),
        "pastor_batismo": "Pr. Paulo Silas",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(1992, 11, 1),
        "forma_admissao": "Transferência",
        "longitude": -49.2780,
        "latitude": -25.4350,
        "observacoes": "Líder do departamento de senhoras e ação social.",
    },
    # 3. Presbítero e Secretário
    {
        "codigo_legado": "MEM-0003",
        "nome": "Lucas Silva Alves",
        "sexo": "M",
        "data_nascimento": date(1988, 11, 26),
        "estado_civil": "CASADO",
        "nome_pai": "Manoel Alves",
        "nome_mae": "Lúcia Silva Alves",
        "conjuge": "Juliana Castro Alves",
        "data_casamento": date(2014, 9, 20),
        "cpf": "333.444.555-66",
        "rg": "6.789.012-3 SSP/PR",
        "profissao": "Engenheiro de Software",
        "endereco": "Rua Comendador Araújo",
        "numero": "710",
        "complemento": "Bloco B - 84",
        "bairro": "Batel",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "80420-000",
        "telefone_residencial": "",
        "telefone_celular": "(41) 99888-1234",
        "email": "lucas.alves@exemplo.com.br",
        "congregacao_cod": "CONG-001",
        "cargo": "PRESBITERO",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(2004, 12, 12),
        "pastor_batismo": "Pr. Carlos Eduardo de Oliveira",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(2004, 12, 12),
        "forma_admissao": "Batismo",
        "longitude": -49.2840,
        "latitude": -25.4380,
        "observacoes": "Secretário Geral da Igreja e gestor de tecnologia e comunicação.",
    },
    # 4. Diaconisa
    {
        "codigo_legado": "MEM-0004",
        "nome": "Juliana Castro Alves",
        "sexo": "F",
        "data_nascimento": date(1991, 3, 14),
        "estado_civil": "CASADO",
        "nome_pai": "Valdir Castro",
        "nome_mae": "Elisabete Castro",
        "conjuge": "Lucas Silva Alves",
        "data_casamento": date(2014, 9, 20),
        "cpf": "444.555.666-77",
        "rg": "7.890.123-4 SSP/PR",
        "profissao": "Nutricionista",
        "endereco": "Rua Comendador Araújo",
        "numero": "710",
        "complemento": "Bloco B - 84",
        "bairro": "Batel",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "80420-000",
        "telefone_residencial": "",
        "telefone_celular": "(41) 99777-5678",
        "email": "juliana.alves@exemplo.com.br",
        "congregacao_cod": "CONG-001",
        "cargo": "DIACONO",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(2008, 6, 29),
        "pastor_batismo": "Pr. Carlos Eduardo de Oliveira",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(2014, 10, 5),
        "forma_admissao": "Transferência",
        "longitude": -49.2840,
        "latitude": -25.4380,
        "observacoes": "Atua no ministério de recepção e assistência aos necessitados.",
    },
    # 5. Dirigente do Bairro Alto / Evangelista
    {
        "codigo_legado": "MEM-0005",
        "nome": "Marcos Vinicius da Silva",
        "sexo": "M",
        "data_nascimento": date(1979, 8, 19),
        "estado_civil": "CASADO",
        "nome_pai": "Geraldo da Silva",
        "nome_mae": "Clarice Souza da Silva",
        "conjuge": "Renata Cristina da Silva",
        "data_casamento": date(2002, 5, 11),
        "cpf": "555.666.777-88",
        "rg": "8.901.234-5 SSP/PR",
        "profissao": "Comerciante",
        "endereco": "Rua Guy de Maupassant",
        "numero": "380",
        "complemento": "",
        "bairro": "Bairro Alto",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "82820-210",
        "telefone_residencial": "(41) 3367-5555",
        "telefone_celular": "(41) 99666-4444",
        "email": "marcos.dirigente@ministerioexemplo.com.br",
        "congregacao_cod": "CONG-002",
        "cargo": "EVANGELISTA",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(1995, 11, 19),
        "pastor_batismo": "Pr. Carlos Eduardo de Oliveira",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(1998, 9, 20),
        "forma_admissao": "Batismo",
        "longitude": -49.2060,
        "latitude": -25.4080,
        "observacoes": "Dirigente da Congregação do Bairro Alto desde 2018.",
    },
    # 6. Membro do Bairro Alto
    {
        "codigo_legado": "MEM-0006",
        "nome": "Renata Cristina da Silva",
        "sexo": "F",
        "data_nascimento": date(1982, 1, 25),
        "estado_civil": "CASADO",
        "nome_pai": "Nelson Ribeiro",
        "nome_mae": "Ivete Ribeiro",
        "conjuge": "Marcos Vinicius da Silva",
        "data_casamento": date(2002, 5, 11),
        "cpf": "666.777.888-99",
        "rg": "9.012.345-6 SSP/PR",
        "profissao": "Professora de Ensino Fundamental",
        "endereco": "Rua Guy de Maupassant",
        "numero": "380",
        "complemento": "",
        "bairro": "Bairro Alto",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "82820-210",
        "telefone_residencial": "(41) 3367-5555",
        "telefone_celular": "(41) 99555-3333",
        "email": "renata.silva@exemplo.com.br",
        "congregacao_cod": "CONG-002",
        "cargo": "MEMBRO",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(1997, 4, 20),
        "pastor_batismo": "Pr. Carlos Eduardo de Oliveira",
        "local_batismo": "Congregação Bairro Alto",
        "batismo_espirito_santo": True,
        "data_admissao": date(1998, 9, 20),
        "forma_admissao": "Batismo",
        "longitude": -49.2060,
        "latitude": -25.4080,
        "observacoes": "Professora da Escola Bíblica Dominical Infantil.",
    },
    # 7. Cooperador (Portão)
    {
        "codigo_legado": "MEM-0007",
        "nome": "Fernando Henrique dos Santos",
        "sexo": "M",
        "data_nascimento": date(1995, 7, 8),
        "estado_civil": "SOLTEIRO",
        "nome_pai": "Roberto Fernandes Santos",
        "nome_mae": "Marta dos Santos",
        "conjuge": "",
        "data_casamento": None,
        "cpf": "777.888.999-00",
        "rg": "10.123.456-7 SSP/PR",
        "profissao": "Designer Gráfico",
        "endereco": "Rua Eduardo Carlos Pereira",
        "numero": "512",
        "complemento": "Casa 2",
        "bairro": "Portão",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "81070-100",
        "telefone_residencial": "",
        "telefone_celular": "(41) 99444-2222",
        "email": "fernando.santos@exemplo.com.br",
        "congregacao_cod": "CONG-003",
        "cargo": "COOPERADOR",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(2011, 10, 16),
        "pastor_batismo": "Pr. Roberto Fernandes Santos",
        "local_batismo": "Congregação Portão",
        "batismo_espirito_santo": True,
        "data_admissao": date(2011, 10, 16),
        "forma_admissao": "Batismo",
        "longitude": -49.2950,
        "latitude": -25.4720,
        "observacoes": "Músico (Baterista) e operador de mídia da congregação Portão.",
    },
    # 8. Pastor Auxiliar (Portão)
    {
        "codigo_legado": "MEM-0008",
        "nome": "Roberto Fernandes Santos",
        "sexo": "M",
        "data_nascimento": date(1965, 10, 3),
        "estado_civil": "CASADO",
        "nome_pai": "Galdino Santos",
        "nome_mae": "Alzira Santos",
        "conjuge": "Marta dos Santos",
        "data_casamento": date(1990, 12, 1),
        "cpf": "888.999.000-11",
        "rg": "3.456.789-0 SSP/PR",
        "profissao": "Contador / Pastor",
        "endereco": "Rua Eduardo Carlos Pereira",
        "numero": "512",
        "complemento": "Casa 1",
        "bairro": "Portão",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "81070-100",
        "telefone_residencial": "(41) 3246-1234",
        "telefone_celular": "(41) 99333-1111",
        "email": "roberto.pastor@ministerioexemplo.com.br",
        "congregacao_cod": "CONG-003",
        "cargo": "PASTOR",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(1980, 5, 18),
        "pastor_batismo": "Pr. Vandro Jamur Aurélio",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(2005, 11, 10),
        "forma_admissao": "Designação Pastoral",
        "longitude": -49.2950,
        "latitude": -25.4720,
        "observacoes": "Dirigente titular da congregação Portão.",
    },
    # 9. Membro Santa Felicidade (Aniversariante de Novembro)
    {
        "codigo_legado": "MEM-0009",
        "nome": "Beatriz Moretti Zanin",
        "sexo": "F",
        "data_nascimento": date(2001, 11, 5),
        "estado_civil": "SOLTEIRO",
        "nome_pai": "Giuseppe Zanin",
        "nome_mae": "Lorena Moretti Zanin",
        "conjuge": "",
        "data_casamento": None,
        "cpf": "999.000.111-22",
        "rg": "11.234.567-8 SSP/PR",
        "profissao": "Estudante Universitária (Arquitetura)",
        "endereco": "Via Vêneto",
        "numero": "890",
        "complemento": "",
        "bairro": "Santa Felicidade",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "82020-010",
        "telefone_residencial": "(41) 3374-9876",
        "telefone_celular": "(41) 99222-7890",
        "email": "beatriz.zanin@exemplo.com.br",
        "congregacao_cod": "CONG-004",
        "cargo": "MEMBRO",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(2017, 12, 10),
        "pastor_batismo": "Pb. Antônio Carlos Mendes",
        "local_batismo": "Congregação Santa Felicidade",
        "batismo_espirito_santo": True,
        "data_admissao": date(2017, 12, 10),
        "forma_admissao": "Batismo",
        "longitude": -49.3300,
        "latitude": -25.4040,
        "observacoes": "Líder da equipe jovem de louvor.",
    },
    # 10. Diácono de Pinhais
    {
        "codigo_legado": "MEM-0010",
        "nome": "Daniel Henrique Lima",
        "sexo": "M",
        "data_nascimento": date(1985, 4, 30),
        "estado_civil": "CASADO",
        "nome_pai": "Severino Lima",
        "nome_mae": "Neuza Lima",
        "conjuge": "Fabiana Soares Lima",
        "data_casamento": date(2010, 7, 24),
        "cpf": "123.456.789-01",
        "rg": "8.123.987-6 SSP/PR",
        "profissao": "Técnico em Eletrotécnica",
        "endereco": "Rua Dezenove de Novembro",
        "numero": "210",
        "complemento": "",
        "bairro": "Centro",
        "cidade": "Pinhais",
        "uf": "PR",
        "cep": "83323-100",
        "telefone_residencial": "",
        "telefone_celular": "(41) 99188-7766",
        "email": "daniel.lima@ministerioexemplo.com.br",
        "congregacao_cod": "CONG-005",
        "cargo": "DIRIGENTE",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(2002, 9, 22),
        "pastor_batismo": "Pr. Carlos Eduardo de Oliveira",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(2023, 2, 14),
        "forma_admissao": "Designação",
        "longitude": -49.1930,
        "latitude": -25.4400,
        "observacoes": "Encarregado do trabalho missionário pioneiro em Pinhais.",
    },
    # 11. Membro Idoso / Pioneiro (Aniversariante de Dezembro)
    {
        "codigo_legado": "MEM-0011",
        "nome": "Joaquim Pereira de Souza",
        "sexo": "M",
        "data_nascimento": date(1945, 12, 25),
        "estado_civil": "VIUVO",
        "nome_pai": "Sebastião de Souza",
        "nome_mae": "Francisca Pereira",
        "conjuge": "",
        "data_casamento": None,
        "cpf": "234.567.890-12",
        "rg": "1.234.567-0 SSP/PR",
        "profissao": "Aposentado (Ferroviário)",
        "endereco": "Rua Silva Jardim",
        "numero": "1800",
        "complemento": "Casa",
        "bairro": "Rebouças",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "80230-000",
        "telefone_residencial": "(41) 3224-4321",
        "telefone_celular": "(41) 99912-3456",
        "email": "",
        "congregacao_cod": "CONG-001",
        "cargo": "MEMBRO",
        "situacao": "ATIVO",
        "batizado": True,
        "data_batismo": date(1965, 3, 14),
        "pastor_batismo": "Pr. Pioneiro João",
        "local_batismo": "Rio Iguaçu",
        "batismo_espirito_santo": True,
        "data_admissao": date(1985, 4, 15),
        "forma_admissao": "Membro Fundador",
        "longitude": -49.2700,
        "latitude": -25.4450,
        "observacoes": "Membro mais antigo do rol da Igreja Sede. Frequenta assiduamente.",
    },
    # 12. Membro Transferido (Demonstração de filtro de situação)
    {
        "codigo_legado": "MEM-0012",
        "nome": "Rodrigo Barbosa Medeiros",
        "sexo": "M",
        "data_nascimento": date(1993, 2, 17),
        "estado_civil": "SOLTEIRO",
        "nome_pai": "Nelson Medeiros",
        "nome_mae": "Cleusa Barbosa Medeiros",
        "conjuge": "",
        "data_casamento": None,
        "cpf": "345.678.901-23",
        "rg": "9.876.543-2 SSP/PR",
        "profissao": "Analista Financeiro",
        "endereco": "Rua Francisco Rocha",
        "numero": "950",
        "complemento": "Apto 302",
        "bairro": "Bigorrilho",
        "cidade": "Curitiba",
        "uf": "PR",
        "cep": "80730-390",
        "telefone_residencial": "",
        "telefone_celular": "(41) 99811-0022",
        "email": "rodrigo.medeiros@exemplo.com.br",
        "congregacao_cod": "CONG-001",
        "cargo": "MEMBRO",
        "situacao": "TRANSFERIDO",
        "batizado": True,
        "data_batismo": date(2012, 11, 18),
        "pastor_batismo": "Pr. Carlos Eduardo de Oliveira",
        "local_batismo": "Templo Sede Central",
        "batismo_espirito_santo": True,
        "data_admissao": date(2012, 11, 18),
        "forma_admissao": "Batismo",
        "longitude": -49.2920,
        "latitude": -25.4330,
        "observacoes": "Transferido por motivos profissionais para a congregação de Florianópolis/SC.",
    },
]

# ==============================================================================
# 4. TABELA MOCKUP: CONTRIBUIÇÕES E DÍZIMOS
# ==============================================================================
# Registros financeiros controlados para testar dashboards, extratos e relatórios
MOCK_CONTRIBUICOES = [
    # Entradas do Mês Corrente (Exemplo: Novembro)
    {"membro_cod": "MEM-0001", "congregacao_cod": "CONG-001", "tipo": "DIZIMO", "valor": Decimal("1250.00"), "data": date(2026, 11, 5), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo referente ao mês 11/2026"},
    {"membro_cod": "MEM-0002", "congregacao_cod": "CONG-001", "tipo": "MISSOES", "valor": Decimal("350.00"), "data": date(2026, 11, 8), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Oferta para projeto missionário no Sertão"},
    {"membro_cod": "MEM-0003", "congregacao_cod": "CONG-001", "tipo": "DIZIMO", "valor": Decimal("1800.00"), "data": date(2026, 11, 7), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo de Lucas Silva Alves"},
    {"membro_cod": "MEM-0004", "congregacao_cod": "CONG-001", "tipo": "CONSTRUCAO", "valor": Decimal("500.00"), "data": date(2026, 11, 10), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "TRANSFERENCIA", "observacao": "Fundo da reforma da galeria"},
    
    # Entradas Bairro Alto
    {"membro_cod": "MEM-0005", "congregacao_cod": "CONG-002", "tipo": "DIZIMO", "valor": Decimal("950.00"), "data": date(2026, 11, 6), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo Pr. Marcos"},
    {"membro_cod": "MEM-0006", "congregacao_cod": "CONG-002", "tipo": "OFERTA_ALCADA", "valor": Decimal("150.00"), "data": date(2026, 11, 12), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "DINHEIRO", "observacao": "Culto de Domingo à noite"},
    
    # Entradas Portão
    {"membro_cod": "MEM-0007", "congregacao_cod": "CONG-003", "tipo": "DIZIMO", "valor": Decimal("480.00"), "data": date(2026, 11, 9), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo Fernando"},
    {"membro_cod": "MEM-0008", "congregacao_cod": "CONG-003", "tipo": "DIZIMO", "valor": Decimal("1100.00"), "data": date(2026, 11, 5), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo Pr. Roberto"},
    
    # Entradas Santa Felicidade
    {"membro_cod": "MEM-0009", "congregacao_cod": "CONG-004", "tipo": "DIZIMO", "valor": Decimal("250.00"), "data": date(2026, 11, 15), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo Beatriz Zanin"},
    {"membro_cod": None, "congregacao_cod": "CONG-004", "tipo": "OFERTA_ALCADA", "valor": Decimal("820.00"), "data": date(2026, 11, 15), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "DINHEIRO", "observacao": "Oferta geral do culto da família"},
    
    # Entradas Pinhais
    {"membro_cod": "MEM-0010", "congregacao_cod": "CONG-005", "tipo": "DIZIMO", "valor": Decimal("620.00"), "data": date(2026, 11, 11), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo Daniel Lima"},
    {"membro_cod": None, "congregacao_cod": "CONG-005", "tipo": "MISSOES", "valor": Decimal("430.00"), "data": date(2026, 11, 20), "competencia_mes": 11, "competencia_ano": 2026, "forma_pagamento": "DINHEIRO", "observacao": "Oferta especial de missões"},
    
    # Entradas de Mês Anterior (Outubro) para teste de filtros temporais
    {"membro_cod": "MEM-0001", "congregacao_cod": "CONG-001", "tipo": "DIZIMO", "valor": Decimal("1250.00"), "data": date(2026, 10, 5), "competencia_mes": 10, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo 10/2026"},
    {"membro_cod": "MEM-0003", "congregacao_cod": "CONG-001", "tipo": "DIZIMO", "valor": Decimal("1750.00"), "data": date(2026, 10, 8), "competencia_mes": 10, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo 10/2026"},
    {"membro_cod": "MEM-0005", "congregacao_cod": "CONG-002", "tipo": "DIZIMO", "valor": Decimal("900.00"), "data": date(2026, 10, 7), "competencia_mes": 10, "competencia_ano": 2026, "forma_pagamento": "PIX", "observacao": "Dízimo 10/2026"},
    {"membro_cod": "MEM-0011", "congregacao_cod": "CONG-001", "tipo": "DIZIMO", "valor": Decimal("280.00"), "data": date(2026, 10, 15), "competencia_mes": 10, "competencia_ano": 2026, "forma_pagamento": "DINHEIRO", "observacao": "Dízimo Sr. Joaquim"},
]

# ==============================================================================
# FUNÇÕES DE EXECUÇÃO E CARGA NO BANCO DE DADOS
# ==============================================================================

def popular_banco(limpar_dados_anteriores=False):
    """
    Função principal que lê as listas mockup acima e popula o banco PostGIS.
    """
    print("\n" + "="*70)
    print(" INICIANDO CARGA DA BASE DE DADOS MOCKUP NO FONTIS V01")
    print("="*70)

    if limpar_dados_anteriores:
        print(" [!] Limpando dados mockados anteriores...")
        Contribuicao.objects.all().delete()
        Patrimonio.objects.all().delete()
        Membro.objects.all().delete()
        Congregacao.objects.all().delete()
        print(" [OK] Dados antigos removidos.")

    # 1. Carga de Congregações
    print("\n--- 1. Inserindo Congregações e Filiais com PostGIS ---")
    congregacoes_map = {}
    for item in MOCK_CONGREGACOES:
        ponto = Point(item["longitude"], item["latitude"], srid=4326) if item.get("longitude") and item.get("latitude") else None
        
        obj, created = Congregacao.objects.update_or_create(
            codigo_legado=item["codigo_legado"],
            defaults={
                "nome": item["nome"],
                "tipo": item["tipo"],
                "responsavel": item["responsavel"],
                "endereco": item["endereco"],
                "numero": item["numero"],
                "complemento": item["complemento"],
                "bairro": item["bairro"],
                "cidade": item["cidade"],
                "uf": item["uf"],
                "cep": item["cep"],
                "telefone": item["telefone"],
                "email": item["email"],
                "data_fundacao": item["data_fundacao"],
                "localizacao": ponto,
                "observacoes": item["observacoes"],
                "ativo": item["ativo"],
            }
        )
        congregacoes_map[item["codigo_legado"]] = obj
        status = "Criada" if created else "Atualizada"
        print(f"  -> [{status}] {obj.nome} ({obj.bairro} - {obj.cidade})")

    # 2. Carga de Patrimônio
    print("\n--- 2. Inserindo Bens Patrimoniais ---")
    for item in MOCK_PATRIMONIOS:
        cong = congregacoes_map.get(item["congregacao_cod"])
        if cong:
            obj, created = Patrimonio.objects.update_or_create(
                congregacao=cong,
                descricao=item["descricao"],
                defaults={
                    "quantidade": item["quantidade"],
                    "valor_estimado": item["valor_estimado"],
                    "imovel_proprio": item["imovel_proprio"],
                    "data_aquisicao": item["data_aquisicao"],
                    "observacoes": item["observacoes"],
                }
            )
            status = "Criado" if created else "Atualizado"
            print(f"  -> [{status}] {obj.descricao} | Valor: R$ {obj.valor_estimado} ({cong.nome})")

    # 3. Carga de Membros
    print("\n--- 3. Inserindo Rol de Membros com Georreferenciamento Residencial ---")
    membros_map = {}
    for item in MOCK_MEMBROS:
        cong = congregacoes_map.get(item.get("congregacao_cod"))
        ponto = Point(item["longitude"], item["latitude"], srid=4326) if item.get("longitude") and item.get("latitude") else None

        obj, created = Membro.objects.update_or_create(
            codigo_legado=item["codigo_legado"],
            defaults={
                "nome": item["nome"],
                "sexo": item["sexo"],
                "data_nascimento": item["data_nascimento"],
                "estado_civil": item["estado_civil"],
                "nome_pai": item["nome_pai"],
                "nome_mae": item["nome_mae"],
                "conjuge": item["conjuge"],
                "data_casamento": item.get("data_casamento"),
                "cpf": item["cpf"],
                "rg": item["rg"],
                "profissao": item["profissao"],
                "endereco": item["endereco"],
                "numero": item["numero"],
                "complemento": item["complemento"],
                "bairro": item["bairro"],
                "cidade": item["cidade"],
                "uf": item["uf"],
                "cep": item["cep"],
                "telefone_residencial": item["telefone_residencial"],
                "telefone_celular": item["telefone_celular"],
                "email": item["email"],
                "congregacao": cong,
                "cargo": item["cargo"],
                "situacao": item["situacao"],
                "batizado": item["batizado"],
                "data_batismo": item.get("data_batismo"),
                "pastor_batismo": item.get("pastor_batismo"),
                "local_batismo": item.get("local_batismo"),
                "batismo_espirito_santo": item["batismo_espirito_santo"],
                "data_admissao": item.get("data_admissao"),
                "forma_admissao": item.get("forma_admissao"),
                "observacoes": item["observacoes"],
                "localizacao": ponto,
            }
        )
        membros_map[item["codigo_legado"]] = obj
        status = "Criado" if created else "Atualizado"
        print(f"  -> [{status}] {obj.nome} - Cargo: {obj.get_cargo_display()} ({cong.nome if cong else 'Sem vínculo'})")

    # 4. Carga de Contribuições
    print("\n--- 4. Inserindo Contribuições e Dízimos Financeiros ---")
    for item in MOCK_CONTRIBUICOES:
        cong = congregacoes_map.get(item["congregacao_cod"])
        membro = membros_map.get(item.get("membro_cod")) if item.get("membro_cod") else None

        if cong:
            obj, created = Contribuicao.objects.get_or_create(
                membro=membro,
                congregacao=cong,
                tipo=item["tipo"],
                valor=item["valor"],
                data=item["data"],
                defaults={
                    "competencia_mes": item.get("competencia_mes"),
                    "competencia_ano": item.get("competencia_ano"),
                    "forma_pagamento": item["forma_pagamento"],
                    "observacao": item["observacao"],
                }
            )
            nome_contribuinte = membro.nome if membro else "Anônimo / Ofertante Geral"
            status = "Criada" if created else "Existente"
            print(f"  -> [{status}] R$ {obj.valor} ({obj.get_tipo_display()}) - {nome_contribuinte}")

    print("\n" + "="*70)
    print(" BASE MOCKUP CARREGADA COM SUCESSO!")
    print(f" Total de Congregações: {Congregacao.objects.count()}")
    print(f" Total de Bens Patrimoniais: {Patrimonio.objects.count()}")
    print(f" Total de Membros: {Membro.objects.count()}")
    print(f" Total de Entradas Financeiras: {Contribuicao.objects.count()}")
    print("="*70)
    print("Acesse o sistema no navegador para visualizar:")
    print("  * Dashboard:     http://localhost:8000/")
    print("  * Mapa Espacial: http://localhost:8000/mapa/")
    print("  * Rol de Membros:http://localhost:8000/membros/")
    print("  * Admin:         http://localhost:8000/admin/\n")

if __name__ == "__main__":
    # Pode passar True para limpar antes de reinserir, se desejar:
    # popular_banco(limpar_dados_anteriores=True)
    popular_banco(limpar_dados_anteriores=False)
