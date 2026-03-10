# 🎯 COMPLETE SETUP GUIDE - Enterprise Incident Management System

This guide will help you get the system running in the easiest way possible.

---

## 🚀 OPTION 1: Automated Installation (RECOMMENDED)

### Step 1: Run Installation Script

Open PowerShell in the project directory and run:

```powershell
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project
.\install.ps1
```

This script will:
- ✅ Check if Python, Node.js, and npm are installed
- ✅ Create the MySQL database
- ✅ Install all backend dependencies
- ✅ Install all frontend dependencies

### Step 2: Start Backend

**Option A - Using script:**
```powershell
cd backend
.\start-backend.ps1
```

**Option B - Manual:**
```powershell
cd backend\app
uvicorn main:app --reload
```

### Step 3: Start Frontend (New Terminal)

**Option A - Using script:**
```powershell
cd frontend
.\start-frontend.ps1
```

**Option B - Manual:**
```powershell
cd frontend
npm run dev
```

### Step 4: Open Browser

Navigate to: **http://localhost:5173**

---

## 🛠️ OPTION 2: Manual Installation

### Prerequisites

1. **MySQL Database**
```sql
CREATE DATABASE incident_management;
```

2. **Backend Dependencies**
```powershell
cd backend
pip install -r requirements.txt
```

3. **Frontend Dependencies**
```powershell
cd frontend
npm install
```

### Run the System

**Terminal 1 - Backend:**
```powershell
cd backend\app
uvicorn main:app --reload
```

**Terminal 2 - Frontend:**
```powershell
cd frontend
npm run dev
```

---

## 🔐 Login & Test

### Quick Login Buttons

The login page has **Quick Login** buttons:
- Click **"Admin Login"** → Logs in as admin@company.com
- Click **"User Login"** → Logs in as user@company.com

### Manual Login

**Admin:**
- Email: `admin@company.com`
- Password: `admin123`

**User:**
- Email: `user@company.com`
- Password: `user123`

---

## 🎨 What to Test

### As User (user@company.com)

1. ✅ View your ticket dashboard
2. ✅ Click "Create Ticket" button
3. ✅ Fill in ticket details and submit
4. ✅ See the new ticket appear instantly
5. ✅ Click edit icon to modify a ticket
6. ✅ Click delete icon to remove a ticket
7. ✅ Toggle dark/light mode
8. ✅ Watch stats update automatically

### As Admin (admin@company.com)

1. ✅ View all tickets from all users
2. ✅ See 3 interactive charts (Pie, Bar, Line)
3. ✅ Use search to find tickets by title
4. ✅ Filter by priority (High/Medium/Low)
5. ✅ Filter by status (Open/In Progress/Resolved)
6. ✅ Change ticket status using dropdown
7. ✅ Assign tickets to users
8. ✅ Click "Export CSV Report" to download data
9. ✅ Toggle dark/light mode
10. ✅ Delete tickets

---

## 🔔 SLA Monitoring Test

1. Login as Admin
2. Create or view a **High Priority** ticket
3. Ensure status is **Open**
4. Wait 30 seconds
5. Check the **backend terminal** - you'll see:

```
⚠️  ALERT: High Priority Ticket #X has not been addressed!
   Title: [Ticket Title]
   Created: [Timestamp]
   Time elapsed: 35 seconds
```

This demonstrates the background SLA monitoring system!

---

## 📊 Testing Live Updates

1. Open **two browser windows** side by side
2. Login as **Admin** in window 1
3. Login as **User** in window 2
4. As User: Create a new ticket
5. Watch it appear in Admin dashboard within **5 seconds**!

This demonstrates real-time polling.

---

## 📈 Testing Charts

As Admin, the dashboard shows:

1. **Pie Chart** - Distribution of tickets by priority
2. **Bar Chart** - Count of tickets by status
3. **Line Chart** - Tickets created over the last 7 days

These charts update automatically as you modify tickets!

---

## 💾 Testing CSV Export

1. Login as Admin
2. Click **"Export CSV Report"** button (top right)
3. A file `resolved_tickets_report.csv` will download
4. Open it in Excel or any text editor
5. See all resolved tickets with full details

---

## 🎨 Testing Dark Mode

1. Click the **Moon/Sun** icon in the sidebar
2. Theme switches instantly
3. Refresh the page
4. Theme persists (saved in local storage)

---

## 🗂️ Project Files Overview

### Backend Files
- `main.py` - FastAPI app, authentication routes, startup logic
- `database.py` - MySQL async connection
- `models.py` - User & Ticket database models
- `schemas.py` - Pydantic validation schemas
- `auth.py` - JWT tokens, password hashing, RBAC
- `routes/tickets.py` - User ticket CRUD endpoints
- `routes/admin.py` - Admin management endpoints
- `utils/seed_data.py` - Auto-seed database on startup
- `utils/sla_monitor.py` - Background SLA monitoring

### Frontend Files
- `pages/Login.jsx` - Login page with gradient design
- `pages/UserDashboard.jsx` - User ticket management
- `pages/AdminDashboard.jsx` - Admin control panel with charts
- `components/Sidebar.jsx` - Navigation + dark mode toggle
- `components/StatsCard.jsx` - Animated statistic cards
- `services/api.js` - Axios API client with interceptors
- `lib/utils.js` - Utility functions (colors, dates)
- `App.jsx` - Routes and protected route logic
- `main.jsx` - React entry point with providers

---

## 🐛 Troubleshooting

### Backend won't start

**Issue:** `ModuleNotFoundError`
```powershell
cd backend
pip install -r requirements.txt --force-reinstall
```

**Issue:** Database connection error
```powershell
# Verify MySQL is running
mysql -u root -p
# Enter password: sql@123

# Check database exists
SHOW DATABASES;
# Should see 'incident_management'

# If not, create it:
CREATE DATABASE incident_management;
exit;
```

**Issue:** Port 8000 in use
```powershell
# Find process
netstat -ano | findstr :8000
# Kill it
taskkill /PID <PID_NUMBER> /F
```

### Frontend won't start

**Issue:** Dependencies not installed
```powershell
cd frontend
rm -r node_modules
npm install
```

**Issue:** Port 5173 in use
```powershell
# Find process
netstat -ano | findstr :5173
# Kill it
taskkill /PID <PID_NUMBER> /F
```

### Can't see tickets / Features not working

1. Make sure **both** backend and frontend are running
2. Check backend console for errors
3. Open browser console (F12) for frontend errors
4. Verify you're logged in (check if token exists in localStorage)

---

## 📚 Additional Resources

- **Full Documentation:** See `README.md`
- **Quick Start Guide:** See `QUICKSTART.md`
- **Project Summary:** See `PROJECT_SUMMARY.md`
- **API Docs:** http://localhost:8000/docs (when backend is running)

---

## 🎉 Success Checklist

After setup, you should be able to:

- ✅ Login as both User and Admin
- ✅ Create, edit, and delete tickets
- ✅ See real-time updates
- ✅ View interactive charts (Admin)
- ✅ Export CSV reports (Admin)
- ✅ Toggle dark/light mode
- ✅ See SLA alerts in console
- ✅ Use search and filters (Admin)
- ✅ Assign tickets to users (Admin)

---

## 💡 Pro Tips

1. **Keep both terminals open** while developing
2. **Use Swagger UI** (http://localhost:8000/docs) to test API directly
3. **Check browser console** (F12) for frontend debugging
4. **Check terminal output** for backend debugging
5. **Use Quick Login buttons** for faster testing
6. **Try responsive design** by resizing browser window

---

## 🚀 You're All Set!

The system is fully functional and ready for exploration!

**Enjoy your production-quality Enterprise Incident Management System!** 🎯

---

**Need more help?** 
- Check the detailed documentation in `README.md`
- Review code comments in source files
- Test API endpoints in Swagger UI
