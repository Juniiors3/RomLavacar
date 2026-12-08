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

## Deploy no PythonAnywhere (conta gratuita)

1. Crie uma conta no PythonAnywhere e abra um **Bash console**.
2. Clone o repositório e instale as dependências:

   ```bash
   git clone https://github.com/Juniiors3/RomLavacar.git
   cd RomLavacar
   python3.10 -m venv ~/.virtualenvs/romlavacar
   source ~/.virtualenvs/romlavacar/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```

   Se `python3.10` não estiver disponível no plano, use uma versão oferecida pelo PythonAnywhere e compatível com Django 4.2.

3. Na aba **Web**, crie um app **Manual configuration** com a mesma versão de Python do virtualenv. O domínio gratuito será mostrado ali (`seuusuario.pythonanywhere.com`).
4. Edite o arquivo WSGI apontado na aba **Web** e substitua o conteúdo pelo trecho abaixo, ajustando o caminho para o seu usuário:

   ```python
   import os
   import sys

   project_home = "/home/juniiorsf3/RomLavacar"
   if project_home not in sys.path:
       sys.path.insert(0, project_home)
   os.environ["SECRET_KEY"] = "xX4pA8Ffn27UrZmPZ1GpA0Vvj_4xJgef7D7HRkXQgrOgLhmVO3jPVq73KtRJZqB-Upk"
   os.environ["DEBUG"] = "False"
   os.environ["PYTHONANYWHERE_DOMAIN"] = "juniiorsf3.pythonanywhere.com"
   os.environ["ALLOWED_HOSTS"] = "juniiorsf3.pythonanywhere.com"
   os.environ["CSRF_TRUSTED_ORIGINS"] = "https://juniiorsf3.pythonanywhere.com"
   os.environ["DJANGO_SETTINGS_MODULE"] = "romlavacar.settings"

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

   Gere a chave localmente com `python -c 'import secrets; print(secrets.token_urlsafe(50))'` ; não reutilize a chave de exemplo.
   xX4pA8Ffn27UrZmPZ1GpA0Vvj_4xJgef7D7HRkXQgrOgLhmVO3jPVq73KtRJZqB-Upk


5. Na aba **Web**, configure o virtualenv como `/home/juniiorsf3/.virtualenvs/romlavacar`. Em **Static files**, adicione URL `/static/` e caminho `/home/juniiorsf3/RomLavacar/staticfiles`.
6. Clique **Reload** na aba **Web** e acesse `https://juniiorsf3.pythonanywhere.com/login/`.

SQLite fica no diretório persistente do projeto. Faça backup periódico. O plano gratuito tem limites e o site pode precisar de renovação periódica conforme as regras vigentes do PythonAnywhere. Não há cadastro público: crie o operador via `createsuperuser`.

## GitHub

Crie um repositório vazio no GitHub, sem README/licença inicial, e depois configure o remoto:

```powershell
git remote add origin https://github.com/SEU-USUARIO/rom-lavacar.git
git add .
git commit -m "feat: implementar MVP do Rom Lavacar"
git push -u origin main
```

Não inclua banco de dados, senhas, chaves ou arquivo `.env` no repositório.
https://juniiorsf3.pythonanywhere.com/login/
Usuário: teste
Endereço de email: juniiors3@gmail.como 
senha udtq (numeros)