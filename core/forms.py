from django import forms
from django.utils import timezone
from django.db.models import Q

from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    data_hora = forms.DateTimeField(
        label="Data e horário",
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local", "autocomplete": "off"}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = "form-select" if isinstance(field.widget, forms.Select) else "form-control"
            field.widget.attrs["class"] = f"{field.widget.attrs.get('class', '')} {css_class}".strip()
            field.widget.attrs.setdefault("aria-label", field.label)

    class Meta:
        model = Agendamento
        fields = ["nome_cliente", "telefone", "veiculo", "placa", "tipo_lavagem", "data_hora"]
        widgets = {
            "nome_cliente": forms.TextInput(attrs={"autocomplete": "name"}),
            "telefone": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
            "placa": forms.TextInput(attrs={"autocapitalize": "characters", "maxlength": 10}),
        }

    def clean_placa(self):
        return self.cleaned_data["placa"].strip().upper()

    def clean_data_hora(self):
        data_hora = self.cleaned_data["data_hora"]
        if timezone.is_naive(data_hora):
            data_hora = timezone.make_aware(data_hora, timezone.get_current_timezone())
        if data_hora <= timezone.now():
            raise forms.ValidationError("Escolha uma data e um horário futuros.")
        return data_hora

    def clean(self):
        cleaned = super().clean()
        data_hora = cleaned.get("data_hora")
        if data_hora:
            conflicts = Agendamento.objects.filter(data_hora=data_hora).filter(
                Q(status="PENDENTE") | Q(pk=self.instance.pk) if self.instance.pk else Q(status="PENDENTE")
            )
            if conflicts.exists():
                self.add_error("data_hora", "Este horário já está ocupado. Escolha outro horário.")
        return cleaned
