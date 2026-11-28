from django import forms
from .models import Agendamento

class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = ["paciente", "especialidade", "profissional", "clinica", "data", "horario"]
        widgets = {"data": forms.DateInput(attrs={"type": "date"}), "horario": forms.TimeInput(attrs={"type": "time"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "field-input"
            field.widget.attrs["placeholder"] = field.label
