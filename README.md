# 🏠 Shelter — Sistema de Cadastro para Abrigo de Crianças

Sistema web desenvolvido com **Django e Python** para gerenciamento de crianças em um abrigo. O projeto permite registrar informações importantes do dia a dia, como medicações, cuidadoras, relatórios de plantões e estatísticas gerais.

---

## 📌 Funcionalidades

 👶 **Cadastro de crianças**

  * Nome, idade, gênero e informações básicas

 💊 **Controle de medicações**

  * Registro de medicamentos por criança
  * Informações como horário, dosagem e observações

 👩‍⚕️ **Cadastro de cuidadoras**

  * Registro das responsáveis pelo cuidado das crianças

 📝 **Relatórios de plantão**

  * Anotações diárias sobre ocorrências, comportamento e atividades

 🖼️ **Upload de mídia**

  * Armazenamento de imagens ou arquivos relacionados às crianças

 📊 **Estatísticas**

  * Quantidade de crianças cadastradas
  * Distribuição por gênero (meninas e meninos)

---

## 🚀 Tecnologias utilizadas

* Python
* Django
* SQLite (padrão do Django)
* HTML / CSS (templates)

---

## ⚙️ Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/mleticiab/shelter.git
cd shelter
```

---

### 2. Criar e ativar ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 4. Rodar migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 5. Criar superusuário (opcional)

```bash
python manage.py createsuperuser
```

---

### 6. Iniciar o servidor

```bash
python manage.py runserver
```

Acesse no navegador:

```
http://127.0.0.1:8000/
```

---

## 📁 Estrutura básica do projeto

```bash
shelter/
│
├── shelter/        # configurações do projeto
├── app/            # app principal
├── templates/      # arquivos HTML
├── static/         # arquivos CSS/JS
├── media/          # uploads
├── db.sqlite3      # banco de dados (não versionado)
└── manage.py
```

---

## 🔒 Boas práticas

* O arquivo `.env` não está incluído por segurança
* O banco de dados (`db.sqlite3`) não é versionado
* O ambiente virtual (`venv`) não é incluído no repositório

---

## 💡 Possíveis melhorias

* Sistema de autenticação com níveis de acesso
* Dashboard com gráficos mais detalhados
* Notificações de medicação
* API REST com Django REST Framework
* Deploy em nuvem (Render, Railway, etc.)

---

## 👩‍💻 Autora

Desenvolvido por **Leticia Barbosa**
Projeto com fins de estudo e portfólio.
