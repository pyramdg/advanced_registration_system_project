# Advanced Registration System

A small Django project created to understand how a complete web application is organized — from URL routing and views to models, templates, forms, and database migrations.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2.1-092E20?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)
![Status](https://img.shields.io/badge/status-learning_project-087BCB)

![Registration form](https://raw.githubusercontent.com/pyramdg/portfolio/main/cadastro-usuarios.png)

## What I practiced

- Creating a Django project and application
- Connecting URL routes to function-based views
- Building a simple `Usuario` model
- Working with Django migrations and SQLite
- Sending form data with POST and CSRF protection
- Rendering dynamic data with Django templates
- Styling the interface with Bootstrap

## Project structure

```text
unica/projeto_loginin_usu/
├── app_login_usu/
│   ├── migrations/
│   ├── templates/usuarios/
│   ├── models.py
│   ├── views.py
│   └── tests.py
├── projeto_loginin_usu/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── manage.py
```

## Running the project locally

### 1. Clone the repository

```bash
git clone https://github.com/pyramdg/advanced_registration_system_project.git
cd advanced_registration_system_project/unica/projeto_loginin_usu
```

### 2. Create and activate a virtual environment

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Linux or macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Django

```bash
pip install "Django==5.2.1"
```

### 4. Prepare the database

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## Routes

| Route | Purpose |
|---|---|
| `/` | Displays the registration form |
| `/usuarios/` | Processes the form and displays user records |

## What I learned

This project helped me connect concepts that initially seemed separate: routes, views, models, templates, and form handling. It became part of the foundation I later used while building larger backend projects such as the [PMCA water monitoring platform](https://github.com/pyramdg/pmca-monitoramento-agua).

## Notes

This is a learning project and is not configured for production use. The current settings use Django's development mode and a local SQLite database.

---

Developed by [Gilson Lourenço](https://github.com/pyramdg) · [View my portfolio](https://github.com/pyramdg/portfolio)
