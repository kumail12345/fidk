# Python Backend Setup Guide

## Quick Start

```bash
# 1. Install Python 3.9+
python --version

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create .env file with MongoDB settings

# 6. Run the server
python app.py
```

## Environment Variables

Create a `.env` file:

```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=fortnite_backend
PORT=8000
SECRET_KEY=your-secret-key-here
```

## MongoDB Setup

### Local MongoDB
```bash
# Install MongoDB
# Ubuntu:
sudo apt install mongodb

# Mac:
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB
sudo systemctl start mongod
```

### MongoDB Atlas (Cloud)
1. Go to https://cloud.mongodb.com
2. Create free cluster
3. Get connection string
4. Update `MONGODB_URI` in .env

## Running

### Development Mode
```bash
python app.py
```

### Production Mode
```bash
gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker
```

### With Docker
```bash
docker-compose up
```

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Testing

```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run tests
pytest

# With coverage
pytest --cov=.
```

## Troubleshooting

### MongoDB Connection Error
```bash
# Check if MongoDB is running
sudo systemctl status mongod

# Restart MongoDB
sudo systemctl restart mongod
```

### Port Already in Use
```bash
# Change port in .env or command
PORT=8001 python app.py
```

### Import Errors
```bash
# Make sure you're in the right directory
cd /path/to/Backend

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

