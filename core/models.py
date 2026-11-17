from django.db import models


class Agendamento(models.Model):
    TIPO_CHOICES = [
        ("SIMPLES", "Lavagem Simples"),
        ("COMPLETA", "Lavagem Completa"),
        ("HIGIENIZACAO", "Higienização Interna"),
    ]
    STATUS_CHOICES = [
        ("PENDENTE", "Pendente"),
        ("CONCLUIDO", "Concluído"),
        ("CANCELADO", "Cancelado"),
    ]

    nome_cliente = models.CharField("nome do cliente", max_length=100)
    telefone = models.CharField("telefone / WhatsApp", max_length=20)
    veiculo = models.CharField("modelo do veículo", max_length=50)
    placa = models.CharField("placa", max_length=10)
    tipo_lavagem = models.CharField("tipo de lavagem", max_length=20, choices=TIPO_CHOICES, default="SIMPLES")
    data_hora = models.DateTimeField("data e horário")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PENDENTE")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("data_hora",)
        constraints = [
            models.UniqueConstraint(
                fields=("data_hora",),
                condition=~models.Q(status="CANCELADO"),
                name="unique_agendamento_ativo_data_hora",
            )
        ]

    def __str__(self):
        return f"{self.veiculo} ({self.placa}) - {self.data_hora.strftime('%d/%m/%Y %H:%M')}"
