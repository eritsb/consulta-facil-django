from django.db import models

class Agendamento(models.Model):
    STATUS_CHOICES = [
        ("Agendado", "Agendado"),
        ("Confirmado", "Confirmado"),
        ("Realizado", "Realizado"),
        ("Cancelado", "Cancelado"),
    ]
    paciente = models.CharField("nome do paciente", max_length=120)
    especialidade = models.CharField(max_length=80)
    profissional = models.CharField("profissional", max_length=120)
    clinica = models.CharField(max_length=120)
    data = models.DateField()
    horario = models.TimeField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="Agendado")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data", "-horario"]
        verbose_name = "agendamento"
        verbose_name_plural = "agendamentos"

    def __str__(self):
        return f"{self.paciente} — {self.especialidade} ({self.data:%d/%m/%Y})"

    @property
    def status_tom(self):
        return {
            "Agendado": "info",
            "Confirmado": "sucesso",
            "Realizado": "neutro",
            "Cancelado": "erro",
        }.get(self.status, "neutro")
