# Prompt de Instruções para Implementação do MVP: Rom Lavacar

## Contexto do Projeto
Você deve atuar como um Desenvolvedor Senior Python/Django. Sua tarefa é implementar o MVP (Produto Mínimo Viável) do sistema **Rom Lavacar**, uma aplicação web responsiva para agendamento de lavagens automotivas voltada para microempreendedores com foco em facilidade de uso e acessibilidade (ODS 8 / Meta 8.3 e RNF04).

---

## 1. Especificações Técnicas e Arquitetura

### Stack Tecnológica
* **Backend:** Python 3.11+ / Django 4.2 LTS
* **Frontend:** HTML5, CSS3, JavaScript (Vanilla), Bootstrap 5.3 (via CDN)
* **Banco de Dados:** SQLite (Desenvolvimento / MVP)
* **Testes:** Framework de Testes Nativo do Django (`django.test.TestCase`)
* **CI/CD:** GitHub Actions workflow

### Requisitos Não-Funcionais Importantes (RNF04 - Acessibilidade & Usabilidade)
* **Contraste Visual:** Mínimo de 4.5:1 em todos os textos e elementos interativos.
* **Alvos de Toque:** Botões e inputs com tamanho mínimo de `48px x 48px`.
* **Sinalização Redundante:** Nenhum estado ou alerta deve ser transmitido apenas por cor. Deve-se usar obrigatoriamente a combinação de **Texto + Ícone (Bootstrap Icons) + Cor de Alto Contraste**.

---

## 2. Estrutura de Telas (Fluxo de 3 Telas)

### Tela 1: Login / Autenticação (`/login/`)
* **Objetivo:** Acesso simplificado para o operador (Romildo).
* **Elementos:**
  * Formulário de login centralizado.
  * Inputs acessíveis (Rótulo claro, `aria-label`, foco visível).
  * Mensagens de erro de validação em caixa de destaque com ícone e texto.

### Tela 2: Agendamento de Lavagem (`/agendamento/`) — *Fluxo Central*
* **Objetivo:** Registrar novos agendamentos sem conflitos de horário.
* **Campos do Formulário:**
  * Nome do Cliente (Texto)
  * Telefone / WhatsApp (Texto/Tel)
  * Modelo do Veículo (Texto)
  * Placa (Texto)
  * Tipo de Lavagem (Select: Lavagem Simples, Completa, Higienização)
  * Data e Horário (DateTime/Date+Time)
* **Regra de Negócio (Bloqueadora):** Não permitir múltiplos agendamentos no mesmo horário/baia. Validar no backend e retornar mensagem clara.

### Tela 3: Confirmação e Lista de Agendamentos (`/agendamentos/`)
* **Objetivo:** Exibir o resultado da operação e a lista de serviços do dia.
* **Elementos:**
  * Alerta de status da última ação (Sucesso/Erro) com indicador triplo (Ícone `bi-check-circle-fill` + Texto "Agendamento Confirmado" + Badge Verde de Alto Contraste).
  * Tabela ou lista de cards responsivos com os agendamentos cadastrados.
  * Botões de ação direta (Ex: Marcar como Concluído / Cancelar).

---

## 3. Código do Sistema (Estrutura Básica de Implementação)

Por favor, gere a implementação completa dos seguintes arquivos da aplicação Django `core`:

### A. Model (`models.py`)
Crie o modelo `Agendamento` com os campos: `nome_cliente`, `telefone`, `veiculo`, `placa`, `tipo_lavagem`, `data_hora`, `status` (Pendente, Concluído, Cancelado) e `criado_em`.

```python
from django.db import models

class Agendamento(models.Model):
    TIPO_CHOICES = [
        ('SIMPLES', 'Lavagem Simples'),
        ('COMPLETA', 'Lavagem Completa'),
        ('HIGIENIZACAO', 'Higienização Interna'),
    ]
    STATUS_CHOICES = [
        ('PENDENTE', 'Pendente'),
        ('CONCLUIDO', 'Concluído'),
        ('CANCELADO', 'Cancelado'),
    ]

    nome_cliente = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    veiculo = models.CharField(max_length=50)
    placa = models.CharField(max_length=10)
    tipo_lavagem = models.CharField(max_length=20, choices=TIPO_CHOICES, default='SIMPLES')
    data_hora = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDENTE')
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.veiculo} ({self.placa}) - {self.data_hora.strftime('%d/%m/%Y %H:%M')}"
```

### B. Form (`forms.py`)
Com validação para evitar conflitos de horário.

### C. Views (`views.py`)
Views baseadas em função ou CBV para:
* `login_view`
* `agendamento_create_view`
* `agendamento_list_view`

### D. Templates HTML (com Bootstrap 5 + Acessibilidade)
Gere os templates com a CDN do Bootstrap 5.3 e Bootstrap Icons:
* `base.html` (com cabeçalho de alto contraste e navegação acessível)
* `login.html`
* `agendamento_form.html` (botões com min-height de 48px)
* `agendamento_list.html` (cards/tabela com indicadores redundantes)

---

## 4. Testes Automatizados (`tests.py`)

Crie uma suíte de testes cobrindo:
1. **Teste Unitário do Model:** Criação de agendamento e representação `__str__`.
2. **Teste de Integração da View:** Cadastro de agendamento via POST com resposta HTTP 302/200.
3. **Teste de Validação de Regra de Negócio:** Impede agendamento duplicado no mesmo data/horário.

---

## 5. Pipeline de CI (GitHub Actions)

Crie o arquivo `.github/workflows/ci.yml` para automatizar a verificação do código:

```yaml
name: CI Pipeline - Rom Lavacar

on:
  push:
    branches: [ "main", "develop" ]
  pull_request:
    branches: [ "main", "develop" ]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python 3.11
      uses: actions/setup-python@v4
      with:
        python-python-version: '3.11'

    - name: Install Dependencies
      run: |
        python -m pip install --upgrade pip
        pip install django

    - name: Run Tests
      run: |
        python manage.py test
```

---

## 6. Padronização de Commits Semânticos

Por favor, estruture os commits sugeridos no seguinte padrão:
* `feat(auth): implementar tela de login acessivel com bootstrap`
* `feat(agendamento): criar model, form e validação de conflito de horario`
* `feat(views): criar listagem de resultados com indicadores redundantes`
* `test(core): adicionar testes unitarios e de integracao para agendamento`
* `ci(github): configurar pipeline de integracao continua`

---

## Instrução Final para a IA
Execute a criação completa dos arquivos do projeto Django seguindo rigorosamente as especificações acima, garantindo que o código esteja pronto para rodar (`python manage.py runserver`) e os testes passem com 100% de sucesso (`python manage.py test`).