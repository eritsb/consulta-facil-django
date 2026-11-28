from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils import timezone
from .forms import AgendamentoForm
from .models import Agendamento

def lista_agendamentos(request):
    agendamentos = Agendamento.objects.exclude(status="Cancelado")
    return render(request, "agendamentos/lista.html", {"agendamentos": agendamentos, "total": agendamentos.count(), "hoje": timezone.localdate()})

def novo_agendamento(request):
    if request.method == "POST":
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Consulta salva com sucesso.")
            return redirect("lista_agendamentos")
    else:
        form = AgendamentoForm()
    return render(request, "agendamentos/novo.html", {"form": form})
