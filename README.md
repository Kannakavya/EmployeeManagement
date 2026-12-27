# Employee Management System

A web-based **Employee Management System** developed using Python Django and MySQL. This application helps manage employee information efficiently by providing features to register, view, search, update, and delete employee records.

## 🚀 Project Overview

The Employee Management System is designed to simplify employee record management. It provides a user-friendly interface to maintain employee details and perform CRUD (Create, Read, Update, Delete) operations.

## ✨ Features

- **Employee Registration:** Add new employees with their personal and professional details.
- **View Employees:** Display all registered employee records in a table.
- **Search Employees:** Search employees by first name, last name, email, and department.
- **Case-Insensitive Search:** Search works with both uppercase and lowercase letters.
- **Update Employee:** Edit existing employee information.
- **Delete Employee:** Remove employee records.
- **Data Validation:** Validate required fields and handle duplicate email addresses.
- **Database Integration:** Store and manage employee information using MySQL.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML | Page structure |
| MySQL | Database management |
| Django ORM | Database operations |

## 📂 Project Structure

```text
EmployeeManagement/
│
├── myenv/
│
└── employeeproject/
    │
    ├── employeeproject/
    │   ├── settings.py
    │   ├── urls.py
    │   └── wsgi.py
    │
    ├── employee/
    │   ├── migrations/
    │   ├── templates/
    │   │   └── employee/
    │   │       ├── home.html
    │   │       ├── register.html
    │   │       ├── employee_list.html
    │   │       ├── update.html
    │   │       └── delete.html
    │   │
    │   ├── models.py
    │   ├── views.py
    │   ├── urls.py
    │   └── admin.py
    │
    ├── manage.py
    └── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd employeeproject
```

### 3. Create a Virtual Environment

```bash
python -m venv myenv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
myenv\Scripts\activate
```

### 5. Install Required Packages

```bash
pip install django mysqlclient
```

### 6. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE employee_db;
```

Configure your database credentials in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'employee_db',
        'USER': 'your_mysql_username',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Replace the username and password with your MySQL credentials.

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 📋 Employee Details

The application manages the following employee information:

- Employee ID
- First Name
- Last Name
- Email
- Phone Number
- Gender
- Department
- Designation
- Salary
- Address
- Created Date

## 🔄 CRUD Operations

| Operation | Description |
|---|---|
| Create | Register a new employee |
| Read | View employee details |
| Update | Modify employee information |
| Delete | Remove employee records |

## 🎯 Project Objective

The main objective of this project is to develop a simple and effective employee management application while gaining practical knowledge of Python, Django, MySQL database connectivity, CRUD operations, and web application development.

## 👩‍💻 Author

**Kavya**

Python | Django | MySQL

---

⭐ If you find this project useful, feel free to explore and contribute.
