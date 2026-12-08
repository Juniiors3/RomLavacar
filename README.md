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

## Deploy no Render

1. Envie este repositório para o GitHub com os arquivos `render.yaml` e `build.sh`.
2. No Render, crie um **Blueprint** apontando para o repositório e aplique `render.yaml`. Ele configura o serviço web e PostgreSQL. Escolha um plano de serviço que permita acesso ao Shell para executar as etapas iniciais abaixo.
3. O Render define `SECRET_KEY` e `DATABASE_URL`; o aplicativo lê o hostname Render automaticamente e força HTTPS, cookies seguros e CSRF confiável.
4. Após o primeiro deploy, crie um operador pelo **Shell** do serviço web:

   ```bash
   python manage.py createsuperuser
   ```

5. Acesse `/login/` no domínio exibido pelo Render. Não há cadastro público.

O banco gratuito do Render pode expirar ou ter limitações de retenção; escolha um plano adequado e configure backups para uso real. Não use SQLite em produção.

## GitHub

Crie um repositório vazio no GitHub, sem README/licença inicial, e depois configure o remoto:

```powershell
git remote add origin https://github.com/SEU-USUARIO/rom-lavacar.git
git add .
git commit -m "feat: implementar MVP do Rom Lavacar"
git push -u origin main
```

Não inclua banco de dados, senhas, chaves ou arquivo `.env` no repositório.
