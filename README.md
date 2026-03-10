# 🎯 Enterprise Incident Management System

A **production-quality** full-stack incident management system built with **FastAPI**, **React**, and **MySQL**. This system provides a modern SaaS-style dashboard for managing IT incident tickets with role-based access control, real-time updates, and comprehensive analytics.

![Dashboard Preview](https://img.shields.io/badge/Status-Production%20Ready-green)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-blue)
![React](https://img.shields.io/badge/React-18.2.0-blue)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange)

---

## ✨ Features

### 🔐 Authentication & Authorization
- JWT-based authentication
- Role-based access control (Admin/User)
- Secure password hashing with bcrypt
- Automatic token refresh

### 📊 User Dashboard
- View personal tickets
- Create new incidents
- Edit and delete tickets
- Real-time status updates (auto-refresh every 5 seconds)
- Ticket statistics cards
- Modern, intuitive UI

### 🎛️ Admin Dashboard
- View and manage all tickets
- Advanced filtering (Priority, Status, Search)
- Assign tickets to staff members
- Update ticket status
- Analytics charts:
  - Tickets by Priority (Pie Chart)
  - Tickets by Status (Bar Chart)
  - Tickets Over Time (Line Chart)
- CSV report export for resolved tickets
- User management

### ⚡ Real-Time Features
- Live ticket updates every 5 seconds
- SLA monitoring with background alerts
- High-priority ticket notifications

### 🎨 Modern UI/UX
- Dark/Light mode toggle
- Smooth animations with Framer Motion
- Responsive design (Desktop, Tablet, Mobile)
- Toast notifications
- Loading states and skeleton loaders
- Empty state illustrations
- Gradient backgrounds
- Modern SaaS-style design

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM with async support
- **MySQL** - Database
- **JWT** - Authentication
- **Pydantic** - Data validation
- **Bcrypt** - Password hashing
- **Background Tasks** - SLA monitoring

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **TailwindCSS** - Styling
- **React Router** - Navigation
- **React Query** - Data fetching & caching
- **Axios** - HTTP client
- **Recharts** - Data visualization
- **Framer Motion** - Animations
- **Lucide Icons** - Icon library
- **Sonner** - Toast notifications

---

## 📋 Prerequisites

Before running this application, ensure you have:

- **Python 3.10+** installed
- **Node.js 18+** and **npm** installed
- **MySQL 8.0+** installed and running

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Enterprise_incident_reporting_project.git
cd Enterprise_incident_reporting_project
```

### 2️⃣ Database Setup

Create the MySQL database:

```sql
CREATE DATABASE incident_management;
```

Or using MySQL command line:

```bash
mysql -u root -p
CREATE DATABASE incident_management;
exit
```

### 3️⃣ Configure Environment

Copy the example environment file and update with your credentials:

```bash
cp .env.example .env
```

Edit `.env` and set your database credentials:

```env
DATABASE_URL=mysql+aiomysql://root:YOUR_PASSWORD@localhost/incident_management
SECRET_KEY=your-generated-secret-key
SQL_ECHO=false
ENABLE_SEED=true
ENABLE_SLA_MONITOR=false
```

**Important:** Update `backend/app/database.py` with your DATABASE_URL (remember to URL-encode special characters in passwords: `@` becomes `%40`).

### 4️⃣ Backend Setup

Navigate to the backend directory and install dependencies:

```bash
cd backend
pip install -r requirements.txt
```

### 5️⃣ Frontend Setup

Navigate to the frontend directory and install dependencies:

```bash
cd frontend
npm install
```

---

## ▶️ Running the Application

### Start Backend Server

From the `backend/app` directory:

```powershell
cd backend/app
uvicorn main:app --reload
```

The backend API will start at: **http://localhost:8000**

**On first startup**, the system will automatically:
- ✅ Create database tables
- ✅ Seed admin and user accounts
- ✅ Create 10 demo tickets
- ✅ Start SLA monitoring

### Start Frontend Server

From the `frontend` directory (in a new terminal):

```powershell
cd frontend
npm run dev
```

The frontend will start at: **http://localhost:5173**

---

## 🔑 Default Login Credentials

After enabling `ENABLE_SEED=true` and starting the backend, the following demo accounts will be created:

### Admin Account
- **Email:** `admin@company.com`
- **Password:** `admin123`
- **Access:** Full system management, all tickets, analytics, CSV export

### User Account
- **Email:** `user@company.com`
- **Password:** `user123`
- **Access:** Personal tickets only, create/edit/delete own tickets

**Note:** You can also create new accounts using the "Sign Up" feature on the login page

---

## 📁 Project Structure

```
Enterprise_incident_reporting_project/
│
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application entry point
│   │   ├── database.py          # Database connection & session
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── auth.py              # JWT authentication
│   │   ├── routes/
│   │   │   ├── tickets.py       # User ticket endpoints
│   │   │   └── admin.py         # Admin endpoints
│   │   └── utils/
│   │       ├── seed_data.py     # Database seeding
│   │       └── sla_monitor.py   # SLA background monitoring
│   ├── requirements.txt
│   └── README.md
│
└── frontend/
    ├── src/
    │   ├── pages/
    │   │   ├── Login.jsx        # Login page
    │   │   ├── UserDashboard.jsx   # User dashboard
    │   │   └── AdminDashboard.jsx  # Admin dashboard
    │   ├── components/
    │   │   ├── Sidebar.jsx      # Navigation sidebar
    │   │   └── StatsCard.jsx    # Statistics card component
    │   ├── services/
    │   │   └── api.js           # Axios API service
    │   ├── lib/
    │   │   └── utils.js         # Utility functions
    │   ├── App.jsx              # Main app component
    │   ├── main.jsx             # Entry point
    │   └── index.css            # Global styles
    ├── package.json
    ├── vite.config.js
    ├── tailwind.config.js
    └── README.md
```

---

## 🎯 Key Features Explained

### SLA Monitoring
The system monitors **High Priority** tickets automatically. If a high-priority ticket remains in "Open" status for more than **30 seconds**, an alert is printed to the console:

```
⚠️  ALERT: High Priority Ticket #5 has not been addressed!
   Title: Login page not loading
   Created: 2024-03-10 14:30:00
   Time elapsed: 35 seconds
```

### CSV Reporting
Admins can export all resolved tickets to a CSV file by clicking the **"Export CSV Report"** button. The file includes:
- Ticket ID
- Title
- Description
- Priority
- Status
- Created By
- Assigned To
- Created At
- Resolved At

### Live Updates
Both dashboards automatically refresh ticket data every **5 seconds** using React Query's `refetchInterval` feature, ensuring users always see the latest information.

---

## 🔗 API Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/register` - User registration

### User Endpoints
- `GET /tickets/my` - Get user's tickets
- `POST /tickets` - Create new ticket
- `PUT /tickets/{id}` - Update ticket
- `DELETE /tickets/{id}` - Delete ticket

### Admin Endpoints
- `GET /admin/tickets` - Get all tickets (with filters)
- `PUT /admin/tickets/{id}/status` - Update ticket status
- `PUT /admin/tickets/{id}/assign` - Assign ticket to user
- `DELETE /admin/tickets/{id}` - Delete any ticket
- `GET /admin/users` - Get all users
- `GET /admin/report` - Download CSV report

### Documentation
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 🎨 UI Screenshots

### Login Page
- Modern centered card layout
- Gradient background
- Quick login buttons for demo
- Dark mode support

### User Dashboard
- Welcome message with user name
- 4 statistics cards (Total, Open, In Progress, Resolved)
- Tickets table with inline actions
- Create/Edit modal with form validation
- Live updates every 5 seconds

### Admin Dashboard
- Global ticket management
- 3 interactive charts (Pie, Bar, Line)
- Advanced filters (Search, Priority, Status)
- Inline status updates
- Ticket assignment dropdown
- CSV export button

---

## 🌓 Dark Mode

The application includes a full dark mode implementation:
- Toggle in the sidebar
- Persists across sessions
- Smooth transitions
- All components support both themes

---

## 🔒 Security Features

- ✅ JWT token-based authentication
- ✅ Password hashing with bcrypt
- ✅ Role-based access control
- ✅ Protected API routes
- ✅ CORS configuration
- ✅ Input validation with Pydantic
- ✅ SQL injection prevention (SQLAlchemy ORM)

---

## 🐛 Troubleshooting

### Backend won't start
- Ensure MySQL is running
- Verify database credentials in `database.py`
- Check if port 8000 is available
- Install all requirements: `pip install -r requirements.txt`

### Frontend won't start
- Check if port 5173 is available
- Install dependencies: `npm install`
- Clear npm cache: `npm cache clean --force`

### Database connection error
- Verify MySQL is running: `mysql -u root -p`
- Check credentials match: `root:sql@123`
- Ensure database exists: `CREATE DATABASE incident_management;`

### CORS errors
- Ensure backend is running on port 8000
- C🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for detail

## 📝 License

This is a demo project for educational purposes.

---

## 👨‍💻 Author

Built with ❤️ as a production-quality demonstration of modern full-stack development.

---

## 🎉 Additional Notes

This system is production-ready and includes:
- ✅ Complete CRUD operations
- ✅ Authentication & authorization
- ✅ Real-time updates
- ✅ Background task processing
- ✅ Data visualization
- ✅ Export functionality
- ✅ Responsive design
- ✅ Error handling
- ✅ Loading states
- ✅ Form validation
- ✅ Seeded demo data

Perfect for use as a template for similar enterprise applications! 🚀
