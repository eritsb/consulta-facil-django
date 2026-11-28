from datetime import date, timedelta
from django.shortcuts import render
from django.utils import timezone
from .models import Agendamento

PERIODOS = {
    "todos": None,
    "30": 30,
    "180": 180,
    "365": 365,
}

PERIODO_LABELS = {
    "todos": "Todos",
    "30": "30 dias",
    "180": "6 meses",
    "365": "1 ano",
}


def lista_agendamentos(request):
    """Tela Meus agendamentos: consulta os agendamentos do banco e exibe
    filtrados por período (igual à tela do front-end)."""
    periodo = request.GET.get("periodo", "todos")

    agendamentos = Agendamento.objects.all()

    hoje = timezone.localdate()
    if periodo in PERIODOS and PERIODOS[periodo] is not None:
        limite = hoje - timedelta(days=PERIODOS[periodo])
        agendamentos = agendamentos.filter(data__gte=limite)

    total = agendamentos.count()

    return render(request, "agendamentos/lista.html", {
        "agendamentos": agendamentos,
        "total": total,
        "hoje": hoje,
        "periodo": periodo,
        "periodo_labels": PERIODO_LABELS,
        "periodos": PERIODOS,
    })
