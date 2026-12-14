# Fontis_v01 - Sistema de Gestão Eclesiástica & Espacial

**Fontis_v01** é a reescrita e modernização completa do sistema eclesiástico legado **DISCIPULUS** (originalmente desenvolvido em Delphi e Microsoft Access).

Esta nova versão foi desenvolvida com arquitetura limpa, código documentado e tecnologias de padrão corporativo: **Python**, **Django / GeoDjango**, banco relacional **PostgreSQL 16 com PostGIS 3.4 (versão Alpine ultraleve)** e visualização de mapas interativos via **Leaflet / OpenStreetMap**, orquestrado totalmente via **Docker & Docker Compose**.

---

## 🎯 Principais Objetivos Alcançados

1. **Paridade com o Legado DISCIPULUS:**
   - **Membros:** Cadastro detalhado de membros, filiação, datas, documentos, batismo, cargos e fotos.
   - **Congregações / Filiais:** Gestão de sedes, filiais e congregações vinculadas.
   - **Patrimônio:** Controle de bens móveis, imóveis e inventário patrimonial das congregações.
   - **Financeiro:** Registro e controle de dízimos, ofertas e contribuições financeiras.
   - **Relatórios & Impressões:**
     - Emissão de **Ficha de Membro** preenchida ou em branco (antigo `Relat_Ficha_Mem.rav`);
     - Emissão do **Certificado de Batismo** oficial em formato paisagem (antigo `Relat_Ficha_Mem_CertBat.rav`);
     - Emissão da **Ficha de Congregação e Patrimônio** (antigos `Relat_Ficha_Cong.rav` e `Relat_Ficha_Cong_Patri.rav`);
     - Relatório de **Aniversariantes do Mês** com filtro interativo (antigo `Aniversariantes.rav`);
     - Extrato e **Resumo Financeiro de Dízimos** (antigo `Relat_Ficha_Mem_Lista_Dizimos.rav`).

2. **Diferencial Geoespacial (PostGIS & GeoDjango):**
   - **Banco de Dados Otimizado:** Utiliza a imagem oficial **`postgis/postgis:16-3.4-alpine`**, que reduz o consumo de memória e disco em mais de 70% em relação a imagens Debian convencionais.
   - **Extensões Espaciais Automáticas:** O script `docker/init-postgis.sh` inicializa automaticamente as extensões `postgis`, `postgis_topology` e `unaccent`.
   - **Georreferenciamento de Congregações:** Cada sede ou filial possui coordenada espacial exata (`PointField` WGS84 - SRID 4326).
   - **Georreferenciamento de Membros:** Coordenada geográfica da residência dos membros para planejamento de visitas pastorais, rotas e análise de cobertura das congregações.
   - **Mapa Espacial Interativo:** Mapa em tela cheia com alternância de camadas, popups informativos com fotos, atalhos para fichas e clustering visual.
   - **APIs GeoJSON REST:** Endpoints compatíveis com padrões abertos para integração com clientes web, mobile, QGIS ou GeoServer.

---

## 🏛️ Arquitetura e Estrutura de Pastas

```plaintext
Fontis_v01/
├── .env.example              # Modelo de configuração de variáveis de ambiente
├── .env                      # Variáveis locais configuradas
├── .gitignore                # Regras de exclusão do Git
├── Dockerfile                # Imagem Python 3.11 com GDAL, GEOS, PROJ e WeasyPrint
├── docker-compose.yml        # PostgreSQL 16 PostGIS 3.4 Alpine + Django Web
├── requirements.txt          # Dependências do projeto
├── manage.py                 # CLI do Django
│
├── docker/
│   └── init-postgis.sh       # Script de inicialização automática das extensões PostGIS
│
├── repository/               # Volumes locais persistentes (fora dos contêineres)
│   ├── postgres_data/        # Dados do banco PostgreSQL / PostGIS
│   ├── media/                # Fotos de membros e arquivos enviados
│   └── staticfiles/          # Arquivos estáticos coletados
│
├── fontis_project/            # Configurações globais do Django
│   ├── settings.py           # Configurado com PostGIS, REST Framework GIS, CORS, etc.
│   ├── urls.py               # Roteamento central e personalização do Admin
│   ├── wsgi.py               # Interface WSGI para servidores de produção
│   └── asgi.py               # Interface ASGI
│
├── apps/                     # Módulos desacoplados do sistema
│   ├── core/                 # Dashboard, métricas gerais e mapa espacial
│   ├── congregacoes/         # Modelos, serializers GeoJSON, admin e views de congregações
│   ├── membros/              # Modelos, serializers GeoJSON, ficha de membro e certificado de batismo
│   ├── financeiro/           # Controle de dízimos, ofertas e fluxo financeiro
│   └── relatorios/           # Emissão de relatórios e fichas em branco
│
├── templates/                # Templates HTML modernos estilizados com Tailwind CSS e Leaflet
│   ├── base.html             # Layout base responsivo com navbar e rodapé
│   ├── core/                 # Dashboard e Mapa Geral Interativo
│   ├── membros/              # Ficha individual, lista e Certificado de Batismo
│   ├── congregacoes/         # Ficha da filial e lista
│   ├── financeiro/           # Listagem e extrato
│   └── relatorios/           # Aniversariantes e relatórios impressos
│
└── scripts/
    ├── mock_database.py      # Base de dados simulada (Mockup) controlada e editável
    └── migrate_from_discipulus.py # Script de importação legado
```

---

## 🚀 Como Executar o Projeto (Docker & Docker Compose)

### Pré-requisitos
* **Docker** e **Docker Compose** instalados na máquina.

### Passo 1: Inicialização dos Contêineres
Na pasta `Fontis_v01`, execute:

```bash
docker compose up --build -d
```

### Passo 2: Criar o Usuário Administrador
Para acessar o **Django Admin**:

```bash
docker compose exec web python manage.py createsuperuser
```

### Passo 3: Carregar a Base de Dados Mockup (Dados Simulados)
Para carregar a base de dados simulada com valores fixos, membros, congregações georreferenciadas, patrimônio e finanças:

```bash
docker compose exec web python scripts/mock_database.py
```

---

## 🗂️ Gerenciamento da Base Mockup ([scripts/mock_database.py](file:///d:/LSA/Data_Repo/Antigravity_IDE/Fontis_v01/scripts/mock_database.py))

Todas as informações de teste do sistema ficam centralizadas em um **único arquivo**:
* **`MOCK_CONGREGACOES`**: Sedes, filiais e pontos de pregação com coordenadas espaciais reais.
* **`MOCK_PATRIMONIOS`**: Imóveis, veículos, mesas de som, instrumentos e equipamentos de cada congregação.
* **`MOCK_MEMBROS`**: Membros com todos os cargos (Pastor, Presbítero, Diácono, Cooperador, etc.), datas de nascimento para testar aniversariantes, situação no rol e georreferenciamento residencial.
* **`MOCK_CONTRIBUICOES`**: Entradas financeiras de dízimos, ofertas e missões em diferentes meses e métodos (PIX, dinheiro, transferência).

Você pode abrir o arquivo `scripts/mock_database.py` a qualquer momento para alterar valores, adicionar novos registros simulados ou ajustar coordenadas.

---

## 🌐 Endpoints e Rotas Disponíveis

| Rota | Descrição |
| :--- | :--- |
| `http://localhost:8000/` | **Dashboard Geral:** Contadores, aniversariantes do mês e métricas. |
| `http://localhost:8000/mapa/` | **Mapa Espacial Interativo:** Congregações e Membros com Leaflet e PostGIS. |
| `http://localhost:8000/congregacoes/` | Lista de congregações com indicador de georreferenciamento. |
| `http://localhost:8000/congregacoes/<id>/` | **Ficha da Congregação:** Dados cadastrais, responsável e lista de bens patrimoniais. |
| `http://localhost:8000/membros/` | Rol de membros ativo e histórico. |
| `http://localhost:8000/membros/<id>/` | **Ficha Cadastral do Membro:** Pronta para impressão, com foto e coordenadas. |
| `http://localhost:8000/membros/<id>/certificado-batismo/` | **Certificado de Batismo:** Documento solene em modo paisagem pronto para impressão. |
| `http://localhost:8000/financeiro/` | Lançamentos de dízimos e contribuições. |
| `http://localhost:8000/relatorios/aniversariantes/` | Relatório de aniversariantes com seletor dinâmico de mês. |
| `http://localhost:8000/admin/` | **Django Admin Avançado:** Gerenciamento com mapas OSM integrados para edição de pontos. |
| `http://localhost:8000/api/congregacoes/` | **API GeoJSON:** Camada vetorial espacial de congregações. |
| `http://localhost:8000/api/membros/` | **API GeoJSON:** Camada vetorial espacial de membros. |
