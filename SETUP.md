# SlotWise - Setup Instructions

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Installation Steps

### 1. Install Python Dependencies
Navigate to the backend directory and install required packages:
```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy the example environment file:
```bash
cd backend
cp .env.example .env
```

The `.env` file is already configured for SQLite (no database setup needed). The default configuration looks like:
```
DATABASE_URL=sqlite:///./slotwise.db
SECRET_KEY=supersecretkeychangethisinproduction123
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
APP_NAME=SlotWise
APP_VERSION=1.0.0
DEBUG=True
```

**Note:** For production, you should change the SECRET_KEY to a secure random string using:
```python
import secrets
print(secrets.token_hex(32))
```

### 3. Seed the Database with Parking Slots
Run the seed script to create initial parking slots:
```bash
cd backend
python seed_db.py
```

This will create 20 parking slots across 2 floors and 4 zones.

### 4. Start the Development Server
```bash
cd backend
uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`

## Access the Application

- **Home Page**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs (Swagger UI)
- **Health Check**: http://localhost:8000/health

## Testing the User Panel

1. **Register a new account**
   - Go to http://localhost:8000/register
   - Fill in your details and submit

2. **Login**
   - Go to http://localhost:8000/login
   - Enter your email and password

3. **Dashboard**
   - After login, you'll be redirected to the dashboard
   - Add your vehicle
   - View available parking slots
   - Book a slot
   - View your reservations

## Viewing SQL Queries

Since we enabled `echo=True` in the database configuration, you will see all SQL queries printed in your console as the application runs. This is helpful for learning how SQLAlchemy generates SQL from your Python code.

## Troubleshooting

### Database Connection Error
If you get a connection error:
- Verify the `.env` file exists in the backend directory
- Check that DATABASE_URL is correct

### Import Errors
If you get import errors:
- Make sure you're in the `backend` directory when running commands
- Ensure all dependencies are installed

### Port Already in Use
If port 8000 is already in use:
```bash
uvicorn app.main:app --reload --port 8001
```

## Switching to MySQL (Later)

When you're ready for production, you can switch to MySQL by:
1. Install MySQL and create a database: `CREATE DATABASE slotwise_db;`
2. Update `.env` with: `DATABASE_URL=mysql+pymysql://username:password@localhost:3306/slotwise_db`
3. No code changes needed - SQLAlchemy handles everything!

## Next Steps

After getting the User Panel working, we can:
1. Improve the UI/UX design
2. Add the Admin Panel option to the login page
3. Implement Admin Panel features
4. Add payment processing
5. Add entry/exit management
6. Add analytics and reports
