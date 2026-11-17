from django.contrib import admin
from .models import Agendamento


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ("nome_cliente", "veiculo", "placa", "data_hora", "tipo_lavagem", "status")
    list_filter = ("status", "tipo_lavagem", "data_hora")
    search_fields = ("nome_cliente", "veiculo", "placa", "telefone")
