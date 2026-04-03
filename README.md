# Sistema de Agendamento Médico
# Sistema de Agendamento Médico

Sistema web para agendamento de consultas médicas, desenvolvido com **Django**, **Django REST Framework**, **MySQL**, **HTML5**, **CSS3** e **JavaScript**.

A aplicação permite:

- cadastro e autenticação de pacientes
- atualização de dados pessoais
- busca automática de endereço por CEP
- agendamento de consultas com médicos em horários disponíveis
- edição e cancelamento de agendamentos
- painel administrativo com controle de usuários
- cadastro de especialidades médicas
- cadastro de médicos
- gestão e visualização de agendamentos
- controle de níveis de acesso

---

# Tecnologias utilizadas

- Python 3.13
- Django 5.2.12
- Django REST Framework
- MySQL 8
- HTML5
- CSS3
- JavaScript
- ViaCEP
- VLibras

---

# Requisitos para rodar o projeto

Antes de iniciar, é necessário ter instalado na máquina:

- Python 3.13 ou superior
- MySQL 8.x
- Git
- VS Code ou outra IDE/editor
- pip
- ambiente virtual do Python (`venv`)

> Atenção: o projeto foi testado com **MySQL 8**.  
> Não é recomendado utilizar MariaDB antigo, como algumas versões distribuídas no XAMPP, pois isso pode gerar incompatibilidades com o Django.

---

# Clonando o projeto

Clone o repositório:

bash 
    git clone https://github.com/seu-usuario/seu-repositorio.git 

# ESTRUTURA PRINCIPAL DO PROJETO
.
├── apps/
├── config/
├── static/
├── templates/
├── .env
├── manage.py
├── modelagem_mysql.sql
├── requirements.txt
└── README.md

# CRIANDO UM AMBIENTE VIRTUAL
python -m venv .venv

# ATIVANDO AMBIENTE VIRTUAL
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

# INSTALANDO AS DEPENDENCIAS
pip install -r requirements.txt

## Banco de dados, MUITO IMPORTANTE !!!
Atenção: o projeto foi testado com **MySQL 8**.  
> Não é recomendado utilizar MariaDB antigo, como algumas versões distribuídas no XAMPP, pois isso pode gerar incompatibilidades com o Django.

# BAIXAR A VERSÃO DE 2.1M  NO SITE DA ORACLE:
    https://dev.mysql.com/downloads/installer/

Após instalar o MYSQL 
Crie um banco MySQL, por exemplo:

```sql
CREATE DATABASE clinica_medica CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Depois ajuste as variáveis no arquivo `.env`:

```env
SECRET_KEY=sua-chave-aqui
DEBUG=True

DB_NAME=clinica_medica
DB_USER=root
DB_PASSWORD=123456
DB_HOST=127.0.0.1
DB_PORT=3306
```

## Migrações

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## Executar

```bash
python manage.py runserver
```

## Estrutura resumida

- `apps/usuarios`: autenticação e usuários com níveis de acesso
- `apps/pacientes`: perfil do paciente
- `apps/especialidades`: especialidades médicas
- `apps/medicos`: médicos e agendas
- `apps/agendamentos`: agendamentos e regras de conflito
- `apps/dashboard`: views do painel
- `templates/base`: bases HTML do site e do painel
- `static/css`: CSS próprio responsivo

## Fluxo principal

### Paciente
1. cria conta
2. faz login
3. preenche dados
4. busca endereço pelo CEP
5. escolhe médico e horário disponível
6. agenda a consulta
7. pode visualizar, editar e cancelar

### Administrativo
1. acessa o painel
2. cadastra especialidades
3. cadastra médicos
4. configura agenda do médico
5. acompanha os agendamentos



# VERSIONAMENTO
Antes de subir o projeto para o GitHub, garantir que os arquivos abaixo estejam no .gitignore:

venv/
__pycache__/
*.pyc
.env
db.sqlite3
.DS_Store
.idea/
.vscode/
