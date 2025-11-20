# 🍽️ Restaurant Management System

A modern, full-featured restaurant management system built with Flask and Streamlit.

## ✨ Features

- 🔐 **Secure Authentication** - Login system for staff and admin users
- 📅 **Reservation Management** - Create, view, modify, and cancel reservations
- 🍽️ **Menu Management** - View and manage menu items
- 📦 **Order Management** - Place and track orders
- 👨‍💼 **Staff Panel** - Edit restaurant details
- 👤 **Admin Panel** - User management (create, update, delete users)
- 💾 **Database Viewer** - Built-in viewer to inspect database contents
- 🎨 **Modern UI** - Beautiful, responsive interface with Streamlit

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd Restaurant-Management-System
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

### Running the Application

You need to run **two separate applications** - the backend Flask API and the frontend Streamlit interface.

#### Terminal 1: Start the Flask Backend
```bash
python app.py
```

The backend will run on `http://127.0.0.1:5000`

#### Terminal 2: Start the Streamlit Frontend
```bash
streamlit run streamlit_app.py
```

The frontend will open in your browser at `http://localhost:8501`

## 🔐 Login Credentials

Use any username/password combination that's registered in the system. The first time you run the app, you'll need to create a user through the Admin Panel.

To create initial users, you can:
1. Start the Flask backend
2. Use curl/Postman to create a user:
```bash
curl -X POST http://127.0.0.1:5000/users \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "password123"}'
```

Or use Python:
```python
import requests
requests.post('http://127.0.0.1:5000/users', 
              json={'username': 'admin', 'password': 'password123'})
```

## 📖 Application Structure

```
Restaurant-Management-System/
├── app.py                 # Flask backend
├── streamlit_app.py       # Streamlit frontend (main entry point)
├── auth.py               # Authentication module
├── models.py             # Database models
├── config.py             # Configuration
├── requirements.txt      # Python dependencies
├── routes/               # Flask route blueprints
│   ├── admin.py
│   ├── staff.py
│   └── customers.py
├── migrations/           # Alembic migrations
├── instance/             # Instance files (database)
│   └── restaurant.db
└── pages/                # Streamlit pages (for multi-page apps)
```

## 🎯 Pages Overview

### 🏠 Dashboard
- Overview statistics
- System health status
- Quick access to all features

### 📅 Reservations
- Create new reservations
- View all reservations
- Modify reservation details
- Cancel reservations

### 🍽️ Menu Management
- View all menu items
- Display prices and details

### 📦 Orders
- Place new orders
- View order history
- Track order status

### 👨‍💼 Staff Panel
- View restaurant details
- Edit restaurant information (name, location, contact)

### 👤 Admin Panel
- Create new users
- Update user credentials
- Delete users

### 💾 Database Viewer
- View all database tables
- Inspect records
- Real-time data updates

## 🗄️ Database

The application uses SQLite with the following tables:
- `user` - User accounts
- `reservation` - Customer reservations
- `menu_item` - Menu items
- `order` - Orders
- `payment` - Payment information
- `restaurant_detail` - Restaurant information

Database file location: `instance/restaurant.db`

### View Database in VS Code
1. Install the "SQLite" extension by alexcvzz
2. Right-click on `instance/restaurant.db`
3. Select "Open Database"
4. Browse tables and run queries

## 🔄 API Endpoints

### Reservations
- `GET /reservations` - Get all reservations
- `POST /reservations` - Create reservation
- `PUT /reservations/<id>` - Update reservation
- `DELETE /reservations/<id>` - Delete reservation

### Menu
- `GET /menu` - Get all menu items

### Orders
- `GET /order/view` - Get all orders
- `POST /order` - Create order

### Restaurant Details
- `GET /restaurant_details` - Get details
- `PUT /restaurant_details` - Update details

### Users
- `POST /users` - Create user
- `PUT /users/<id>` - Update user
- `DELETE /users/<id>` - Delete user

## 🛠️ Troubleshooting

### Backend not connecting
- Ensure Flask is running on port 5000
- Check if `http://127.0.0.1:5000` is accessible
- Look for error messages in Flask terminal

### Database errors
- Delete `instance/restaurant.db` and restart to reset database
- Ensure database file has read/write permissions

### Authentication issues
- Create a user via the API before logging in
- Check Flask console for database errors

## 📝 Development

### Creating new users via Flask
```python
from app import app, db
from models import User

with app.app_context():
    new_user = User(username='testuser', password_hash='hash_here')
    db.session.add(new_user)
    db.session.commit()
```

### Database migrations
```bash
flask db init          # Initialize migrations
flask db migrate       # Create migration
flask db upgrade       # Apply migration
```

## 🚀 Deployment

For production deployment:
1. Set `Flask.debug = False`
2. Use proper password hashing
3. Set up environment variables for sensitive data
4. Use a production-grade database (PostgreSQL)
5. Deploy with gunicorn/waitress
6. Use a reverse proxy (nginx)

## 📄 License

This project is provided as-is for educational purposes.

## 👨‍💻 Support

For issues or questions, please check the code comments or create an issue.

---

**Happy Managing! 🍽️**
