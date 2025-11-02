# 🚀 How to Run Your Backend

## ✅ Easiest Way - Node.js Backend (Recommended)

### Step 1: Open Terminal/Command Prompt

### Step 2: Navigate to your backend folder
```bash
cd "C:\Users\Cynx\Desktop\Backend (1)\Backend"
```

### Step 3: Make sure MongoDB is running
```bash
# Check if MongoDB is running
net start MongoDB
```

### Step 4: Start the backend
```bash
npm start
```

**OR** double-click `start.bat` file

### ✅ That's it! 

You should see:
```
Backend started listening on port 3551
```

---

## 🐍 Alternative: Python Backend

### Step 1: Open Terminal

### Step 2: Navigate to folder
```bash
cd "C:\Users\Cynx\Desktop\Backend (1)\Backend"
```

### Step 3: Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 4: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Create .env file
Create a file named `.env`:
```
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=fortnite_backend
PORT=8000
SECRET_KEY=your-secret-key-change-this
```

### Step 6: Run
```bash
python app.py
```

---

## 🔍 Quick Checklist

- [ ] MongoDB is running
- [ ] Navigated to correct folder
- [ ] Installed dependencies (npm install or pip install)
- [ ] Started the backend (npm start or python app.py)
- [ ] No error messages appear
- [ ] See "Backend started listening" message

---

## ⚠️ Common Issues

### "Cannot find module"
**Solution:** Run `npm install`

### "Port already in use"
**Solution:** Close other running backends or change port in config

### "MongoDB connection failed"
**Solution:** Start MongoDB service: `net start MongoDB`

### "npm: command not found"
**Solution:** Install Node.js from nodejs.org

---

## 📍 Your Backend URLs

**Node.js Backend:**
- Server: http://localhost:3551
- Health: http://localhost:3551/health

**Python Backend:**
- Server: http://localhost:8000  
- Docs: http://localhost:8000/docs

---

## 🎮 Next Steps

Once backend is running:
1. Connect your Fortnite client
2. Use the API endpoints
3. Check logs for activity
4. Monitor database

---

For more details, see `QUICK_START.md`

