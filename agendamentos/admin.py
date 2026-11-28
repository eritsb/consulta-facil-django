from django.contrib import admin
from .models import Agendamento

@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ("paciente", "especialidade", "profissional", "data", "horario", "status")
    list_filter = ("status", "especialidade", "data")
    search_fields = ("paciente", "profissional", "clinica")
