# Web Search Engine

🔍 A **free, open-source web search application** with a FastAPI backend, modern HTML/CSS/JavaScript frontend, and Docker containerization. No data storage, no AI tools, completely transparent and documented.

## 📋 Features

- ✅ **No Data Storage** - All searches are real-time; results are cleared on refresh
- ✅ **Open Source** - 100% free and transparent code
- ✅ **FastAPI Backend** - Modern, fast Python API with Swagger documentation
- ✅ **Beautiful Frontend** - Responsive HTML/CSS/JavaScript interface
- ✅ **Docker Ready** - Complete Docker and Docker Compose setup
- ✅ **Dark Mode** - Built-in dark/light theme toggle
- ✅ **RESTful API** - Well-documented API endpoints with Swagger/OpenAPI
- ✅ **No AI Tools** - Pure data retrieval using open-source search
- ✅ **DuckDuckGo Powered** - Privacy-focused search results

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose (recommended)
- OR Python 3.11+

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/web-search-engine.git
cd web-search-engine

# Start the application
docker-compose up

# Access the application
# Frontend: http://localhost
# API: http://localhost:8000
# Swagger Docs: http://localhost:8000/api/docs
```

### Option 2: Local Development

```bash
# Backend setup
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload

# Frontend
# Open frontend/index.html in your browser
# Or use a simple HTTP server: python -m http.server --directory frontend
```

## 📁 Project Structure

```
web-search-engine/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt      # Python dependencies
│   └── __init__.py
├── frontend/
│   ├── index.html           # Main HTML file
│   ├── styles.css           # Styling
│   └── script.js            # JavaScript functionality
├── Dockerfile               # Docker image definition
├── docker-compose.yml       # Docker Compose configuration
├── nginx.conf              # Nginx reverse proxy config
├── .gitignore              # Git ignore rules
├── README.md               # This file
├── API.md                  # API documentation
├── ARCHITECTURE.md         # Architecture documentation
└── DEPENDENCIES.md         # Dependencies documentation
```

## 🔧 API Documentation

### Base URL
- Local: `http://localhost:8000/api`
- Production: `https://yourdomain.com/api`

### Endpoints

#### 1. Health Check
```
GET /api/health
```
Returns API status and health information.

**Response:**
```json
{
  "status": "healthy",
  "message": "Web Search API is running"
}
```

#### 2. Web Search
```
POST /api/search
```
Performs a web search and returns results.

**Request Body:**
```json
{
  "query": "python programming",
  "max_results": 10
}
```

**Response:**
```json
{
  "query": "python programming",
  "results": [
    {
      "title": "Welcome to Python.org",
      "url": "https://www.python.org",
      "snippet": "The official home of the Python Programming Language...",
      "domain": "python.org"
    }
  ],
  "count": 10,
  "timestamp": "2024-01-20T10:30:00.000000"
}
```

**Query Parameters:**
- `query` (required): Search query string (max 500 chars)
- `max_results` (optional): Number of results to return (1-50, default: 10)

**Error Responses:**
- `400`: Invalid request (empty query, too long, invalid max_results)
- `500`: Search failed (API error)

### Interactive Swagger Documentation
Visit `http://localhost:8000/api/docs` for interactive API documentation and testing.

## 🎨 Frontend Features

### User Interface
- **Search Bar** - Clean, Google-like search input
- **Search Button** - Perform searches
- **Refresh Button** - Clear all results and start fresh
- **Dark Mode Toggle** - Switch between light and dark themes
- **Clickable Results** - Click any result to open in new tab
- **Responsive Design** - Works on desktop, tablet, and mobile

### No Data Storage
- Results are displayed only during the current session
- Clicking "Refresh" clears all results immediately
- Page refresh automatically clears all data
- All searches are one-time, real-time queries

## 🏗️ Architecture

### Backend Architecture
```
FastAPI App
├── CORS Middleware (allows frontend communication)
├── Routes
│   ├── GET /api/health
│   ├── POST /api/search
│   └── GET /api/
└── DuckDuckGo Integration
    └── Real-time search results
```

### Frontend Architecture
```
Browser
├── HTML (index.html)
├── CSS (styles.css)
│   ├── Light theme variables
│   └── Dark theme variables
└── JavaScript (script.js)
    ├── API calls to backend
    ├── DOM manipulation
    ├── Event handling
    └── Local storage (dark mode preference only)
```

### Deployment Stack
```
Nginx (Port 80)
    └── Reverse Proxy
        ├── Frontend (Static files)
        └── FastAPI (Port 8000)
```

## 📦 Dependencies

### Backend
- **FastAPI** (0.104.1) - Modern web framework for building APIs
- **Uvicorn** (0.24.0) - ASGI web server
- **ddgs** (4.0.0) - DuckDuckGo search API wrapper
- **Pydantic** (2.5.0) - Data validation using Python type hints
- **python-multipart** (0.0.6) - Multipart form data support

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling and animations
- **Vanilla JavaScript** - No frameworks, pure JS
- **Local Storage** - For dark mode preference persistence

### Deployment
- **Docker** - Container platform
- **Nginx** - Reverse proxy and static server
- **Docker Compose** - Multi-container orchestration

## 🔒 Security & Privacy

- ✅ **No User Data Storage** - We don't store any search queries or results
- ✅ **No Tracking** - No analytics, no user tracking
- ✅ **CORS Enabled** - Properly configured cross-origin requests
- ✅ **HTML Escaping** - Protection against XSS attacks
- ✅ **Input Validation** - Query length and content validation
- ✅ **Error Handling** - Secure error messages without exposing internals

## 🐳 Docker Commands

### Build Image
```bash
docker build -t web-search-engine:latest .
```

### Run Container
```bash
docker run -p 8000:8000 -p 80:80 web-search-engine:latest
```

### Docker Compose
```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 🔄 Data Flow

1. **User enters search query** in the frontend
2. **Frontend sends POST request** to `/api/search`
3. **Backend validates** the query
4. **DuckDuckGo API** is called for real-time results
5. **Results are formatted** by the backend
6. **Frontend receives JSON response**
7. **Results are displayed** on the page
8. **User can refresh** to clear results

**Important**: No data is stored at any point. Each search is independent.

## 📝 Environment Variables

### Optional Configuration
Create a `.env` file (not stored in git):

```env
# Backend
LOG_LEVEL=INFO
API_WORKERS=4

# Frontend
API_BASE_URL=http://localhost:8000/api
```

## 🚨 Troubleshooting

### Port Already in Use
```bash
# Change port in docker-compose.yml or use:
docker-compose up -p 8001:8000
```

### Frontend Can't Connect to API
- Check CORS settings in `backend/main.py`
- Ensure backend is running
- Check API_BASE_URL in `frontend/script.js`

### Slow Searches
- This is normal; DuckDuckGo can take 2-5 seconds
- Check your internet connection

### Docker Issues
```bash
# Rebuild without cache
docker-compose build --no-cache

# Remove old containers
docker-compose down -v
```

## 📚 Additional Documentation

- [API Documentation](./API.md) - Detailed API reference
- [Architecture](./ARCHITECTURE.md) - System design and components
- [Dependencies](./DEPENDENCIES.md) - Detailed dependency information
- [Technologies](./TECHNOLOGIES.md) - Tech stack overview

## 🤝 Contributing

This is an open-source project. Feel free to:
- Report issues
- Suggest improvements
- Submit pull requests
- Fork and modify

## 📄 License

This project is open-source and available under the MIT License.

## 🙏 Acknowledgments

- **DuckDuckGo** - For providing the search API
- **FastAPI** - For the amazing web framework
- **Docker** - For containerization platform
- **Open Source Community** - For all the amazing tools

## 📞 Support

For issues, questions, or suggestions:
1. Check existing GitHub issues
2. Create a new issue with details
3. Include error messages and reproduction steps

## 🔄 Version History

### v1.0.0 (Initial Release)
- ✅ FastAPI backend with search functionality
- ✅ Beautiful responsive frontend
- ✅ Docker and Docker Compose setup
- ✅ Swagger API documentation
- ✅ Dark mode support
- ✅ No data storage

---

**Made with ❤️ for the open-source community**

Last Updated: 2024-01-20
