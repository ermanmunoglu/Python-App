# Architecture Documentation

## System Overview

The Web Search Engine is a full-stack web application with three layers:

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend Layer                           │
│           (HTML/CSS/JavaScript - Port 80)                  │
└─────────────────────────────────────────────────────────────┘
                              ↕
                         (HTTP/REST)
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                    API Layer (Nginx)                        │
│         Reverse Proxy & Load Balancer                       │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                   Backend Layer                             │
│              (FastAPI - Python 3.11)                        │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                 External Services                           │
│            (DuckDuckGo Search API)                          │
└─────────────────────────────────────────────────────────────┘
```

---

## Component Architecture

### 1. Frontend Layer

**Technology Stack:**
- HTML5
- CSS3
- Vanilla JavaScript (no frameworks)

**Responsibilities:**
- User interface rendering
- Search form handling
- Result display and formatting
- Dark mode toggle
- Local storage management

**Key Files:**
- `frontend/index.html` - Main page
- `frontend/styles.css` - Styling & themes
- `frontend/script.js` - Business logic & API calls

**No Data Storage:**
- All state is in-memory (JavaScript variables)
- Only dark mode preference stored in localStorage
- Page refresh clears all data
- No cookies or server-side storage

---

### 2. Backend Layer (FastAPI)

**Technology Stack:**
- FastAPI 0.104.1
- Uvicorn 0.24.0
- Python 3.11

**Architecture Pattern:**
- REST API
- ASGI web server
- Middleware-based architecture

**Key Components:**

```python
FastAPI Application
├── CORS Middleware
│   └── Allows cross-origin requests from frontend
├── Request Validation (Pydantic)
│   ├── SearchRequest model
│   └── SearchResponse model
├── Route Handlers
│   ├── /api/health - Health check
│   ├── /api/search - Main search endpoint
│   └── /api/ - API info
├── Error Handling
│   ├── Input validation
│   ├── Exception handling
│   └── HTTP error responses
└── External Integration
    └── DuckDuckGo API via ddgs library
```

**Request Flow:**

```
1. Client sends POST /api/search
        ↓
2. FastAPI receives request
        ↓
3. CORS middleware allows/denies
        ↓
4. Pydantic validates input
        ↓
5. Route handler processes request
        ↓
6. Validates query string
        ↓
7. Calls DuckDuckGo API
        ↓
8. Formats results
        ↓
9. Returns JSON response
        ↓
10. Client receives results
```

---

### 3. Reverse Proxy Layer (Nginx)

**Technology Stack:**
- Nginx Alpine
- Port 80 (HTTP)

**Responsibilities:**
- Route frontend requests to static files
- Proxy API requests to FastAPI
- Gzip compression
- Static file caching
- Load balancing (if multiple backends)

**Configuration:**
```nginx
Location: /
  ├── Static files → /frontend (Cache 1 hour)
  ├── /index.html → Try files
  └── /api/* → Proxy to localhost:8000
```

---

## Data Flow Diagram

### Search Operation

```
User Action (Frontend)
    ↓
[Enter query + Click Search]
    ↓
JavaScript: performSearch()
    ↓
Fetch POST to /api/search
    ↓
Nginx (Proxy)
    ↓
FastAPI
    ├─ Validate input
    ├─ Check query length
    ├─ Check max_results
    └─ If valid:
        ↓
    DuckDuckGo API
        ↓
    Get results
        ↓
    Format response
        ↓
    Return JSON
    ↓
Nginx (Proxy)
    ↓
Frontend JavaScript
    ↓
DOM Manipulation
    ↓
Display Results to User
```

### Data Storage Analysis

```
SEARCH QUERY
├─ Client: Temporary in memory
├─ Network: In HTTP request (encrypted if HTTPS)
├─ Server: NOT STORED (processed immediately)
└─ Result: Discarded after response

RESULTS
├─ Display: In memory during session
├─ Storage: None (page refresh clears)
├─ Database: Not used
└─ Logs: Not stored for queries
```

---

## Security Architecture

```
┌────────────────────────────────────────┐
│          Frontend Security             │
├────────────────────────────────────────┤
│ • HTML escaping (XSS prevention)       │
│ • Input validation                     │
│ • HTTPS ready                          │
└────────────────────────────────────────┘
                    ↓
┌────────────────────────────────────────┐
│      Network Security (Nginx)          │
├────────────────────────────────────────┤
│ • CORS configuration                   │
│ • SSL/TLS ready                        │
│ • Request filtering                    │
└────────────────────────────────────────┘
                    ↓
┌────────────────────────────────────────┐
│       API Security (FastAPI)           │
├────────────────────────────────────────┤
│ • Input validation (Pydantic)          │
│ • Query length limits                  │
│ • Rate limiting ready                  │
│ • Error handling                       │
│ • No sensitive data exposure           │
└────────────────────────────────────────┘
```

---

## Scalability Architecture

### Horizontal Scaling

```
Load Balancer
    ├─ FastAPI Instance 1 (Docker)
    ├─ FastAPI Instance 2 (Docker)
    ├─ FastAPI Instance 3 (Docker)
    └─ DuckDuckGo API (shared)
```

### Vertical Scaling

```
Increase FastAPI workers:
└─ uvicorn --workers 4

Increase Nginx workers:
└─ worker_processes auto;

Increase Docker resources:
└─ --memory 2G --cpus 2
```

---

## Deployment Architecture

### Docker Compose Structure

```yaml
Services:
├── web-search-api (FastAPI)
│   ├─ Image: python:3.11-slim
│   ├─ Port: 8000 (internal)
│   ├─ Volume: /app/backend
│   └─ Restart: unless-stopped
│
└── nginx (Reverse Proxy)
    ├─ Image: nginx:alpine
    ├─ Port: 80 (external)
    ├─ Volume: /app/frontend
    └─ Depends on: web-search-api
```

### Production Deployment

```
┌──────────────────────────────────────┐
│    CloudFlare / CDN (Optional)       │
└──────────────────────────────────────┘
         ↓ HTTPS
┌──────────────────────────────────────┐
│    Load Balancer (Optional)          │
│    (AWS ELB / Azure LB)              │
└──────────────────────────────────────┘
         ↓
┌──────────────────────────────────────┐
│    Docker Container Orchestration    │
│    (Docker Swarm / Kubernetes)       │
└──────────────────────────────────────┘
         ↓
┌──────────────────────────────────────┐
│    Multiple Container Instances      │
│    ├─ Container 1                    │
│    ├─ Container 2                    │
│    └─ Container 3                    │
└──────────────────────────────────────┘
```

---

## API Specification (OpenAPI)

The API is documented using OpenAPI 3.0 specification, which is automatically generated by FastAPI.

**Documentation URL:**
```
/api/docs (Swagger UI)
/api/openapi.json (OpenAPI Schema)
```

---

## Error Handling Strategy

```
User Request
    ↓
Input Validation (Pydantic)
    ├─ Valid → Process
    ├─ Invalid → Return 400 Bad Request
    └─ Detailed error message
    ↓
Business Logic
    ├─ Success → Process result
    ├─ Error → Try-catch block
    └─ Log error
    ↓
External API Call (DuckDuckGo)
    ├─ Success → Return results
    ├─ Timeout → Graceful timeout
    ├─ API Error → Return 500 error
    └─ No results → Return empty results
    ↓
Response Formatting
    ├─ Valid → JSON response
    ├─ Invalid → Error response
    └─ Always: status code + message
```

---

## Performance Considerations

### Frontend
- **Cache Static Files:** 1 hour for CSS/JS
- **Lazy Loading:** On-demand result rendering
- **Debouncing:** Search input optimization
- **Local Storage:** Dark mode preference caching

### Backend
- **Async/Await:** Non-blocking operations
- **Connection Pooling:** DuckDuckGo API reuse
- **Result Pagination:** 50 results max
- **Timeout Handling:** 30-second API timeout

### Network
- **Gzip Compression:** Nginx compression enabled
- **Keep-Alive:** HTTP connection reuse
- **CDN Ready:** Static files optimized

---

## Monitoring & Logging

```python
# Backend Logging
Logger Configuration:
├─ Level: INFO
├─ Format: Standard Python logging
├─ Output: Console
└─ Future: File/ELK stack

Log Events:
├─ Health checks
├─ Search queries (query only, no results)
├─ Error messages
└─ Performance metrics
```

---

## Testing Architecture

```
Unit Tests (Planned)
├─ Pydantic models
├─ Input validation
├─ Error handling
└─ Response formatting

Integration Tests (Planned)
├─ API endpoints
├─ DuckDuckGo integration
├─ Error scenarios
└─ Response structure

Frontend Tests (Planned)
├─ API calls
├─ DOM manipulation
├─ Error handling
└─ Theme toggle
```

---

## Future Enhancements

```
Performance
├─ Redis caching
├─ Database (non-persistent) logging
└─ CDN integration

Features
├─ Advanced search filters
├─ Image search
├─ News search
└─ Autocomplete suggestions

Infrastructure
├─ Kubernetes deployment
├─ Horizontal scaling
├─ Database persistence (optional)
└─ Monitoring dashboard
```

---

## System Resources

### Minimum Requirements
- **CPU:** 1 core (2 cores recommended)
- **RAM:** 512 MB (1 GB recommended)
- **Storage:** 1 GB
- **Network:** 1 Mbps upload/download

### Docker Resource Limits
```yaml
FastAPI:
  memory: 512M
  cpus: 0.5

Nginx:
  memory: 256M
  cpus: 0.25
```

---

## Compliance & Standards

- ✅ REST API principles
- ✅ OpenAPI 3.0 specification
- ✅ CORS standards
- ✅ HTTP status codes (RFC 7231)
- ✅ JSON data format (RFC 7159)
- ✅ URL encoding standards

---

**Document Version:** 1.0.0  
**Last Updated:** 2024-01-20  
**Author:** Open Source Project
