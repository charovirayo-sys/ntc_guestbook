# NTC Guestbook

NTC Guestbook is a simple web application built with Django that allows visitors to leave messages and view recent guestbook entries. All submitted messages are saved in a database so they can be accessed whenever the application is running.

## Project Structure

The project is organized into different folders and files to keep the code easy to manage and maintain.

- `guestbook/` – Contains the main application files, including views, models, forms, URLs, and the guestbook HTML template.
- `guestbook_project/` – Contains the main project configuration, such as settings, root URLs, and other important files.
- `manage.py` – Used to run Django commands and manage the application.
- `requirements.txt` – Lists the Python packages needed to run the project.
- `db.sqlite3` – Stores the guestbook entries in a local SQLite database.

## Quick Start

Follow these steps to run the NTC Guestbook application on your computer.

**1. Activate the virtual environment**

Open PowerShell, navigate to the `ntc_guestbook` folder, and activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

**2. Install dependencies and prepare the database**

Install the required packages and apply the database migrations:

```powershell
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
```

**3. Start the Django server**

Run the following command to start the application:

```powershell
python manage.py runserver
```

If port `8000` is already being used, you can run the application on port `8001` instead:

```powershell
python manage.py runserver 8001
```

**4. Open the application**

Once the server is running, open your browser and visit:

`http://127.0.0.1:8000/`

If you used port `8001`, visit `http://127.0.0.1:8001/` instead.

## Author

- **Name:** Charo
- **GitHub Repository:** [charovirayo-sys/ntc_guestbook](https://github.com/charovirayo-sys/ntc_guestbook)

## Push to GitHub

After updating the README file, use these commands in PowerShell to save and upload your changes to GitHub:

```powershell
git add README.md
git commit -m "Update project README"
git push
```
