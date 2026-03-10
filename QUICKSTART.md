# 🚀 Quick Start Guide - Enterprise Incident Management System

Follow these steps to get the system running on your local machine.

---

## ⚡ Prerequisites Check

Before starting, verify you have:

```powershell
# Check Python version (should be 3.10+)
python --version

# Check Node.js version (should be 18+)
node --version

# Check npm version
npm --version

# Check MySQL is running
mysql -u root -p
# Enter password: sql@123
# If successful, you'll see mysql> prompt. Type 'exit' to close.
```

---

## 📦 Step-by-Step Setup

### Step 1: Create MySQL Database

Open PowerShell and run:

```powershell
mysql -u root -p
```

Enter password: `sql@123`

Then create the database:

```sql
CREATE DATABASE incident_management;
SHOW DATABASES;
exit;
```

### Step 2: Install Backend Dependencies

```powershell
# Navigate to backend directory
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project\backend

# Install Python dependencies
pip install -r requirements.txt
```

**Expected output:** All packages installed successfully

### Step 3: Install Frontend Dependencies

Open a **NEW PowerShell terminal** (keep backend terminal open):

```powershell
# Navigate to frontend directory
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project\frontend

# Install npm dependencies
npm install
```

**Expected output:** Packages installed, node_modules folder created

---

## ▶️ Running the System

### Terminal 1: Start Backend

```powershell
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project\backend\app

uvicorn main:app --reload
```

**Expected output:**
```
🚀 Starting Enterprise Incident Management System...
✅ Database tables created
🌱 Seeding database...
✅ Database seeded successfully!
   - Created 5 users
   - Created 10 demo tickets

📧 Login credentials:
   Admin: admin@company.com / admin123
   User:  user@company.com / user123

🔍 SLA monitoring started
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

✅ **Backend is now running at http://localhost:8000**

### Terminal 2: Start Frontend

In a **NEW PowerShell terminal**:

```powershell
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project\frontend

npm run dev
```

**Expected output:**
```
  VITE v5.0.8  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

✅ **Frontend is now running at http://localhost:5173**

---

## 🎯 Accessing the Application

### Option 1: Admin Login

1. Open browser: http://localhost:5173
2. Click **"Admin Login"** quick button (or manually enter):
   - Email: `admin@company.com`
   - Password: `admin123`
3. You'll be redirected to Admin Dashboard

**You can now:**
- View all tickets from all users
- Filter by priority/status
- Search tickets
- Assign tickets to users
- Change ticket status
- View analytics charts
- Export CSV report

### Option 2: User Login

1. Open browser: http://localhost:5173
2. Click **"User Login"** quick button (or manually enter):
   - Email: `user@company.com`
   - Password: `user123`
3. You'll be redirected to User Dashboard

**You can now:**
- View your tickets
- Create new tickets
- Edit your tickets
- Delete your tickets
- See real-time status updates

---

## 🎨 Testing Features

### Test Dark Mode
1. Click the **Moon/Sun** icon in sidebar
2. Theme should switch instantly
3. Refresh page - theme persists

### Test Live Updates
1. Open two browser windows side by side
2. Login as Admin in one, User in the other
3. Create a ticket as User
4. Watch it appear in Admin dashboard within 5 seconds

### Test SLA Alerts
1. As Admin, create a new ticket with **High Priority**
2. Leave status as **Open**
3. Wait 30 seconds
4. Check backend terminal - you'll see alert:
```
⚠️  ALERT: High Priority Ticket #X has not been addressed!
```

### Test CSV Export
1. Login as Admin
2. Click **"Export CSV Report"** button
3. A file `resolved_tickets_report.csv` will download
4. Open it to see all resolved tickets

### Test Ticket Management
1. Login as User
2. Click **"Create Ticket"**
3. Fill form:
   - Title: "Test Issue"
   - Description: "This is a test ticket"
   - Priority: "High"
4. Click **"Create Ticket"**
5. Ticket appears in table instantly
6. Click **Edit** icon, modify title, save
7. Click **Delete** icon, confirm deletion

### Test Admin Features
1. Login as Admin
2. See all tickets in table
3. Change ticket status using dropdown
4. Assign ticket to a user using dropdown
5. Use filters:
   - Search: "login"
   - Priority: "High"
   - Status: "Open"
6. View charts updating in real-time

---

## 🛑 Stopping the Application

### Stop Backend
In backend terminal, press: `CTRL + C`

### Stop Frontend
In frontend terminal, press: `CTRL + C`

---

## 🔄 Restarting the System

Simply run the start commands again:

**Terminal 1:**
```powershell
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project\backend\app
uvicorn main:app --reload
```

**Terminal 2:**
```powershell
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project\frontend
npm run dev
```

**Note:** Database is persistent - your data will still be there!

---

## 🐛 Common Issues & Solutions

### Issue: "Database already seeded" message
**Solution:** This is normal! Data persists between restarts. If you want fresh data:
```sql
mysql -u root -p
DROP DATABASE incident_management;
CREATE DATABASE incident_management;
exit;
```
Then restart backend.

### Issue: Port 8000 already in use
**Solution:** 
```powershell
# Find and kill the process
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

### Issue: Port 5173 already in use
**Solution:**
```powershell
# Find and kill the process
netstat -ano | findstr :5173
taskkill /PID <PID_NUMBER> /F
```

### Issue: MySQL connection error
**Solution:** 
- Ensure MySQL service is running
- Verify credentials in `backend/app/database.py`
- Check database exists: `SHOW DATABASES;`

### Issue: npm install fails
**Solution:**
```powershell
npm cache clean --force
npm install
```

### Issue: Module not found errors
**Solution:**
```powershell
# Backend
cd backend
pip install -r requirements.txt --force-reinstall

# Frontend
cd frontend
rm -r node_modules
npm install
```

---

## 📊 API Documentation

Once backend is running, visit:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

Here you can test all API endpoints interactively!

---

## 🎓 Learning the System

### For Developers

1. **Backend Code:** Start with `backend/app/main.py`
2. **Frontend Code:** Start with `frontend/src/App.jsx`
3. **Database Models:** Check `backend/app/models.py`
4. **API Service:** Review `frontend/src/services/api.js`

### Project Highlights

- ✅ Async/await FastAPI with SQLAlchemy
- ✅ JWT authentication with role-based access
- ✅ React Query for data fetching & caching
- ✅ TailwindCSS for modern styling
- ✅ Framer Motion for smooth animations
- ✅ Recharts for data visualization
- ✅ Background tasks for SLA monitoring
- ✅ CSV export functionality

---

## 🎉 You're All Set!

The system is now fully operational. Explore the features, test the functionality, and enjoy the modern UI!

For detailed documentation, see the main [README.md](../README.md)

---

**Need Help?** Check the troubleshooting section or review the console logs for error details.
