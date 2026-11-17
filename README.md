# Rom Lavacar

MVP web responsivo para agendamento de serviços automotivos, desenvolvido com Python 3.11+, Django 4.2 e SQLite.

## Funcionalidades

- Login para operadores usando autenticação integrada do Django.
- Cadastro de cliente, telefone, veículo, placa, serviço, data e horário.
- Bloqueio de conflitos de horário, validado no formulário e reforçado por restrição única no banco.
- Agenda do dia com contato via WhatsApp e ações para concluir ou cancelar.
- Interface responsiva, navegação por teclado, foco visível, rótulos e estados com texto e ícone.
- Testes automatizados e CI no GitHub Actions.

## Requisitos

- Python 3.11 ou superior.
- pip.

## Instalação local (Windows PowerShell)

```powershell
cd "D:\IA - OMNIROUTE\RomLavacar"
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abra http://127.0.0.1:8000/login/ e entre com a conta criada. O Django Admin fica em http://127.0.0.1:8000/admin/.

## Testes

```powershell
python manage.py test
python manage.py makemigrations --check --dry-run
```

## Segurança antes de produção

O projeto está preparado para desenvolvimento local e publicação do código no GitHub. Antes de expor a aplicação na internet:

1. Defina `DEBUG=False` e leia `SECRET_KEY` e `ALLOWED_HOSTS` de variáveis de ambiente.
2. Configure HTTPS, cookies seguros, política de hosts e proteção CSRF para o domínio publicado.
3. Use PostgreSQL para implantação multiusuário e configure backups. SQLite é a escolha do MVP local.
4. Configure coleta de arquivos estáticos com `collectstatic` e um servidor WSGI/ASGI de produção.
5. O login do operador depende de usuário criado via `createsuperuser` ou admin; não existe cadastro público.

## GitHub

Crie um repositório vazio no GitHub, sem README/licença inicial, e depois configure o remoto:

```powershell
git remote add origin https://github.com/SEU-USUARIO/rom-lavacar.git
git add .
git commit -m "feat: implementar MVP do Rom Lavacar"
git push -u origin main
```

Não inclua banco de dados, senhas, chaves ou arquivo `.env` no repositório.
