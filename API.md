# API Documentation

## Web Search API - Complete Reference

This document provides a complete reference for the Web Search API endpoints, request/response formats, and usage examples.

## Base URL

```
http://localhost:8000/api
```

## Authentication

No authentication required. The API is open and free to use.

## Content Type

All requests should use `Content-Type: application/json`

## Response Format

All responses are JSON with the following structure:

```json
{
  "data": {...},
  "status": "success|error",
  "message": "optional message"
}
```

---

## Endpoints

### 1. Health Check

Check if the API is running and healthy.

**Request:**
```http
GET /api/health
```

**Response (200 OK):**
```json
{
  "status": "healthy",
  "message": "Web Search API is running"
}
```

**Use Case:** Monitor API availability

---

### 2. Web Search

Perform a web search and retrieve results from DuckDuckGo.

**Request:**
```http
POST /api/search
Content-Type: application/json

{
  "query": "python programming",
  "max_results": 10
}
```

**Request Body Parameters:**

| Parameter | Type | Required | Default | Constraints |
|-----------|------|----------|---------|------------|
| query | string | Yes | - | Max 500 characters |
| max_results | integer | No | 10 | 1-50 |

**Response (200 OK):**
```json
{
  "query": "python programming",
  "results": [
    {
      "title": "Welcome to Python.org",
      "url": "https://www.python.org",
      "snippet": "The official home of the Python Programming Language. Python is a powerful, flexible programming language...",
      "domain": "python.org"
    },
    {
      "title": "Python (programming language) - Wikipedia",
      "url": "https://en.wikipedia.org/wiki/Python_(programming_language)",
      "snippet": "Python is an interpreted, high-level, general-purpose programming language. Its design philosophy emphasizes code readability...",
      "domain": "wikipedia.org"
    }
  ],
  "count": 2,
  "timestamp": "2024-01-20T10:30:45.123456"
}
```

**Response Fields:**

| Field | Type | Description |
|-------|------|-------------|
| query | string | The search query |
| results | array | Array of search results |
| results[].title | string | Result title |
| results[].url | string | Result URL |
| results[].snippet | string | Preview text (max 300 chars) |
| results[].domain | string | Domain name (without www) |
| count | integer | Number of results returned |
| timestamp | string | ISO 8601 timestamp |

**Error Responses:**

**400 Bad Request - Empty Query:**
```json
{
  "detail": "Search query cannot be empty"
}
```

**400 Bad Request - Query Too Long:**
```json
{
  "detail": "Query must be less than 500 characters"
}
```

**400 Bad Request - Invalid max_results:**
```json
{
  "detail": "max_results must be between 1 and 50"
}
```

**500 Internal Server Error:**
```json
{
  "detail": "Search failed: {error_message}"
}
```

---

### 3. API Root

Get general information about the API.

**Request:**
```http
GET /api/
```

**Response (200 OK):**
```json
{
  "name": "Web Search API",
  "version": "1.0.0",
  "description": "A free web search API powered by DuckDuckGo",
  "endpoints": {
    "health": "/api/health",
    "search": "/api/search (POST)",
    "documentation": "/api/docs"
  },
  "note": "No data is stored. Results are only retrieved in real-time from DuckDuckGo"
}
```

---

## Request Examples

### cURL

```bash
# Health check
curl http://localhost:8000/api/health

# Web search
curl -X POST http://localhost:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "python", "max_results": 5}'
```

### Python (requests)

```python
import requests

API_URL = "http://localhost:8000/api"

# Health check
response = requests.get(f"{API_URL}/health")
print(response.json())

# Web search
response = requests.post(
    f"{API_URL}/search",
    json={"query": "web scraping", "max_results": 10}
)
results = response.json()
print(f"Found {results['count']} results")
for result in results['results']:
    print(f"- {result['title']}")
    print(f"  {result['url']}")
```

### JavaScript (Fetch)

```javascript
const API_URL = "http://localhost:8000/api";

// Health check
fetch(`${API_URL}/health`)
  .then(r => r.json())
  .then(data => console.log(data));

// Web search
fetch(`${API_URL}/search`, {
  method: "POST",
  headers: {"Content-Type": "application/json"},
  body: JSON.stringify({query: "machine learning", max_results: 10})
})
  .then(r => r.json())
  .then(data => {
    console.log(`Found ${data.count} results`);
    data.results.forEach(result => {
      console.log(`${result.title}\n${result.url}\n`);
    });
  });
```

### JavaScript (Async/Await)

```javascript
async function search(query, maxResults = 10) {
  try {
    const response = await fetch("http://localhost:8000/api/search", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({query, max_results: maxResults})
    });
    
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    
    const data = await response.json();
    return data;
  } catch (error) {
    console.error("Search error:", error);
    return null;
  }
}

// Usage
const results = await search("fastapi");
```

---

## Rate Limiting

Currently, there are **no rate limits** on the API. However, be respectful:
- Don't make excessive requests
- Implement reasonable delays between searches
- Cache results when possible

---

## Error Handling

The API uses standard HTTP status codes:

| Status | Meaning |
|--------|---------|
| 200 | Success |
| 400 | Bad Request (invalid parameters) |
| 404 | Not Found |
| 500 | Internal Server Error |

Always check the status code and `detail` field in error responses.

---

## Data Privacy

✅ **Important:** 
- No search queries are stored on the server
- No personal data is collected
- Results are only retrieved in real-time
- Each request is independent
- No tracking or analytics

---

## Performance Notes

- First search: ~2-5 seconds (API initialization)
- Subsequent searches: ~1-3 seconds (depends on internet)
- Results are limited to 50 per request

---

## WebSocket Support

Currently not available. Only REST API is supported.

---

## CORS

The API has CORS enabled for all origins. Cross-origin requests are allowed from any domain.

---

## Interactive Documentation

Visit `http://localhost:8000/api/docs` for:
- Interactive API explorer
- Real-time testing
- Request/response examples
- Schema definitions

---

## Changelog

### v1.0.0
- Initial release
- Search endpoint
- Health check
- Error handling

---

## Support

For issues or questions:
1. Check the [README.md](README.md)
2. Review [ARCHITECTURE.md](ARCHITECTURE.md)
3. Check [DEPENDENCIES.md](DEPENDENCIES.md)
4. Open a GitHub issue

---

**Last Updated:** 2024-01-20  
**Version:** 1.0.0
