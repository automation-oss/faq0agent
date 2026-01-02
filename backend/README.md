# BillingParadise Marketing Agent - Python Backend

AI-powered marketing chatbot backend for BillingParadise.com using FastAPI, LangChain, and Ollama.

## Features

- 🤖 **Ollama Integration**: Uses LangChain to connect with local Ollama for AI responses
- 🌐 **Web Scraping**: Automatically scrapes BillingParadise.com for relevant content
- 💬 **Marketing Agent**: Promotes BillingParadise services in conversational responses
- 🚀 **FastAPI**: High-performance async API server
- 💾 **Smart Caching**: Reduces redundant web scraping requests

## Prerequisites

1. **Python 3.9+** installed
2. **Ollama** installed and running locally
   - Download from: https://ollama.ai
   - Install a model: `ollama pull gemma3:1b` (or your preferred model)
   - Verify it's running: `ollama list`

## Installation

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   - Copy `.env.example` to `.env`
   - Update settings if needed (Ollama model, port, etc.)

## Configuration

Edit `.env` file to customize:

```env
# Server
HOST=0.0.0.0
PORT=5000

# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma3:1b

# Web Scraping
BILLINGPARADISE_BASE_URL=https://www.billingparadise.com
CACHE_EXPIRY_SECONDS=3600

# CORS (add your frontend URL)
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
```

## Running the Server

```bash
# Make sure you're in the backend directory
cd backend

# Start the server
python main.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### POST `/api/generate`
Generate AI response with marketing focus.

**Request:**
```json
{
  "message": "What is RCM?",
  "category": "Healthcare RCM",
  "history": [],
  "searchContext": {
    "content": "...",
    "primaryUrl": "..."
  }
}
```

**Response:**
```json
{
  "success": true,
  "data": "RCM (Revenue Cycle Management) is the process..."
}
```

### POST `/api/search`
Search and scrape BillingParadise.com.

**Request:**
```json
{
  "query": "cardiology billing"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "primaryUrl": "https://www.billingparadise.com/cardiology-medical-billing/",
    "additionalUrls": [...],
    "content": "..."
  }
}
```

### GET `/api/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "ollama": "connected"
}
```

## Frontend Integration

Update your React frontend's `.env` file:

```env
VITE_API_URL=http://localhost:5000
```

The frontend will automatically connect to the Python backend.

## Project Structure

```
backend/
├── main.py                 # FastAPI application entry point
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── routes/
│   └── chat_routes.py    # API endpoints
├── services/
│   ├── ollama_service.py     # Ollama/LangChain integration
│   ├── web_scraper.py        # Web scraping logic
│   ├── search_service.py     # Search coordination
│   └── prompt_templates.py   # LangChain prompts
└── utils/
    ├── logger.py         # Logging configuration
    └── cache.py          # Caching mechanism
```

## Troubleshooting

### Ollama Connection Failed
- Ensure Ollama is running: `ollama list`
- Check the model is installed: `ollama pull gemma3:1b`
- Verify `OLLAMA_BASE_URL` in `.env` is correct

### CORS Errors
- Add your frontend URL to `ALLOWED_ORIGINS` in `.env`
- Restart the backend server after changes

### Web Scraping Issues
- Check internet connection
- Some pages may have anti-scraping measures
- Cached results expire after 1 hour by default

## Development

To run in development mode with auto-reload:
```bash
python main.py
```

The server automatically reloads when you make code changes.

## License

MIT
