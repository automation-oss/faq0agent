# BillingParadise Marketing AI Chatbot - Setup & Usage Guide

## 🎯 Project Overview

This is a **marketing chatbot** for BillingParadise.com that:
- Answers user questions about medical billing, RCM, coding, claims, etc.
- Searches and scrapes BillingParadise.com for relevant information
- Uses Ollama AI for intelligent, concise responses
- Naturally promotes BillingParadise services with every response

## 📋 Prerequisites

### Required Software
- **Node.js** 16+ (for frontend)
- **Python** 3.8+ (for backend)
- **Ollama** (for AI model: `qwen:0.5b` or similar)
- **Git** (optional, for version control)

### Installation Steps

#### 1. Install Ollama
Download from [ollama.ai](https://ollama.ai)

After installation, pull the model:
```bash
ollama pull qwen:0.5b
```

#### 2. Setup Backend (Python)
```bash
cd backend
pip install -r requirements.txt
```

#### 3. Setup Frontend (React + Vite)
```bash
cd ..
npm install
```

---

## 🚀 Running the Application

### Terminal 1: Start Ollama
```bash
ollama serve
```
Expected output: `Listening on http://localhost:11434`

### Terminal 2: Start Backend Server
```bash
cd backend
python main.py
```
Expected output:
```
============================================================
BillingParadise Marketing Agent Backend Starting...
Ollama URL: http://localhost:11434
Ollama Model: qwen:0.5b
Server: 0.0.0.0:5000
============================================================
INFO:     Uvicorn running on http://0.0.0.0:5000 (Press CTRL+C to quit)
```

### Terminal 3: Start Frontend Development Server
```bash
npm run dev
```
Expected output:
```
VITE v... ready in ... ms

➜  Local:   http://localhost:5173/
```

---

## 🧪 Testing the System

### Test 1: Backend Health Check
```bash
curl http://localhost:5000/api/health
```
Expected response:
```json
{
  "status": "healthy",
  "ollama": "connected"
}
```

### Test 2: Search API
```bash
curl -X POST http://localhost:5000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "what is medical coding"}'
```

### Test 3: Generate Response
```bash
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is RCM?",
    "category": "Healthcare RCM",
    "history": []
  }'
```

### Test 4: Frontend Chat
1. Open `http://localhost:5173` in your browser
2. Select a category (e.g., "Healthcare RCM")
3. Type a question like: "What is RCM?"
4. Watch the AI respond with explanation + marketing angle

---

## 🔧 Configuration Files

### Backend Configuration (`.env`)
```env
HOST=0.0.0.0
PORT=5000
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma3:1b
BILLINGPARADISE_BASE_URL=https://www.billingparadise.com
CACHE_EXPIRY_SECONDS=3600
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
```

### Frontend Configuration (`.env`)
```env
VITE_API_URL=http://localhost:5000
```

### Vite Proxy Configuration (`vite.config.js`)
```javascript
proxy: {
  '/api': {
    target: 'http://localhost:5000',
    changeOrigin: true
  }
}
```

---

## 📂 Project Structure

```
rag/
├── backend/
│   ├── main.py                 # FastAPI server entry point
│   ├── config.py              # Configuration management
│   ├── routes/
│   │   └── chat_routes.py     # API endpoints
│   ├── services/
│   │   ├── ollama_service.py  # Ollama AI integration
│   │   ├── search_service.py  # Search orchestration
│   │   ├── web_scraper.py     # BillingParadise scraping
│   │   └── prompt_templates.py # LangChain prompts
│   └── utils/
│       ├── logger.py
│       └── cache.py
│
├── src/
│   ├── pages/
│   │   └── ChatPage.jsx
│   ├── components/
│   │   ├── ChatInterface.jsx
│   │   ├── MessageList.jsx
│   │   ├── MessageInput.jsx
│   │   ├── CategorySelector.jsx
│   │   └── ...
│   ├── services/
│   │   ├── aiService.js       # Frontend API calls
│   │   └── webSearchService.js
│   └── context/
│       └── ChatContext.jsx
│
├── vite.config.js             # Frontend config with proxy
├── package.json
└── .env
```

---

## 🎓 How It Works

### User asks a question:
```
User: "What is RCM and how can I improve mine?"
```

### Flow:
1. **Frontend** (`ChatInterface.jsx`) captures the message
2. **Frontend** calls `/api/generate` endpoint
3. **Backend** receives request via `chat_routes.py`
4. **Search Service** checks if query needs context (healthcare-related)
5. **Web Scraper** finds relevant BillingParadise URLs
6. **Web Scraper** extracts content from those URLs
7. **Ollama Service** uses:
   - System prompt (marketing agent instructions)
   - Scraped context from BillingParadise.com
   - Chat history
   - User question
8. **Ollama** generates concise, marketing-focused response
9. **Backend** returns response to frontend
10. **Frontend** displays response with source URL

### Example Response Flow:
```
User: "What is RCM?"
↓
Backend: Searches for RCM-related URLs
↓
Web Scraper: Finds https://billingparadise.com/revenue-cycle-management/
↓
Scraper: Extracts content about RCM services
↓
Ollama: Generates response using:
  - Marketing system prompt
  - Scraped BillingParadise content
  - User question
↓
AI Response: "RCM (Revenue Cycle Management) manages the entire 
financial journey from patient registration to final payment. 
BillingParadise.com specializes in RCM services that increase 
revenue by 20-30%. Would you like to see how we've helped 
similar practices?"
```

---

## 🔍 Supported Query Topics

The AI is trained to handle questions about:

### Services
- **Medical Coding** (ICD-10, CPT, HCPCS, modifiers)
- **Revenue Cycle Management (RCM)**
- **Claims & Denial Management**
- **Accounts Receivable (AR)**
- **Physician Credentialing**
- **Healthcare Compliance**

### Medical Specialties
- Cardiology, Dermatology, Orthopedics, Radiology, Neurology, Pediatrics, Oncology, Gastroenterology, Urology, Ophthalmology

### Keywords That Trigger Web Search
- rcm, revenue cycle, medical coding, icd, cpt, coding, billing, claims, denials, healthcare, modifier, hcpcs, payer, reimbursement, appeal, ar, credentialing, compliance

---

## 🐛 Troubleshooting

### Issue: "I'm having trouble connecting to the AI service"
**Solution:** 
- Ensure Ollama is running: `ollama serve`
- Check backend is running on port 5000
- Verify `OLLAMA_BASE_URL` in `.env` is correct
- Check firewall isn't blocking localhost connections

### Issue: "Ollama connection test failed"
**Solution:**
- Run `ollama pull qwen:0.5b` to download the model
- Check if Ollama is listening on `http://localhost:11434`

### Issue: Responses are too long
**Solution:**
- Set `MAX_RESPONSE_LENGTH=300` in backend `.env`
- Ollama will truncate at sentence boundaries

### Issue: Web scraping returns no content
**Solution:**
- Check BillingParadise.com website is accessible
- Verify URL structure in `web_scraper.py` matches actual site
- Increase `REQUEST_TIMEOUT` in config.py if network is slow

---

## 📊 Performance Tips

1. **Model Selection:** `qwen:0.5b` is lightweight. For better quality, try:
   - `mistral:latest` (better quality, slightly slower)
   - `llama2:latest` (very good quality, requires more RAM)

2. **Caching:** Web scrape results are cached for 1 hour. Clear cache to force refresh.

3. **Response Speed:** Frontend waits max 30 seconds for response. Increase if needed.

---

## 🎯 Next Steps

1. **Customize Marketing Messages:** Edit `prompt_templates.py` to adjust tone/messaging
2. **Add More Services:** Update `web_scraper.py` URL mappings for new BillingParadise services
3. **Track Metrics:** Log which topics users ask about most
4. **Refine Responses:** Use conversation history to improve context
5. **Deploy:** Move to production server when ready

---

## 📞 Support

For issues or questions, check:
- Backend logs: See console output from `python main.py`
- Browser console: F12 → Console tab for frontend errors
- Health endpoint: `curl http://localhost:5000/api/health`

---

## ✅ Success Checklist

- [ ] Ollama is running and accessible
- [ ] Backend server starts without errors
- [ ] Frontend loads at `http://localhost:5173`
- [ ] Health check returns `{"status": "healthy", "ollama": "connected"}`
- [ ] Can ask question and receive AI response
- [ ] Response includes marketing angle for BillingParadise
- [ ] Source URLs are provided
- [ ] Chat history is maintained across messages

---

**Happy chatting! 🚀**
