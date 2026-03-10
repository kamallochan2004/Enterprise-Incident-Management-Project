# 🚀 Quick Start: Publish to GitHub

## Prerequisites
- Git installed: https://git-scm.com/download/win
- GitHub account: https://github.com

---

## 📝 Quick Commands (Copy & Paste)

### 1. Navigate to Project
```powershell
cd C:\Users\Administrator\Documents\Enterprise_incident_reporting_project
```

### 2. Configure Git (First Time Only)
```powershell
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 3. Initialize Repository
```powershell
git init
git add .
git commit -m "Initial commit: Enterprise Incident Management System"
```

### 4. Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `Enterprise-Incident-Management`
3. Description: `Full-stack incident management system with FastAPI, React, and MySQL`
4. Select: **Public**
5. Click: **Create repository**

### 5. Push to GitHub
```powershell
git remote add origin https://github.com/YOUR_USERNAME/Enterprise-Incident-Management.git
git branch -M main
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

---

## ⚠️ IMPORTANT: Before Publishing

### Update Your Database Password
The database.py file now uses environment variables. Before running locally:

1. Create a `.env` file in the root directory (already have `.env.example`):
```env
DATABASE_URL=mysql+aiomysql://root:sql%40123@localhost/incident_management
```

2. Or directly update `backend/app/database.py` line 10 with your actual password

---

## ✅ Verification

After pushing, verify:
- Visit: `https://github.com/YOUR_USERNAME/Enterprise-Incident-Management`
- Check files are uploaded
- Verify no sensitive data is visible (no actual passwords)

---

## 🔄 Making Future Updates

```powershell
git add .
git commit -m "Description of changes"
git push
```

---

## 📚 Need More Help?

See the complete guide: [GITHUB_PUBLISHING_GUIDE.md](GITHUB_PUBLISHING_GUIDE.md)

---

## 🎯 Quick Troubleshooting

**"git: command not found"**
→ Install Git: https://git-scm.com/download/win

**"Authentication failed"**
→ Use Personal Access Token instead of password
→ GitHub Settings → Developer settings → Personal access tokens

**"remote origin already exists"**
```powershell
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/Enterprise-Incident-Management.git
```

---

Good luck! 🚀
