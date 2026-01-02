# Quick Start Guide - BillingParadise Marketing Agent

## 🚀 Start the Backend (Python)

```bash
cd backend
python main.py
```

Server will run at: `http://localhost:5000`

## 🎨 Start the Frontend (React)

In a **separate terminal**:

```bash
# From the rag directory
npm run dev
```

Frontend will run at: `http://localhost:5173` (or your configured port)

## ✅ Verify Everything Works

1. **Check backend health:**
   ```bash
   curl http://localhost:5000/api/health
   ```
   Should return: `{"status":"healthy","ollama":"connected"}`

2. **Test in browser:**
   - Open your React app
   - Ask a question like "What is RCM?"
   - The AI should respond with a short, promotional answer about BillingParadise services

## 🔧 Configuration

- **Backend**: Edit `backend/.env` to change Ollama model, port, etc.
- **Frontend**: Edit `.env` to change API URL (currently `http://localhost:5000`)

## 📝 Example Queries to Test

- "What is RCM?"
- "Tell me about medical coding"
- "What services does BillingParadise offer for cardiology?"
- "How can you help with claim denials?"

The AI will provide short answers and promote BillingParadise services!

## 🛠️ Troubleshooting

**Backend won't start?**
- Make sure Ollama is running: `ollama list`
- Install required model: `ollama pull llama3.2`

**Frontend can't connect?**
- Verify backend is running on port 5000
- Check `.env` has `VITE_API_URL=http://localhost:5000`

**CORS errors?**
- Add your frontend URL to `ALLOWED_ORIGINS` in `backend/.env`
- Restart the backend server
