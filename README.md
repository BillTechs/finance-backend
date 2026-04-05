💰 Finance Data Processing and Access Control Backend

 📌 Objective

This project is a backend system for managing financial records with role-based access control. It demonstrates API design, data modeling, business logic, and secure access handling using Django and Django REST Framework.



 🚀 Features

🔹 User & Role Management

* Custom user model
* Roles:

  * Viewer → Read-only access
  * Analyst→ Read + Dashboard access
  * Admin → Full access (CRUD + user management)
* Role-based permissions enforced at backend level



 🔹 Financial Records Management

* Create financial records
* View records
* Update records
* Delete records
* Fields:

  * Amount
  * Type (Income / Expense)
  * Category
  * Date
  * Notes



 🔹 Filtering Support

Users can filter records using query parameters:

```
/api/records/?type=income
/api/records/?category=food
/api/records/?start_date=2026-01-01&end_date=2026-12-31
```



 🔹 Dashboard Summary API

Provides aggregated financial insights:

* Total Income
* Total Expense
* Net Balance

Endpoint:

```
/api/dashboard/summary/
```



 🔹 Access Control Logic

| Role    | Permissions              |
| ------- | ------------------------ |
| Viewer  | View records only        |
| Analyst | View records + Dashboard |
| Admin   | Full CRUD access         |



 🔹 Validation & Error Handling

* Amount must be positive
* Proper error responses using Django REST Framework
* HTTP status codes handled correctly



 🔹 Data Persistence

* SQLite database used for storage



 🛠️ Tech Stack

* Backend Framework: Django
* API Framework: Django REST Framework
* Database: SQLite
* Language:Python



 📂 Project Structure

```
core/          → Main project settings
users/         → Custom user model & roles
records/       → Financial records APIs
dashboard/     → Summary and analytics APIs
```



 ⚙️ Setup Instructions

1. Clone the repository

```
git clone <your-repo-link>
cd project-folder
```



 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```



 3. Install dependencies

```
pip install django djangorestframework
```


4. Apply migrations

```
python manage.py makemigrations
python manage.py migrate
```



5. Create superuser

```
python manage.py createsuperuser
```



 6. Run server

```
python manage.py runserver
```



 🔐 Authentication

* Session-based authentication using Django
* Login URL:

```
/api-auth/login/
```



 📡 API Endpoints

 🔹 Records

* `GET /api/records/` → List records
* `POST /api/records/` → Create record (Admin only)
* `GET /api/records/{id}/` → Retrieve
* `PUT /api/records/{id}/` → Update (Admin only)
* `DELETE /api/records/{id}/` → Delete (Admin only)



 🔹 Dashboard

* `GET /api/dashboard/summary/` → Financial summary (Analyst/Admin only)



🧪 Testing

APIs can be tested using:

* Browser (DRF UI)
* Postman (optional)



🧠 Assumptions

* Users are managed via Django Admin
* Roles are manually assigned by admin
* SQLite is used for simplicity



✨ Possible Enhancements

* JWT Authentication
* Pagination
* Search functionality
* Advanced analytics (monthly trends, category breakdown)
* Unit testing



 👨‍💻 Author

Developed as part of a backend assessment project to demonstrate API design, data processing, and access control.


