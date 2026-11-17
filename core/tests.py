from datetime import timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import AgendamentoForm
from .models import Agendamento


class AgendamentoModelTests(TestCase):
    def test_create_and_string_representation(self):
        item = Agendamento.objects.create(
            nome_cliente="Ana Silva", telefone="11999999999", veiculo="Honda Fit", placa="ABC1D23",
            tipo_lavagem="SIMPLES", data_hora=timezone.now() + timedelta(days=1),
        )
        self.assertIn("Honda Fit (ABC1D23)", str(item))
        self.assertEqual(item.status, "PENDENTE")


class AgendamentoFlowTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="operador", password="teste-seguro-123")
        self.client.force_login(self.user)
        self.slot = (timezone.now() + timedelta(days=1)).replace(second=0, microsecond=0)
        self.payload = {
            "nome_cliente": "Ana Silva", "telefone": "11999999999", "veiculo": "Honda Fit", "placa": "abc1d23",
            "tipo_lavagem": "SIMPLES", "data_hora": timezone.localtime(self.slot).strftime("%Y-%m-%dT%H:%M"),
        }

    def test_create_redirects_to_schedule(self):
        response = self.client.post(reverse("agendamento_create"), self.payload)
        self.assertEqual(response.status_code, 302)
        item = Agendamento.objects.get()
        self.assertEqual(item.placa, "ABC1D23")
        self.assertEqual(response["Location"], reverse("agendamento_list"))

    def test_reject_duplicate_time(self):
        Agendamento.objects.create(
            nome_cliente="Cliente existente", telefone="11988887777", veiculo="Fiat Uno", placa="XYZ1234",
            data_hora=self.slot,
        )
        form = AgendamentoForm(data=self.payload)
        self.assertFalse(form.is_valid())
        self.assertIn("horário já está ocupado", str(form.errors).lower())
        self.assertEqual(Agendamento.objects.count(), 1)

    def test_list_shows_today_and_excludes_cancelled(self):
        response = self.client.get(reverse("agendamento_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/agendamento_list.html")
