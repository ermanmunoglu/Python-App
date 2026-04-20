# Dependencies Documentation

## Project Dependencies Overview

This document provides detailed information about all dependencies used in the Web Search Engine project, their purposes, versions, and why they were chosen.

---

## Backend Dependencies

All backend dependencies are listed in `backend/requirements.txt`

### 1. FastAPI (0.104.1)

**Purpose:** Web framework for building REST APIs  
**License:** MIT  
**Repository:** https://github.com/tiangolo/fastapi  
**Why Chosen:**
- Modern, fast, and production-ready
- Built on Starlette for ASGI support
- Automatic API documentation (Swagger, ReDoc)
- Excellent for high-performance APIs
- Type hints and validation with Pydantic

**Key Features Used:**
- `@app.post()` - POST endpoint decorator
- `@app.get()` - GET endpoint decorator
- Request/response models with Pydantic
- CORS middleware
- Automatic OpenAPI schema generation

**Installation:**
```bash
pip install fastapi==0.104.1
```

---

### 2. Uvicorn (0.24.0)

**Purpose:** ASGI web server  
**License:** BSD  
**Repository:** https://github.com/encode/uvicorn  
**Why Chosen:**
- Production-grade ASGI server
- Supports async/await Python code
- Excellent performance
- Hot reload for development
- Easy deployment

**Key Features Used:**
- ASGI application serving
- Multi-worker support
- Reload on file changes (development)
- Health check monitoring

**Installation:**
```bash
pip install uvicorn==0.24.0
```

**Running:**
```bash
# Development with reload
uvicorn backend.main:app --reload

# Production with workers
uvicorn backend.main:app --workers 4 --host 0.0.0.0
```

---

### 3. DDGS (4.0.0)

**Purpose:** DuckDuckGo search API wrapper  
**License:** MIT  
**Repository:** https://github.com/deedy5/duckduckgo_search  
**Why Chosen:**
- Free, no API key required
- Open-source and transparent
- No AI tools involved
- Privacy-focused search
- Easy to use

**Alternative Packages Considered:**
- ~~`duckduckgo-search`~~ (older, deprecated)
- `googlesearch-python` (requires Google compatibility)
- `bing-image-downloader` (too specialized)
- `searx` (requires self-hosting)

**Key Features Used:**
- `DDGS().text()` - Text search
- Query parameter: max_results
- Returns: title, href (URL), body (snippet)

**Installation:**
```bash
pip install ddgs==4.0.0
```

**Usage:**
```python
from ddgs import DDGS

ddgs = DDGS()
results = ddgs.text("python programming", max_results=10)
```

---

### 4. Pydantic (2.5.0)

**Purpose:** Data validation using Python type hints  
**License:** MIT  
**Repository:** https://github.com/pydantic/pydantic  
**Why Chosen:**
- FastAPI dependency
- Strong type validation
- Automatic API documentation
- Error messages with details
- Performance optimized

**Key Features Used:**
- `BaseModel` - Data model base class
- Type hints for validation
- Field constraints (constraints in docstrings)
- JSON schema generation

**Installation:**
```bash
pip install pydantic==2.5.0
```

**Usage:**
```python
from pydantic import BaseModel

class SearchRequest(BaseModel):
    query: str
    max_results: int = 10
```

---

### 5. python-multipart (0.0.6)

**Purpose:** Multipart form data support  
**License:** Apache 2.0  
**Repository:** https://github.com/andrew-d/python-multipart  
**Why Chosen:**
- Required by FastAPI for file uploads
- Lightweight
- Well-maintained

**Installation:**
```bash
pip install python-multipart==0.0.6
```

---

## Frontend Dependencies

The frontend uses **zero external dependencies**. It's built with vanilla web technologies:

### Technologies Used:

#### 1. HTML5
- Standard markup language
- Semantic HTML elements
- No frameworks or libraries

#### 2. CSS3
- Modern styling features
- CSS Variables for theming
- Flexbox for layout
- CSS animations
- Responsive media queries
- No preprocessors (pure CSS)

#### 3. JavaScript (Vanilla)
- No frameworks (React, Vue, Angular)
- No libraries (jQuery, Lodash)
- Pure ES6+ JavaScript
- Async/Await
- Fetch API
- DOM manipulation

**Why No Frameworks:**
- Smaller file size
- No build process needed
- Faster load time
- Zero dependencies
- Easier maintenance
- Direct browser execution

---

## Deployment Dependencies

### 1. Docker

**Purpose:** Containerization platform  
**Version:** Latest stable  
**License:** Moby (open-source)  
**Why Chosen:**
- Industry standard
- Consistent environments
- Easy deployment
- Scalability

**Key Files:**
- `Dockerfile` - Container image definition
- `docker-compose.yml` - Multi-container orchestration

---

### 2. Nginx (Alpine)

**Purpose:** Reverse proxy and web server  
**Version:** Alpine (lightweight)  
**License:** BSD 2-Clause  
**Repository:** https://nginx.org  
**Why Chosen:**
- Lightweight (Alpine image)
- High performance
- Excellent reverse proxy
- Static file serving
- Gzip compression

**Configuration:**
```nginx
- Frontend static file serving
- API proxy to FastAPI
- Gzip compression enabled
- Cache headers configured
```

**Key Features Used:**
- `location /` - Frontend routing
- `location /api/` - API proxy
- `proxy_pass` - Reverse proxy
- `gzip on` - Compression
- `try_files` - SPA routing

---

### 3. Python 3.11 (Slim Image)

**Purpose:** Python runtime  
**Version:** 3.11-slim  
**License:** PSF (Python Software Foundation)  
**Why Chosen:**
- Recent stable version
- Slim variant (smaller image)
- Good performance
- Long support window

**Size Comparison:**
- `python:3.11-slim` - ~150 MB (chosen)
- `python:3.11` - ~300 MB
- `python:3.11-alpine` - ~50 MB (limited)

---

## Optional Dependencies (Development)

These are useful but not included in production:

### 1. pytest
```bash
pip install pytest
```
For unit testing

### 2. black
```bash
pip install black
```
Code formatting

### 3. pylint
```bash
pip install pylint
```
Code linting

### 4. mypy
```bash
pip install mypy
```
Type checking

---

## Dependency Security

### Vulnerability Scanning

Regularly check for vulnerabilities:

```bash
# Check installed packages
pip list

# Check for known vulnerabilities
pip install pip-audit
pip-audit

# Check specific package
pip show package-name
```

### Pinned Versions

All dependencies are pinned to specific versions for reproducibility:

```
fastapi==0.104.1     # Specific version (not ~= or >=)
uvicorn==0.24.0      # Ensures consistency
ddgs==4.0.0          # No surprises in updates
pydantic==2.5.0
python-multipart==0.0.6
```

### Update Strategy

```
Security Updates: Apply immediately
Minor Updates: Test, then apply
Major Updates: Plan migration carefully
```

---

## Dependency Installation

### Method 1: Using requirements.txt

```bash
pip install -r backend/requirements.txt
```

### Method 2: Using Docker

```bash
docker build -t web-search-engine .
```

### Method 3: Manual Installation

```bash
pip install \
  fastapi==0.104.1 \
  uvicorn==0.24.0 \
  ddgs==4.0.0 \
  pydantic==2.5.0 \
  python-multipart==0.0.6
```

---

## Dependency Compatibility

### Python Version Requirements

```
Python 3.11+
├─ fastapi 0.104.1: ✅ 3.7+
├─ uvicorn 0.24.0: ✅ 3.7+
├─ ddgs 4.0.0: ✅ 3.6+
├─ pydantic 2.5.0: ✅ 3.8+
└─ python-multipart 0.0.6: ✅ 3.5+
```

### Operating System Compatibility

```
Linux:    ✅ Full support
Windows:  ✅ Full support (via WSL2 recommended)
macOS:    ✅ Full support
```

---

## Dependency Licenses

| Package | License | Permissive |
|---------|---------|-----------|
| FastAPI | MIT | ✅ Yes |
| Uvicorn | BSD | ✅ Yes |
| DDGS | MIT | ✅ Yes |
| Pydantic | MIT | ✅ Yes |
| python-multipart | Apache 2.0 | ✅ Yes |
| Docker | Moby/Apache 2.0 | ✅ Yes |
| Nginx | BSD 2-Clause | ✅ Yes |
| Python | PSF | ✅ Yes |

All dependencies are permissive open-source licenses compatible with MIT.

---

## Dependency Tree

```
web-search-engine/
├── Backend Dependencies
│   ├── fastapi 0.104.1
│   │   ├── starlette
│   │   ├── pydantic 2.5.0 ✓
│   │   └── typing-extensions
│   ├── uvicorn 0.24.0
│   │   └── asgiref
│   ├── ddgs 4.0.0
│   │   └── requests
│   └── python-multipart 0.0.6
│
├── Frontend
│   ├── HTML5 (no deps)
│   ├── CSS3 (no deps)
│   └── Vanilla JS (no deps)
│
└── Deployment
    ├── Docker
    ├── Nginx (Alpine)
    └── Python 3.11 (Slim)
```

---

## Performance Impact

### Image Size
```
Base Python 3.11 Slim: ~150 MB
+ FastAPI & deps: ~100 MB
+ DuckDuckGo: ~50 MB
+ Nginx: ~10 MB
────────────────────────
Total: ~310 MB (compressed)
```

### Startup Time
```
Image pull: ~2-5 seconds
Container start: ~2-3 seconds
API ready: ~3-5 seconds
Total: ~7-13 seconds
```

### Runtime Memory
```
FastAPI app: ~50-100 MB
Nginx: ~5-10 MB
Reserve: ~50 MB
────────────────────
Total: ~105-160 MB
```

---

## Updating Dependencies

### Check for Updates

```bash
pip list --outdated
```

### Update Specific Package

```bash
pip install --upgrade fastapi
pip freeze > backend/requirements.txt
```

### Update All

```bash
pip install -U pip setuptools wheel
pip install --upgrade -r backend/requirements.txt
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError"

```bash
# Reinstall all dependencies
pip install -r backend/requirements.txt --force-reinstall
```

### Issue: Version Conflict

```bash
# Check dependency versions
pip freeze

# Create fresh environment
python -m venv venv
source venv/bin/activate  # Unix
venv\Scripts\activate     # Windows
pip install -r backend/requirements.txt
```

### Issue: Import Error

```bash
# Verify installation
python -c "import fastapi; print(fastapi.__version__)"
```

---

## Maintenance Schedule

- **Monthly:** Check for security updates
- **Quarterly:** Review new versions
- **Annually:** Plan major updates

---

**Document Version:** 1.0.0  
**Last Updated:** 2024-01-20  
**Maintained By:** Open Source Project
