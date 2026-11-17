# Generated for Rom Lavacar MVP.
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Agendamento",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome_cliente", models.CharField(max_length=100, verbose_name="nome do cliente")),
                ("telefone", models.CharField(max_length=20, verbose_name="telefone / WhatsApp")),
                ("veiculo", models.CharField(max_length=50, verbose_name="modelo do veículo")),
                ("placa", models.CharField(max_length=10, verbose_name="placa")),
                ("tipo_lavagem", models.CharField(choices=[("SIMPLES", "Lavagem Simples"), ("COMPLETA", "Lavagem Completa"), ("HIGIENIZACAO", "Higienização Interna")], default="SIMPLES", max_length=20, verbose_name="tipo de lavagem")),
                ("data_hora", models.DateTimeField(verbose_name="data e horário")),
                ("status", models.CharField(choices=[("PENDENTE", "Pendente"), ("CONCLUIDO", "Concluído"), ("CANCELADO", "Cancelado")], default="PENDENTE", max_length=20)),
                ("criado_em", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "ordering": ("data_hora",),
                "constraints": [models.UniqueConstraint(condition=~models.Q(status="CANCELADO"), fields=("data_hora",), name="unique_agendamento_ativo_data_hora")],
            },
        ),
    ]
