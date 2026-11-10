# 🔗 URL Shortener Web Application

A simple URL Shortener web application built using Python, Flask, and MySQL.

This application converts long URLs into short URLs and redirects users to the original website when the shortened URL is opened.

## 🚀 Features

- Shorten long URLs
- Generate unique short codes
- Redirect short URLs to original URLs
- Store URLs in a MySQL database
- Validate user-entered URLs
- Track the number of clicks
- Simple and user-friendly interface

## 🛠️ Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS

## 📂 Project Structure

```text
url_shortener/
├── app.py
├── database.py
├── requirements.txt
├── README.md
└── templates/
    ├── index.html
    └── result.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd url_shortener
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the MySQL database

Open MySQL Workbench and execute:

```sql
CREATE DATABASE url_shortener;

USE url_shortener;

CREATE TABLE urls (
    id INT AUTO_INCREMENT PRIMARY KEY,
    short_code VARCHAR(10) NOT NULL UNIQUE,
    long_url TEXT NOT NULL,
    clicks INT DEFAULT 0
);
```

### 5. Configure database connection

Update your MySQL connection settings in `database.py`.

Use your own MySQL username, password, and database name.

### 6. Run the application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000/

## 💡 How It Works

1. Enter a long URL in the input field.
2. Click the Shorten URL button.
3. The application generates a short code.
4. The original URL and short code are stored in MySQL.
5. Open the generated short URL to redirect to the original website.
6. The application tracks the number of clicks.

## 📌 Future Improvements

- QR code generation
- Custom short URLs
- URL expiry feature
- Analytics dashboard
- Improved user interface

## 👨‍💻 Author

Shubham Tembhare

BCA Student | Python Developer