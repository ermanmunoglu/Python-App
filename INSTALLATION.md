# Installation & Setup Guide

Complete step-by-step guide to get the Web Search Engine running on your system.

---

## ⚡ Quick Start (5 minutes)

### Requirements
- Docker and Docker Compose installed
- 2GB free disk space
- 512MB RAM available

### Steps

```bash
# 1. Clone repository
git clone https://github.com/yourusername/web-search-engine.git
cd web-search-engine

# 2. Start with Docker Compose
docker-compose up

# 3. Open in browser
# Frontend: http://localhost
# API Docs: http://localhost:8000/api/docs
```

Done! 🎉

---

## 📋 Full Installation Guide

### Prerequisites

#### Option A: Docker Installation
- **Windows:** https://www.docker.com/products/docker-desktop
- **Mac:** https://www.docker.com/products/docker-desktop
- **Linux:** `sudo apt-get install docker.io docker-compose`

#### Option B: Local Python Installation
- **Python 3.11+:** https://www.python.org/downloads/
- **Pip:** Comes with Python
- **Git:** https://git-scm.com

---

## 🐳 Docker Installation (Recommended)

### Step 1: Install Docker

**Windows/Mac:**
1. Download Docker Desktop from docker.com
2. Run installer
3. Restart your computer

**Linux:**
```bash
sudo apt-get update
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
# Log out and back in
```

### Step 2: Clone Repository

```bash
git clone https://github.com/yourusername/web-search-engine.git
cd web-search-engine
```

### Step 3: Build and Run

```bash
# Build image (first time only)
docker-compose build

# Start containers
docker-compose up

# View logs
docker-compose logs -f

# Stop containers
docker-compose down
```

### Step 4: Access Application

- **Frontend:** http://localhost
- **API:** http://localhost:8000
- **Swagger Docs:** http://localhost:8000/api/docs
- **ReDoc:** http://localhost:8000/api/redoc

### Verify Installation

```bash
# Check if containers are running
docker-compose ps

# Test health endpoint
curl http://localhost:8000/api/health
```

---

## 🐍 Local Python Installation

### Step 1: Install Python 3.11

**Windows:**
```bash
# Download installer from python.org
# Run installer (check "Add Python to PATH")
python --version
```

**Mac:**
```bash
# Using Homebrew (recommended)
brew install python@3.11
python3.11 --version
```

**Linux:**
```bash
sudo apt-get install python3.11 python3.11-venv
python3.11 --version
```

### Step 2: Clone Repository

```bash
git clone https://github.com/yourusername/web-search-engine.git
cd web-search-engine
```

### Step 3: Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run FastAPI server
python -m uvicorn main:app --reload
```

Server runs at: http://localhost:8000

### Step 4: Frontend Setup

Open in new terminal:

```bash
# Navigate to project root
cd ..

# Start simple HTTP server
cd frontend
python -m http.server 8080

# Or use Python 3 directly
python3 -m http.server
```

Frontend runs at: http://localhost:8000 or http://localhost:8080

### Step 5: Access Application

- **Frontend:** http://localhost:8000 (or 8080)
- **API:** http://localhost:8000/api
- **Swagger Docs:** http://localhost:8000/api/docs

---

## 🔧 Configuration

### Backend Configuration

Create `backend/.env`:

```env
# Server
LOG_LEVEL=INFO
HOST=0.0.0.0
PORT=8000
WORKERS=1

# API
MAX_RESULTS=50
TIMEOUT=30

# CORS
CORS_ORIGINS=["http://localhost", "http://localhost:8000", "http://localhost:8080"]
```

### Frontend Configuration

Update `frontend/script.js`:

```javascript
const API_BASE_URL = 'http://localhost:8000/api';  // Change if needed
const MAX_RESULTS = 10;
```

---

## 🚀 Advanced Setup

### Kubernetes Deployment

```bash
# Install kubectl
# https://kubernetes.io/docs/tasks/tools/

# Create namespace
kubectl create namespace web-search

# Deploy to Kubernetes
kubectl apply -f k8s/deployment.yaml -n web-search
```

### Custom Domain (Production)

1. Point domain to server IP
2. Install SSL certificate (Let's Encrypt)
3. Update Nginx configuration
4. Restart containers

---

## 🐛 Troubleshooting

### Docker Issues

**Port already in use:**
```bash
# Change port in docker-compose.yml
# Or kill existing container
docker container ls
docker container stop <container-id>
```

**Image build fails:**
```bash
# Clear Docker cache
docker system prune -a

# Rebuild
docker-compose build --no-cache
```

**Cannot connect to Docker daemon:**
```bash
# Restart Docker service
sudo systemctl restart docker
# Or restart Docker Desktop app
```

### Python Issues

**ModuleNotFoundError:**
```bash
# Reinstall packages
pip install -r backend/requirements.txt --force-reinstall

# Verify installation
pip list
```

**Port already in use:**
```bash
# On Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# On Mac/Linux
lsof -i :8000
kill -9 <PID>
```

**Virtual environment not activating:**
```bash
# Recreate virtual environment
rm -rf venv
python -m venv venv
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate     # Windows
```

### Network Issues

**Frontend can't reach API:**
1. Check if backend is running
2. Check CORS settings in `backend/main.py`
3. Verify API URL in `frontend/script.js`
4. Check firewall rules

**Slow searches:**
- This is normal; DuckDuckGo API can be slow
- Check internet connection
- Verify DuckDuckGo is accessible

---

## 📊 Performance Optimization

### Backend Optimization

```python
# Add to backend/main.py
uvicorn_config = {
    "workers": 4,           # Increase workers
    "loop": "uvloop",       # Faster event loop
    "http": "httptools"     # Faster HTTP parser
}
```

### Frontend Optimization

```javascript
// Add to frontend/script.js
// Debounce search
function debounce(func, wait) {
    let timeout;
    return function (...args) {
        clearTimeout(timeout);
        timeout = setTimeout(() => func(...args), wait);
    };
}
```

### Nginx Optimization

Update `nginx.conf`:
```nginx
gzip_level 6;           # Compression level
gzip_min_length 1000;   # Minimum size to compress
client_max_body_size 20M;  # Max upload size
```

---

## 🔐 Security Setup

### Enable HTTPS

```bash
# Generate self-signed certificate (development)
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365

# Update docker-compose.yml to mount certificates
```

### Update CORS Settings

```python
# In backend/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Specify domain
    allow_methods=["POST", "GET"],
    allow_headers=["Content-Type"],
)
```

### Environment Variables

```bash
# Create .env file
API_KEY=your_secure_key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
```

---

## 📈 Scaling

### Horizontal Scaling

```bash
# Run multiple FastAPI instances
docker-compose up --scale web-search-api=3

# Or use Kubernetes
kubectl scale deployment web-search-api --replicas=3
```

### Vertical Scaling

Increase resources in `docker-compose.yml`:

```yaml
services:
  web-search-api:
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
        reservations:
          cpus: '1'
          memory: 1G
```

---

## 🧪 Testing

### API Testing

```bash
# Test health endpoint
curl http://localhost:8000/api/health

# Test search endpoint
curl -X POST http://localhost:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "python", "max_results": 5}'
```

### Frontend Testing

```bash
# Check Console errors
# Open browser DevTools (F12)
# Check Network tab
# Check Console tab for errors
```

### Load Testing

```bash
# Install locust
pip install locust

# Run load test
locust -f locustfile.py
```

---

## 📚 Additional Resources

- [README.md](README.md) - Project overview
- [API.md](API.md) - API documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) - System architecture
- [DEPENDENCIES.md](DEPENDENCIES.md) - Dependency details
- [TECHNOLOGIES.md](TECHNOLOGIES.md) - Technology stack

---

## 🆘 Getting Help

1. Check documentation above
2. Review [TROUBLESHOOTING](#-troubleshooting) section
3. Check error messages carefully
4. Search GitHub issues
5. Create new issue with:
   - Error message
   - Steps to reproduce
   - System information
   - Log output

---

## ✅ Verification Checklist

After installation, verify:

- [ ] Docker Compose running successfully
- [ ] Backend accessible at http://localhost:8000
- [ ] Frontend loads at http://localhost
- [ ] Search endpoint responds correctly
- [ ] Results display properly
- [ ] Dark mode toggle works
- [ ] Refresh button clears results
- [ ] No console errors
- [ ] API documentation at /api/docs

---

## 🎓 Next Steps

1. **Customize:** Modify colors, add features
2. **Deploy:** Push to production server
3. **Scale:** Add multiple instances
4. **Monitor:** Add logging and metrics
5. **Extend:** Add more search providers

---

**Document Version:** 1.0.0  
**Last Updated:** 2024-01-20  
**Installation Difficulty:** Easy ⭐☆☆☆☆
