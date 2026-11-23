# URL Shortener

A small Flask application that stores long URLs in MySQL and redirects short
codes to their original URLs. It also tracks clicks.

## Requirements

- Python 3.10 or newer
- MySQL

## Setup on Windows

Create and activate a virtual environment, then install the project dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy the example configuration and edit `.env` with your own local MySQL
settings. Never commit `.env` or share its contents.

Command Prompt:

```cmd
copy .env.example .env
```

PowerShell:

```powershell
Copy-Item .env.example .env
```

Set `DB_HOST`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME` in `.env`. The example
uses placeholder values; replace them before running the application.

## Create the database

Run this SQL in MySQL Workbench or a MySQL client:

```sql
CREATE DATABASE IF NOT EXISTS url_shortener;

USE url_shortener;

CREATE TABLE IF NOT EXISTS urls (
    id INT AUTO_INCREMENT PRIMARY KEY,
    short_code VARCHAR(10) NOT NULL UNIQUE,
    long_url TEXT NOT NULL,
    clicks INT NOT NULL DEFAULT 0
);
```

## Run

```powershell
python app.py
```

Open <http://127.0.0.1:5000/> in your browser.

## Project structure

```text
url_shortener/
├── app.py
├── database.py
├── requirements.txt
├── .env.example
├── README.md
└── templates/
    ├── index.html
    └── result.html
```

`.env` is local configuration and is excluded by `.gitignore`. If a real
credential was ever committed, rotate it and remove it from Git history before
making the repository public.
