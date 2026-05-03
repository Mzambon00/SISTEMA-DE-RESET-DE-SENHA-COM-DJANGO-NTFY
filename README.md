<div align="center">

# 🔐 Django Auth System with NTFY Password Reset

### Sistema de Autenticação Completo com Recuperação de Senha via NTFY

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-4.2+-green?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?logo=bootstrap&logoColor=white)
![NTFY](https://img.shields.io/badge/NTFY-Notifications-orange?logo=ntfy&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Status](https://img.shields.io/badge/Status-Production-brightgreen)

[![GitHub stars](https://img.shields.io/github/stars/Mzambon00/django-ntfy-auth-system)](https://github.com/Mzambon00/django-ntfy-auth-system/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Mzambon00/django-ntfy-auth-system)](https://github.com/Mzambon00/django-ntfy-auth-system/network)
[![GitHub issues](https://img.shields.io/github/issues/Mzambon00/django-ntfy-auth-system)](https://github.com/Mzambon00/django-ntfy-auth-system/issues)

</div>

---

## 📌 Sobre o Projeto

Sistema web completo de autenticação desenvolvido com **Django** que oferece:

- ✅ Registro e login de usuários
- ✅ Recuperação de senha via **NTFY** (notificações push)
- ✅ Interface moderna com **Bootstrap 5**
- ✅ Segurança robusta com tokens temporários
- ✅ Dashboard personalizado

### 🎥 Demonstração

<div align="center">
  <img src="https://via.placeholder.com/800x400/0d6efd/white?text=Tela+de+Login" alt="Tela de Login" width="45%">
  <img src="https://via.placeholder.com/800x400/198754/white?text=Tela+de+Reset" alt="Tela de Reset" width="45%">
</div>

---

## ✨ Funcionalidades

### 🔐 Autenticação
| Funcionalidade | Status |
|----------------|--------|
| Login com username/email | ✅ |
| Registro de usuários | ✅ |
| Logout seguro | ✅ |
| Sessões persistentes | ✅ |

### 🔑 Recuperação de Senha
| Funcionalidade | Status |
|----------------|--------|
| Solicitação por email | ✅ |
| Token único UUID v4 | ✅ |
| Expiração de token (15 min) | ✅ |
| Notificação via NTFY | ✅ |
| Formulário de nova senha | ✅ |

### 🎨 Interface
| Funcionalidade | Status |
|----------------|--------|
| Design responsivo | ✅ |
| Bootstrap 5 | ✅ |
| Mensagens flash | ✅ |
| Validação em tempo real | ✅ |
| Dark mode | 🚧 |

---

## 🛠️ Tecnologias Utilizadas

<div align="center">

| Tecnologia | Versão | Descrição |
|------------|--------|------------|
| **Django** | 4.2+ | Framework web |
| **SQLite** | 3.x | Banco de dados |
| **Bootstrap** | 5.3 | Interface |
| **NTFY** | Latest | Notificações |
| **bcrypt** | 4.1+ | Hash de senhas |
| **Requests** | 2.31+ | HTTP client |

</div>

---

## 🚀 Começando

### 📋 Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes)
- Git

### 🔧 Instalação

```bash
# 1. Clone o repositório
git clone https://github.com/Mzambon00/django-ntfy-auth-system.git
cd django-ntfy-auth-system

# 2. Crie um ambiente virtual
python -m venv venv

# 3. Ative o ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Configure as variáveis de ambiente
cp .env.example .env
# Edite o arquivo .env com suas configurações

# 6. Execute as migrações
python manage.py migrate

# 7. Crie um superusuário
python manage.py createsuperuser

# 8. Inicie o servidor
python manage.py runserver
