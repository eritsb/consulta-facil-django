from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="Agendamento", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("paciente", models.CharField(max_length=120, verbose_name="nome do paciente")), ("especialidade", models.CharField(max_length=80)), ("profissional", models.CharField(max_length=120, verbose_name="profissional")), ("clinica", models.CharField(max_length=120)), ("data", models.DateField()), ("horario", models.TimeField()), ("status", models.CharField(choices=[("Agendado", "Agendado"), ("Confirmado", "Confirmado"), ("Cancelado", "Cancelado")], default="Agendado", max_length=12)), ("criado_em", models.DateTimeField(auto_now_add=True))], options={"verbose_name": "agendamento", "verbose_name_plural": "agendamentos", "ordering": ["data", "horario"]})]
