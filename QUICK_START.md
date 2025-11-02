# Quick Start Guide - Run Your Backend

## 🚀 Option 1: Node.js Backend (Current)

### Prerequisites
- Node.js 16+ installed
- MongoDB running
- All packages installed

### Quick Start

#### 1. Check Node.js is installed
```bash
node --version
npm --version
```

#### 2. Install dependencies (if not done)
```bash
npm install
```

#### 3. Start MongoDB
```bash
# Windows
net start MongoDB

# Linux/Mac
sudo systemctl start mongod
# or
sudo service mongodb start
```

#### 4. Start the backend
```bash
# Option A: Using npm script
npm start

# Option B: Using the batch file (Windows)
start.bat

# Option C: Direct node command
node index.js
```

The backend will start on port **3551** (default config)

### Test it works
Visit: `http://localhost:3551` or check the console for startup messages.

---

## 🐍 Option 2: Python FastAPI Backend (New)

### Prerequisites
- Python 3.9+ installed
- MongoDB running
- pip installed

### Quick Start

#### 1. Check Python is installed
```bash
python --version
pip --version
```

#### 2. Create virtual environment (recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

#### 3. Install dependencies
```bash
pip install -r requirements.txt
```

#### 4. Create .env file
Create a file named `.env` in the root directory:
```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=fortnite_backend
PORT=8000
SECRET_KEY=your-secret-key-change-this
```

#### 5. Start the server
```bash
python app.py
```

The server will start on port **8000**

### Test it works
Visit: `http://localhost:8000/docs` to see the automatic API documentation

---

## 📋 Which Backend to Use?

### Use Node.js Backend If:
- ✅ You already have it set up
- ✅ You want the proven, stable version
- ✅ You need all existing features working
- ✅ You prefer JavaScript/Node.js

### Use Python Backend If:
- ✅ You want modern async performance
- ✅ You prefer Python
- ✅ You want automatic API documentation
- ✅ You like FastAPI's features

---

## 🔧 Troubleshooting

### MongoDB Not Running
```bash
# Check if MongoDB is running
# Windows:
sc query MongoDB

# Linux/Mac:
sudo systemctl status mongod

# Start MongoDB
sudo systemctl start mongod
```

### Port Already in Use

**Node.js:** Change port in `Config/config.json`:
```json
{
  "port": 3551  // Change this to another port
}
```

**Python:** Change in `.env` or command:
```bash
PORT=8001 python app.py
```

### Module Not Found Errors

**Node.js:**
```bash
npm install
```

**Python:**
```bash
pip install -r requirements.txt
```

---

## 🎮 Testing the Backend

### Node.js Backend
```bash
# Health check
curl http://localhost:3551/health

# Test login endpoint
curl -X POST http://localhost:3551/account/api/oauth/token \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test"}'
```

### Python Backend
```bash
# Visit Swagger UI
http://localhost:8000/docs

# Test health endpoint
curl http://localhost:8000/health
```

---

## 📊 Both Backends Running?

You can run BOTH at the same time on different ports!

```bash
# Terminal 1 - Node.js backend
node index.js        # Runs on port 3551

# Terminal 2 - Python backend  
python app.py        # Runs on port 8000
```

Both will connect to the same MongoDB database.

---

## 🎯 Quick Commands

### Start Both Backends
```bash
# Windows PowerShell
Start-Process node -ArgumentList "index.js"
Start-Process python -ArgumentList "app.py"

# Mac/Linux
node index.js &
python app.py &
```

### Stop Backends
```bash
# Windows - Find process and kill
taskkill /F /IM node.exe
taskkill /F /IM python.exe

# Mac/Linux
pkill -f node
pkill -f python
```

---

## ✅ Verification Checklist

- [ ] MongoDB is running
- [ ] Dependencies installed
- [ ] Backend starts without errors
- [ ] Can access health/status endpoint
- [ ] Console shows "Backend started listening on port X"
- [ ] No error messages in console

---

## 🆘 Still Having Issues?

### Check Logs
- Node.js: Check console output for errors
- Python: Check console output for errors

### Common Issues
1. **Port in use**: Change port number
2. **MongoDB not running**: Start MongoDB service
3. **Missing dependencies**: Run `npm install` or `pip install -r requirements.txt`
4. **Database connection error**: Check MongoDB URI in config

---

## 📞 Getting Help

Check the files:
- `NEW_FEATURES.md` - Feature documentation
- `PYTHON_BACKEND_README.md` - Python setup
- `SETUP_PYTHON.md` - Python guide
- `CHANGELOG.md` - What's been added

