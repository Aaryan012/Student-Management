# Student Management System

A simple **Student Management System** built using **Django** that allows users to register/login and perform full CRUD operations on student records.

## Features

* User Authentication

  * User Registration
  * User Login & Logout

* Student Management

  * Add Student
  * View Student List
  * Update Student Details
  * Delete Student

* Image Upload Support (Optional)

* Responsive UI using Bootstrap

---

## Technologies Used

* Python
* Django
* SQLite3
* HTML
* CSS
* Bootstrap

---

## Project Structure

```bash
student
│
├── manage.py
├── db.sqlite3
├── media/
├── home/
	├── templates/
		├── home/
		├── base.html
	└── app/
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/student-management-system.git
```

### 2. Navigate to Project Folder

```bash
cd student-management-system
```

### 3. Create Virtual Environment

```bash
python -m venv myenv
```

### 4. Activate Virtual Environment

#### Windows

```bash
myenv\Scripts\activate
```

#### Linux/Mac

```bash
source myenv/bin/activate
```

### 5. Install Requirements

```bash
pip install -r requirements.txt
```

### 6. Run Migrations

```bash
python manage.py migrate
```

### 7. Start Development Server

```bash
python manage.py runserver
```

---

## Usage

1. Register a new account
2. Login using your credentials
3. Add new student records
4. Update existing student information
5. Delete student records
6. View all added students

---

## Screenshots
```bash
screenshots/home.png
screenshots/login.png
screenshots/register.png
screenshots/view.png
```

---

## Future Improvements

* Search Functionality
* Pagination
* REST API Integration
* Role-based Authentication
* Deployment on Cloud

---

## Author

**Aaryan Khadka**

---

## License

This project is for educational purposes.
