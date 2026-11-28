# Consulta Fácil — entrega Django

Tela individual: **Meus agendamentos**. Permite registrar uma consulta e visualizar as consultas ativas com paciente, especialidade, profissional, clínica, data, horário e status. A implementação é um módulo Django complementar ao PI: os repositórios compartilhados usam atualmente React no frontend e Express/PostgreSQL na API; esta entrega segue o requisito da atividade de apresentar uma tela estruturada com URLs, views, template e model Django.

## Executar

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/` para consultar registros e `/novo/` para cadastrar. O SQLite (`db.sqlite3`) é criado localmente e persiste os registros. O cadastro faz POST protegido por CSRF e, após salvar pelo ORM, redireciona à listagem que lê novamente os dados do banco.

Para inserir dados de demonstração pelo shell Django:

```bash
python manage.py shell
```

```python
from datetime import date, time
from agendamentos.models import Agendamento
Agendamento.objects.create(paciente="Marina Costa", especialidade="Cardiologia", profissional="Dra. Helena Martins", clinica="Clínica Boa Saúde", data=date(2026, 12, 4), horario=time(9, 30))
Agendamento.objects.create(paciente="Marina Costa", especialidade="Dermatologia", profissional="Dr. Rafael Lima", clinica="Centro Médico Recife", data=date(2026, 12, 10), horario=time(14, 0), status="Confirmado")
```

## Entrega individual

- **Nome da tela:** Meus agendamentos.
- **Funcionalidade:** cadastrar uma consulta e consultar a lista de consultas não canceladas.
- **Dados no banco:** paciente, especialidade, profissional, clínica, data, horário, status e data de criação. O formulário salva através do model `Agendamento`; a listagem consulta o banco pelo ORM.
- **Navegação:** menu superior, botão de agendamento e retorno à listagem.
- **Evidências:** após executar os comandos acima e inserir os dois dados de demonstração, capture `/` mostrando cartões com as consultas. Capture também `/novo/` preenchida ou uma confirmação após salvar. As capturas devem ser feitas no navegador local para comprovar a execução real.

## Estrutura

- `config/`: configurações, URL raiz e WSGI.
- `agendamentos/models.py`: persistência Django.
- `agendamentos/forms.py`: formulário validado pelo ModelForm.
- `agendamentos/views.py` e `urls.py`: leitura e gravação/navegação.
- `agendamentos/templates/`: telas HTML.
- `static/consulta.css`: estilos responsivos.

Identificação do integrante: **Ericha Barbosa** (ajuste caso a entrega seja de outro membro da equipe).
