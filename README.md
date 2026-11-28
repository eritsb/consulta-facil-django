# Consulta Fácil — Documentação Técnica do Frontend Django

[![Institution](https://img.shields.io/badge/Institution-Senac%20Pernambuco-blue)](https://www.senac.br/)
![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/python-%2314354C.svg?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405E.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML5](https://img.shields.io/badge/html5-%23E34F26.svg?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=for-the-badge&logo=css3&logoColor=white)
![Git](https://img.shields.io/badge/git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)

> **Projeto Integrador (PI) — Consulta Fácil**
> **Idioma:** Português (Brasil)
> **Repositório:** `https://github.com/eritsb/consulta-facil-django`

---

## 1. Visão geral

Front-end web da plataforma **Consulta Fácil**, desenvolvido com **Django** como parte do Projeto Integrador do SENAC. Esta aplicação é responsável pela **tela de Meus agendamentos**, onde o paciente acompanha suas consultas médicas agendadas, passadas e canceladas, com filtros por período e visualização dos dados armazenados no banco.

O escopo desta entrega individual inclui:

- Estrutura Django completa com `urls.py`, `views`, `templates` e `models`;
- Modelo de dados `Agendamento` persistido em SQLite (`db.sqlite3`);
- Consulta ao banco de dados e renderização dos resultados na tela;
- Filtros por período (Todos, 30 dias, 6 meses, 1 ano) na listagem de agendamentos;
- Cards de agendamento com especialidade, profissional, clínica, data/hora e etiqueta de status colorida;
- Estado vazio quando não há consultas no período selecionado;
- Navegação pela barra superior entre a tela de Meus agendamentos e a tela de Agendar consulta.

| Item | Situação |
|---|---|
| Tipo de aplicação | Web (renderização de views com Django Templates) |
| Linguagem | Python 3 |
| Framework | Django |
| Banco | SQLite (`db.sqlite3`) |
| Frontend | HTML5 + CSS3 |
| Tela entregue | Meus agendamentos |
| Repositório | `https://github.com/eritsb/consulta-facil-django` |
| Versão de referência | `1.0.0` |

---

## 2. Stack tecnológica verificada

A tabela abaixo considera apenas o que está efetivamente utilizado no código do repositório.

| Tecnologia | Versão | Uso real no projeto | Evidência |
|---|---|---|---|
| Python | `3.14` | Runtime da aplicação | `manage.py`, `agendamentos/views.py` |
| Django | — | Framework web, ORM, templates e URLs | `config/settings.py`, `INSTALLED_APPS` |
| SQLite | — | Banco de dados relacional local | `DATABASES` em `config/settings.py` |
| HTML5 | — | Estrutura das páginas | `agendamentos/templates/agendamentos/*.html` |
| CSS3 | — | Estilização alinhada ao front-end mobile | `static/consulta.css` |

---

## 3. Arquitetura

### 3.1 Estilo arquitetural

O projeto segue a **arquitetura MVT (Model-View-Template)** do Django, com separação de responsabilidades. O fluxo de requisição é:

```text
Navegador (HTTP)
    |
    v
config/urls.py (mapeamento de rotas)
    |
    v
agendamentos/urls.py
    |
    v
agendamentos/views.py (regras de apresentação)
    |
    v
agendamentos/models.py (consulta ao banco via ORM)
    |
    v
SQLite (db.sqlite3)
    |
    v
agendamentos/templates/agendamentos/lista.html (renderização)
    |
    v
Navegador (resposta HTML)
```

### 3.2 Responsabilidades dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `manage.py` | Ponto de entrada do Django (runserver, migrate, shell, etc.) |
| `config/settings.py` | Configurações do projeto, apps instalados, banco de dados, arquivos estáticos |
| `config/urls.py` | Roteamento raiz da aplicação |
| `agendamentos/apps.py` | Configuração do app `agendamentos` |
| `agendamentos/models.py` | Modelo `Agendamento` mapeado à tabela do banco |
| `agendamentos/views.py` | Views `lista_agendamentos` e `novo_agendamento` |
| `agendamentos/urls.py` | Rotas do app (`/`, `/novo/`) |
| `agendamentos/templates/agendamentos/base.html` | Layout base com barra de navegação |
| `agendamentos/templates/agendamentos/lista.html` | Tela Meus agendamentos |
| `agendamentos/templates/agendamentos/novo.html` | Tela Agendar consulta |
| `agendamentos/templatetags/agendamento_extras.py` | Filtros de template para formatação de data, hora e status |
| `static/consulta.css` | Estilização visual alinhada ao front-end mobile |
| `db.sqlite3` | Banco de dados SQLite com as tabelas criadas |

### 3.3 Estrutura real de pastas

```text
consulta-facil-django/
├── .gitignore
├── ENTREGA_INDIVIDUAL.md
├── manage.py
├── README.md
├── requirements.txt
├── db.sqlite3
├── screenshots/
│   ├── meus-agendamentos-todos.png
│   ├── meus-agendamentos-periodo_30.png
│   ├── meus-agendamentos-periodo_180.png
│   └── meus-agendamentos-periodo_365.png
├── static/
│   └── consulta.css
├── agendamentos/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── 0002_alter_agendamento_options_alter_agendamento_status.py
│   ├── templatetags/
│   │   ├── __init__.py
│   │   └── agendamento_extras.py
│   └── templates/agendamentos/
│       ├── base.html
│       ├── lista.html
│       └── novo.html
└── config/
    ├── __init__.py
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

---

## 4. Configuração e execução

### 4.1 Pré-requisitos

- Python 3 instalado
- `pip` e `venv`

### 4.2 Instalação e execução local

```bash
# Clone o repositório
git clone https://github.com/eritsb/consulta-facil-django.git
cd consulta-facil-django

# Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# .venv\Scripts\activate    # Windows

# Instale as dependências
pip install -r requirements.txt

# Aplique as migrações no banco
python manage.py migrate

# Inicie o servidor de desenvolvimento
python manage.py runserver 127.0.0.1:8001
```

Com o servidor ativo, acesse:

- **Meus agendamentos:** `http://127.0.0.1:8001/`
- **Agendar consulta:** `http://127.0.0.1:8001/novo/`
- **Admin do Django:** `http://127.0.0.1:8001/admin/`

### 4.3 Comandos úteis

| Comando | Efeito |
|---|---|
| `python manage.py runserver` | Inicia o servidor de desenvolvimento |
| `python manage.py migrate` | Aplica as migrações no banco SQLite |
| `python manage.py makemigrations` | Gera novas migrações a partir dos models |
| `python manage.py shell` | Abre o shell interativo do Django para consultar o banco |
| `python manage.py createsuperuser` | Cria um usuário administrador para o Django Admin |

---

## 5. Tela entregue: Meus agendamentos

### 5.1 Identificação

- **Nome da tela:** Meus agendamentos
- **Funcionalidade:** Listar as consultas agendadas do paciente, exibindo especialidade, profissional, clínica, data, horário e status, com possibilidade de filtrar por período (Todos, 30 dias, 6 meses, 1 ano).

### 5.2 Descrição da implementação

O model `Agendamento` armazena no banco SQLite (`db.sqlite3`) as seguintes informações:

| Campo | Tipo | Descrição |
|---|---|---|
| `paciente` | `CharField` | Nome do paciente |
| `especialidade` | `CharField` | Especialidade médica da consulta |
| `profissional` | `CharField` | Nome do profissional de saúde |
| `clinica` | `CharField` | Nome da clínica/hospital |
| `data` | `DateField` | Data da consulta |
| `horario` | `TimeField` | Horário da consulta |
| `status` | `CharField` | Status: Agendado, Confirmado, Realizado ou Cancelado |
| `criado_em` | `DateTimeField` | Data/hora de criação do registro |

A view `lista_agendamentos` (`agendamentos/views.py`) consulta `Agendamento.objects.all()` e aplica filtro por período via query string (`?periodo=todos\|30\|180\|365`). Os resultados são passados para o template `lista.html`, que renderiza os dados em cards, cada um contendo:

- Especialidade (título do card)
- Etiqueta de status colorida (Agendado, Confirmado, Realizado, Cancelado)
- Profissional
- Clínica
- Data e hora formatadas em português (ex: "2 de dezembro • 09:00")

### 5.3 Rotas da aplicação

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Tela Meus agendamentos (listagem com filtros por período) |
| GET | `/novo/` | Tela Agendar consulta (formulário de cadastro) |
| GET | `/admin/` | Painel administrativo do Django |

### 5.4 Filtros por período

A tela permite filtrar os agendamentos exibidos:

| Filtro | Query string | Descrição |
|---|---|---|
| Todos | `?periodo=todos` | Exibe todos os agendamentos cadastrados |
| 30 dias | `?periodo=30` | Exibe agendamentos dos últimos 30 dias |
| 6 meses | `?periodo=180` | Exibe agendamentos dos últimos 180 dias |
| 1 ano | `?periodo=365` | Exibe agendamentos dos últimos 365 dias |

---

## 6. Capturas de tela (evidências de funcionamento)

A seguir, as capturas da tela **Meus agendamentos** em execução localmente, consultando o banco de dados SQLite.

### 6.1 Todos os agendamentos

A tela exibe **7 consultas** cadastradas no banco, com os 4 filtros de período disponíveis:

![Meus agendamentos - Todos](screenshots/meus-agendamentos-todos.png)

### 6.2 Filtro: últimos 30 dias

Aplicando o filtro de 30 dias, apenas as consultas dentro desse período são exibidas:

![Meus agendamentos - 30 dias](screenshots/meus-agendamentos-periodo_30.png)

### 6.3 Filtro: últimos 6 meses

Aplicando o filtro de 6 meses (180 dias):

![Meus agendamentos - 6 meses](screenshots/meus-agendamentos-periodo_180.png)

### 6.4 Filtro: último ano

Aplicando o filtro de 1 ano (365 dias):

![Meus agendamentos - 1 ano](screenshots/meus-agendamentos-periodo_365.png)

---

## 7. Modelo de dados

### 7.1 Modelo `Agendamento`

O repositório contém as migrações do Django que criam a tabela `agendamentos_agendamento` no banco SQLite.

| Coluna | Tipo | Restrição/observação |
|---|---|---|
| `id` | integer | PK, auto-incremento |
| `paciente` | varchar(120) | Nome do paciente |
| `especialidade` | varchar(80) | Especialidade médica |
| `profissional` | varchar(120) | Nome do profissional |
| `clinica` | varchar(120) | Nome da clínica |
| `data` | date | Data da consulta |
| `horario` | time | Horário da consulta |
| `status` | varchar(12) | `Agendado`, `Confirmado`, `Realizado` ou `Cancelado` |
| `criado_em` | datetime | Data/hora de criação (auto_now_add) |

### 7.2 Ordens e escolhas

- Os registros são ordenados por `data` e `horario` decrescentes (mais recentes primeiro).
- O campo `status` utiliza escolhas (`choices`) do Django: `Agendado`, `Confirmado`, `Realizado`, `Cancelado`.
- Cada status possui uma cor de etiqueta associada no template para identificação visual rápida.

---

## 8. Regras de negócio consolidadas

- Os agendamentos são consultados diretamente do banco SQLite via ORM do Django.
- O filtro por período é aplicado no lado do servidor (view Django) com base na data atual.
- O status `Cancelado` permanece visível na tela (diferente da listagem anterior que os excluía), permitindo o histórico completo.
- Cada agendamento exibe a etiqueta de status com cor específica: Azul (Agendado), Verde (Confirmado), Cinza (Realizado), Vermelho (Cancelado).
- Quando não há agendamentos no período selecionado, é exibido o estado vazio com mensagem informativa.
- A navegação entre "Meus agendamentos" e "Agendar consulta" é feita pela barra superior em todas as telas.

---

## 9. Referência rápida da API (views)

### 9.1 `lista_agendamentos`

**URL:** `GET /`

**Parâmetros de query string:**

| Parâmetro | Valores | Padrão | Descrição |
|---|---|---|---|
| `periodo` | `todos`, `30`, `180`, `365` | `todos` | Período de consulta dos agendamentos |

**Contexto enviado ao template:**

| Variável | Descrição |
|---|---|
| `agendamentos` | QuerySet dos agendamentos filtrados |
| `total` | Quantidade total de agendamentos no período |
| `hoje` | Data atual local |
| `periodo` | Período selecionado |
| `periodo_labels` | Rótulos dos períodos (Todos, 30 dias, 6 meses, 1 ano) |
| `periodos` | Dicionário de mapeamento de períodos para dias |

### 9.2 `novo_agendamento`

**URL:** `GET/POST /novo/`

Permite cadastrar um novo agendamento no banco via formulário HTML. Após salvar, redireciona para a lista de agendamentos com mensagem de sucesso.

---

## 10. Autenticação e autorização

Esta entrega foca na tela pública de visualização de agendamentos. O Django Admin (`/admin/`) está disponível para gerenciamento dos registros cadastrados no banco, podendo ser acessado após criação de um superusuário (`createsuperuser`).

---

## 11. Como entregar (critérios da atividade)

Para a entrega individual, utilize as seguintes informações:

1. **Identificação da tela:** Meus agendamentos — listagem de consultas do paciente com filtros por período.
2. **Descrição da implementação:** Conforme a seção 5.2 deste documento (model, view, template, banco SQLite).
3. **Capturas de tela:** Seção 6 deste documento (4 imagens em `screenshots/`).
4. **Como rodar localmente:** Seção 4.2 deste documento.

---

## 12. Repositório

**URL:** `https://github.com/eritsb/consulta-facil-django`  
**Branch:** `main`  
**Último commit:** documentação completa com prints da tela Meus agendamentos
