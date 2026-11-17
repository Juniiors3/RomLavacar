from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import AgendamentoForm
from .models import Agendamento


def login_view(request):
    if request.user.is_authenticated:
        return redirect("agendamento_create")
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("agendamento_create")
    return render(request, "core/login.html", {"form": form})


@login_required
def agendamento_create_view(request):
    form = AgendamentoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                form.save()
        except IntegrityError:
            form.add_error("data_hora", "Este horário acabou de ser reservado. Escolha outro horário.")
        else:
            messages.success(request, "Agendamento confirmado com sucesso.")
            return redirect("agendamento_list")
    return render(request, "core/agendamento_form.html", {"form": form})


@login_required
def agendamento_list_view(request):
    hoje = timezone.localdate()
    agendamentos = Agendamento.objects.filter(data_hora__date=hoje).exclude(status="CANCELADO")
    return render(request, "core/agendamento_list.html", {"agendamentos": agendamentos, "hoje": hoje})


@login_required
def agendamento_status_view(request, pk, status):
    if request.method != "POST" or status not in {"CONCLUIDO", "CANCELADO"}:
        return redirect("agendamento_list")
    agendamento = get_object_or_404(Agendamento, pk=pk)
    agendamento.status = status
    agendamento.save(update_fields=["status"])
    messages.success(request, "Agendamento atualizado.")
    return redirect("agendamento_list")
