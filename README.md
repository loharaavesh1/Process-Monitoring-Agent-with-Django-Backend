# Process Monitoring Agent with Django Backend

This project is a **Django-based dashboard** integrated with a local **agent executable** (`agent.exe`) that can send process/system information to the Django backend and display it in the web dashboard.

##  Project Structure

```
process_agent/
│── agent_dashboard/        # Django project configuration (settings, wsgi, asgi)
│── dashboard/              # Django app for process agent data
│   ├── migrations/         # Database migrations
│   ├── templates/          # HTML templates for the dashboard
│   ├── admin.py            # Django admin configuration
│   ├── apps.py             # App configuration
│   ├── models.py           # Database models for agent data
│   ├── urls.py             # URL routing for dashboard views
│   ├── views.py            # Core logic to handle data and render UI
│   └── ...
│── venv/                   # Virtual environment (Python)
│── db.sqlite3              # SQLite database
│── manage.py               # Django management script
│── agent.py                # Agent script (compiled into agent.exe)
│── agent.spec              # PyInstaller spec file
│── config.ini              # Configuration file for agent.exe
```

---

## Installation

1. **Clone or copy the project**

   ```bash
   cd process_agent
   ```

2. **Set up virtual environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install django requests
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **Run the Django server**

   ```bash
   python manage.py runserver
   ```

   The dashboard will be available at:
    [http://127.0.0.1:8000/dashboard/](http://127.0.0.1:8000/dashboard/)

---

##  Running the Agent

1. Ensure `config.ini` is properly configured:

   ```ini
   [DEFAULT]
   DJANGO_SERVER = http://127.0.0.1:8000/dashboard/
   ```

2. Run the agent executable:

   ```bash
   agent.exe
   ```

   > The agent collects process/system info and sends it to the Django server.

---

##  Development

If you need to rebuild the agent executable from `agent.py`, use **PyInstaller**:

```bash
pip install pyinstaller
pyinstaller --onefile agent.py
```

The executable will be created inside the `dist/` folder.

---

##  Notes

* Make sure the Django server is running **before** starting the agent.
* The default database is **SQLite**, but you can configure PostgreSQL/MySQL in `settings.py`.
* If you face issues with `agent.exe` closing immediately, run `agent.py` directly with:

  ```bash
  python agent.py
  ```

---
