# Entrega Individual — Tela: Meus Agendamentos

## Identificação da tela
- **Nome da tela:** Meus agendamentos
- **Funcionalidade:** Listar as consultas agendadas do paciente, exibindo especialidade, profissional, clínica, data, horário e status, com possibilidade de filtrar por período (Todos, 30 dias, 6 meses, 1 ano).

## Descrição da implementação
- **Banco de dados:** SQLite (`db.sqlite3`) através do model `Agendamento` (`agendamentos/models.py`).
- **Informações armazenadas/consultadas:** paciente, especialidade, profissional, clínica, data, horário, status (Agendado, Confirmado, Realizado, Cancelado) e data de criação.
- **View:** `lista_agendamentos` (`agendamentos/views.py`) consulta `Agendamento.objects.all()` e aplica filtro por período via query string (`?periodo=todos|30|180|365`).
- **Rotas:** `agendamentos/urls.py` mapeia `/` para a view de listagem.
- **Template:** `agendamentos/templates/agendamentos/lista.html` renderiza a lista com barra de abas, cards de agendamento, etiquetas de status coloridas e estado vazio.
- **Navegação:** barra superior com link ativo para "Meus agendamentos" (`base.html`).
- **Estilização:** `static/consulta.css` com identidade visual alinhada ao front-end (cores, cards, abas).
- **Templatetags:** `agendamentos/templatetags/agendamento_extras.py` para formatação de data/hora/status em português.

## Capturas de tela (evidências)
Localizadas em `screenshots/`:
- `meus-agendamentos-todos.png` — todos os agendamentos (7 consultas)
- `meus-agendamentos-periodo_30.png` — filtro últimos 30 dias
- `meus-agendamentos-periodo_180.png` — filtro últimos 6 meses
- `meus-agendamentos-periodo_365.png` — filtro último ano

## Como rodar localmente
```bash
cd /home/ericha/consulta-facil-django
source .venv/bin/activate
python manage.py runserver 127.0.0.1:8001
```
Acesse: `http://127.0.0.1:8001/`

## Repositório
https://github.com/eritsb/consulta-facil-django (branch `main`)
