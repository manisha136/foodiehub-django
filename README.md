<<<<<<< HEAD
# 🍕 Foodie Hub — Django Food Delivery Web Application

A full-stack food delivery web application built with **Python Django** and **SQLite**.
Perfect as a second-year college project!

---

## 📦 Features

- 🔐 **User Authentication** — Login & Signup system
- 🏪 **Restaurant Listings** — Browse & search restaurants
- 🍽️ **Menu Pages** — Category-wise menu with Veg/Non-Veg badges
- 🛒 **Cart System** — Add, remove, update quantities
- 📦 **Order Placement** — Delivery address, phone, payment method (COD/UPI)
- ✅ **Order Confirmation** — With order summary & status
- 📋 **My Orders** — Order history with status tracking
- 🔧 **Admin Panel** — Full Django admin at `/admin/`

---

## 🚀 Setup & Run

### Step 1 — Prerequisites
Make sure Python 3.10+ is installed:
```
python --version
```

### Step 2 — Install dependencies
```bash
pip install django pillow
```

### Step 3 — Navigate to project
```bash
cd foodiehub
```

### Step 4 — Run database migrations
```bash
python manage.py migrate
```

### Step 5 — Seed sample data (restaurants + menu items)
```bash
python seed_data.py
```

### Step 6 — Start the server
```bash
python manage.py runserver
```

### Step 7 — Open in browser
```
http://127.0.0.1:8000/
```

---

## 🔑 Default Accounts

| Role  | Username | Password |
|-------|----------|----------|
| Admin | admin    | admin123 |

Admin panel: `http://127.0.0.1:8000/admin/`

---

## 🗂️ Project Structure

```
foodiehub/
├── manage.py               # Django management script
├── seed_data.py            # Sample data seeder
├── requirements.txt        # Python dependencies
├── db.sqlite3              # SQLite database (created after migrate)
│
├── foodiehub/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── core/                   # Main app
    ├── models.py           # Database models
    ├── views.py            # Business logic
    ├── urls.py             # URL routing
    ├── admin.py            # Admin configuration
    ├── migrations/         # Database migrations
    └── templates/core/     # HTML templates
        ├── base.html
        ├── home.html           ← Login/Signup
        ├── restaurants.html    ← Restaurant listing
        ├── restaurant_detail.html ← Menu page
        ├── cart.html           ← Cart & checkout
        ├── order_confirmation.html
        └── my_orders.html
```

---

## 🗄️ Database Models

| Model       | Description                          |
|-------------|--------------------------------------|
| Restaurant  | Name, cuisine, rating, delivery time |
| MenuItem    | Dish name, price, category, veg/non  |
| Cart        | User + item + quantity               |
| Order       | Delivery details, status, total      |
| OrderItem   | Snapshot of ordered items            |

---

## 🛠️ Tech Stack

- **Backend:** Python 3.x, Django 4.x
- **Database:** SQLite (built-in, no setup needed)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Fonts:** Google Fonts (Playfair Display, DM Sans)
- **Auth:** Django's built-in authentication system

---

## 👨‍💻 College Project Notes

This project demonstrates:
- MVC architecture (Django's MVT pattern)
- ORM-based database operations
- User authentication & session management
- CRUD operations (Create, Read, Update, Delete)
- Template inheritance in Django
- Form handling with CSRF protection
- Django Admin interface
- URL routing & views

---

Made with ❤️ using Python & Django
=======
# foodiehub-django
A food delivery web application using django
>>>>>>> 755242af5c2fca37b97a358bc8566591c639652b
