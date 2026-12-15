# 🅿️ Slot Nexus — Smart Parking Management System

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![MySQL Workbench](https://img.shields.io/badge/MySQL_Workbench-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

A modern, full-stack **Smart Parking Management System** built with **FastAPI**, **SQLAlchemy**, and **Jinja2** in a sleek dark theme. Slot Nexus streamlines parking reservations for drivers while giving administrators a real-time control center to monitor occupancy, manage slots and pricing, and export reports.

---

## 🎯 Problem Solved

- **Eliminates time wastage:** Drivers can see available parking slots in real time before arriving.
- **Reduces congestion:** Instant slot booking and allocation prevent aimless circling.
- **Centralized monitoring:** Admins can track live occupancy, active sessions, and slot status (`Vacant` vs. `Allocated`) from one dashboard.

---

## ✨ Key Features

### 🔐 Two-Portal Authentication (`/login`)
- **Portal Selector:** Choosing **Login** presents a clean two-sided portal selector for **User Side** and **Admin Side**.
- **JWT + Bcrypt Security:** Role-based access control (`user` and `admin`) with hashed passwords and bearer token authentication.

### 🚗 User Side (`/dashboard`)
- **Account & Profile:** Register, sign in, and manage user profile details.
- **Vehicle Management:** Add and manage registered vehicles (license plate, type, make, model, color).
- **Slot Discovery & Booking:** Browse available slots across floors and zones, reserve slots, and view active reservations.

### 🛡️ Admin Control Center (`/admin`)
- **Live Overview Dashboard:**
  - Featured active session card with vehicle illustration, customer, slot code, and plate details.
  - Real-time KPI cards with sparklines (**Active Sessions**, **Bookings Today**, **Available / Vacant Spaces**).
  - **KPI Performance** monthly bar chart & **Parking Zone Allocation** semi-circular gauge.
- **Parking Slots & Pricing:**
  - Visual slot grid where booked slots are highlighted as **Allocated** (with occupant & plate info) and free slots appear as **Vacant**.
  - Add new parking slots (`+ Add Slot`) and update hourly rates inline.
- **Bookings & Sessions:**
  - Monitor all customer reservations and update statuses (`Active`, `Completed`, `Cancelled`), automatically freeing slots back to **Vacant** when completed or cancelled.
- **Reports & Export:**
  - Zone-level capacity and utilization breakdown with one-click **CSV Report** download.

---

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python)
- **ORM & Database:** SQLAlchemy + SQLite (`backend/slotwise.db`) with MySQL Workbench export (`export_mysql.py`)
- **Authentication:** JWT (`python-jose`) + Bcrypt (`passlib`)
- **Frontend:** HTML5, CSS3 (Dark Indigo/Cyan Theme), Vanilla JS, Jinja2 Templates

---

## 📁 Project Structure

```text
Slot Nexus/
├── backend/
│   ├── app/
│   │   ├── core/              # App config & SQLAlchemy database setup
│   │   ├── models/            # ORM models & Pydantic schemas
│   │   ├── routers/           # auth.py, user.py, admin.py
│   │   ├── services/          # Business logic
│   │   ├── static/            # CSS & JS assets
│   │   ├── templates/         # index.html, login.html, register.html, dashboard.html, admin_dashboard.html
│   │   ├── utils/             # JWT & role-based auth helpers
│   │   └── main.py            # FastAPI entry point
│   ├── seed_db.py             # Seeds 20 parking slots across Floors 1–2
│   ├── view_db.py             # Prints all database tables in terminal
│   ├── export_mysql.py        # Exports slotwise.db to slotwise_mysql_dump.sql
│   ├── slotwise.db            # SQLite database
│   └── requirements.txt
├── start_slot_nexus.bat       # Quick-start script for Windows
└── README.md
```

---

## 🚦 Getting Started

### 1. Clone & Install Dependencies
```powershell
git clone <repository-url>
cd "Slot Nexus\backend"
pip install -r requirements.txt
```

### 2. Seed Parking Slots (First Time)
```powershell
python seed_db.py
```

### 3. Run the Server
```powershell
uvicorn app.main:app --reload
```
Or double-click `start_slot_nexus.bat` from the project root.

### 4. Access the App
- **Home:** `http://127.0.0.1:8000/`
- **Login (User / Admin Portal):** `http://127.0.0.1:8000/login`
  - **Default Admin Credentials:** `admin@slotwise.com` / `admin123`
- **API Docs (Swagger):** `http://127.0.0.1:8000/docs`

---

## 🗄️ Viewing the Database

- **In Terminal:**
  ```powershell
  cd backend
  python view_db.py
  ```
- **In MySQL Workbench:**
  ```powershell
  cd backend
  python export_mysql.py
  ```
  Open the generated `backend/slotwise_mysql_dump.sql` in **MySQL Workbench** (**File → Open SQL Script...**) while connected to your local MySQL instance and click **⚡ Execute**.
