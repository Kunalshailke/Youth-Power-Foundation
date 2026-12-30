# YPF - Youth Power Foundation

A Django-based charity website developed as an academic project.

## Features

- Home, About, Services and Causes pages
- Team and Testimonials sections
- Donation information page with a demo QR code
- Contact form with MySQL database integration
- Django Admin Panel for managing website content

## Technologies Used

- Python
- Django
- SQLite
- MySQL
- HTML, CSS, JavaScript
- Bootstrap

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Kunalshailke/Youth-Power-Foundation.git
```

### 2. Navigate to the Project Directory

```bash
cd Youth-Power-Foundation
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root (the same directory as `manage.py`) and add:

```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=ypf
DJANGO_SECRET_KEY=your_django_secret_key
```

Replace the placeholder values with your local MySQL credentials and a Django secret key.

## MySQL Database Setup

MySQL is used separately to store contact form submissions.

Open MySQL Workbench and execute the following SQL commands.

### 1. Create the Database

```sql
CREATE DATABASE ypf;
```

### 2. Select the Database

```sql
USE ypf;
```

### 3. Create the ContactUs Table

```sql
CREATE TABLE ContactUs (
    Name VARCHAR(100),
    Email VARCHAR(100),
    Subject VARCHAR(200),
    Message TEXT
);
```

### ContactUs Table Structure

| Column | Data Type |
|---|---|
| Name | VARCHAR(100) |
| Email | VARCHAR(100) |
| Subject | VARCHAR(200) |
| Message | TEXT |

## SQLite Database

The project includes a pre-populated `db.sqlite3` file containing the existing website content.

- SQLite is used by Django for website content such as About, Causes, Team and Testimonials.
- The included database already contains this content, so you do not need to create it manually.
- Do not delete or replace the included `db.sqlite3` file.
- Django migrations will apply any required database changes while preserving the existing website records.

## Run the Project

### 1. Apply Django Migrations

```bash
python manage.py migrate
```

### 2. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your own admin username, email and password.

### 3. Start the Development Server

```bash
python manage.py runserver
```

Open the following URL in your browser:

`http://127.0.0.1:8000/`

### Django Admin Panel

To manage website content, visit:

`http://127.0.0.1:8000/admin/`

Log in using the administrator account you created.

## Notes

- The donation QR code is for demonstration purposes only.
- Online payments are currently unavailable.
- SQLite and MySQL serve separate purposes in this project.
- This project is intended for educational and demonstration purposes only.


### Frontend Acknowledgement

The frontend styling and interactive elements were developed with the help of external resources and existing libraries, including CSS, SCSS, JavaScript, and Bootstrap. These resources were integrated and customized to work with the Django application.