# BillingParadise Marketing AI - Quick Reference

## 🚀 Quick Start (3 Steps)

### Step 1: Start Ollama
```bash
ollama serve
```

### Step 2: Start Backend
```bash
cd backend
python main.py
```

### Step 3: Start Frontend
```bash
npm run dev
# Open http://localhost:5173 in browser
```

---

## 💬 Sample User Questions & Expected Responses

### Question 1: "What is RCM?"
**Expected Response Style:**
- Brief explanation of RCM
- BillingParadise.com service mention
- Benefit statistics (20-30% revenue increase)
- Call-to-action (demo, consultation)

**Example:**
> "RCM (Revenue Cycle Management) is the complete financial process from patient registration to final payment. It ensures faster payments and reduces costly denials. BillingParadise.com specializes in RCM that boosts revenue by 20-30%. Would you like to see a demo of our system?"

---

### Question 2: "How do I reduce medical coding errors?"
**Expected Response Style:**
- Identify the problem
- Provide quick solution
- Mention BillingParadise expertise
- Offer next step

**Example:**
> "Coding errors cost thousands annually. Use updated ICD-10/CPT references, implement audits, and leverage certified coders. BillingParadise.com has coding experts ensuring 99.5% accuracy. Ready for a free coding audit?"

---

### Question 3: "What is denial management?"
**Expected Response Style:**
- Explain concept
- Show impact
- Present BillingParadise solution
- Ask for action

**Example:**
> "Denial management prevents claim rejections through proper documentation, coding accuracy, and timely appeals. Denials can waste 10-15% of revenue. BillingParadise.com reduces denials by 40% through expert analysis and appeals. Schedule a free denial analysis?"

---

## 📊 Marketing Keywords the AI Understands

### Services
- RCM, Revenue Cycle Management
- Medical Coding, ICD-10, CPT, HCPCS
- Claims Processing, Claims Management
- Denial Management, Denial Prevention, Appeals
- Accounts Receivable, AR, Payment Posting
- Physician Credentialing, Credentialing
- Compliance, Audit, Healthcare Compliance

### Specialties
- Cardiology, Dermatology, Orthopedics
- Radiology, Neurology, Pediatrics
- Oncology, Gastroenterology, Urology
- Ophthalmology, Psychiatry

### Problem Keywords
- Denials, Claims denied, Claim rejection
- Coding errors, Documentation issues
- Slow payment, Cash flow problems
- Reimbursement issues, Revenue leakage
- Compliance risk, Audit findings
- Billing backlog, Staffing shortage

---

## 🔄 Chat Flow Example

```
User: "How can I improve my medical billing process?"
  ↓
Frontend: Sends to /api/generate with message, category, history
  ↓
Backend: Identifies healthcare query → Triggers web search
  ↓
Web Scraper: Finds BillingParadise revenue-cycle-management page
  ↓
Scraper: Extracts content about RCM and billing services
  ↓
Ollama: Uses system prompt + scraped context + user message
  ↓
AI: Generates concise response with BillingParadise mention
  ↓
Backend: Returns response + source URL
  ↓
Frontend: Displays response with clickable source link
```

---

## 🛠️ Customization Examples

### Change AI Model (for better quality)
**File:** `backend/.env`
```env
OLLAMA_MODEL=gemma3:1b  # Fast and efficient
```
Then run: `ollama pull mistral:latest`

### Change Marketing Tone (more aggressive/conservative)
**File:** `backend/services/prompt_templates.py`
Update `MARKETING_AGENT_SYSTEM_PROMPT` with your tone

Example aggressive version:
```python
# Add at the end:
"Don't miss this opportunity! Mention our proven track record."
```

### Add New Service URLs
**File:** `backend/services/web_scraper.py`
```python
topic_map = {
    'your_service': [f'{self.base_url}/your-service-page/', ...]
}
```

### Disable Web Scraping (use AI knowledge only)
**File:** `backend/services/search_service.py`
```python
def search(self, query: str):
    # Return empty context
    return {'primaryUrl': None, 'additionalUrls': [], 'content': ''}
```

---

## 🐛 Common Issues & Fixes

| Issue | Fix |
|-------|-----|
| "Can't connect to AI" | Ensure `ollama serve` is running in another terminal |
| "API not found" | Backend server isn't running. Run `python backend/main.py` |
| "Frontend won't load" | Run `npm run dev` and wait for Vite to start |
| "Responses too long" | Lower `MAX_RESPONSE_LENGTH` in `backend/.env` |
| "Responses not marketing-focused" | Update system prompt in `prompt_templates.py` |
| "No search results" | Check BillingParadise.com is accessible; verify URLs in web_scraper.py |

---

## 📈 Performance Metrics

**Typical Response Times:**
- Simple questions (no search): 2-5 seconds
- With web scraping: 5-10 seconds
- Complex questions: 10-15 seconds

**Model Comparison:**
| Model | Speed | Quality | RAM Needed |
|-------|-------|---------|-----------|
| qwen:0.5b | ⚡⚡⚡ | ⭐⭐ | 1GB |
| mistral:latest | ⚡⚡ | ⭐⭐⭐ | 5GB |
| llama2:latest | ⚡ | ⭐⭐⭐⭐ | 8GB |

---

## ✅ Validation Checklist

Before deploying to production:

- [ ] Ollama is running and accessible
- [ ] All questions get marketing-focused responses
- [ ] Source URLs are accurate and clickable
- [ ] Chat history is maintained correctly
- [ ] Response times are acceptable (< 15 seconds)
- [ ] No API errors in logs
- [ ] BillingParadise.com services are prominently mentioned
- [ ] Call-to-action (demo, consultation) appears in responses

---

## 📞 Testing Commands

### Quick API Test (Bash/PowerShell)
```bash
# Health check
curl http://localhost:5000/api/health

# Test search
curl -X POST http://localhost:5000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query":"what is RCM"}'

# Test AI response
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"message":"Explain medical coding","category":"Medical Coding","history":[]}'
```

### Run Full Test Suite
```bash
cd backend
python test_setup.py
```

---

## 📚 File Reference Guide

| File | Purpose | Key Modifications |
|------|---------|------------------|
| `backend/main.py` | FastAPI entry point | CORS, startup logs |
| `backend/config.py` | Configuration | Ollama URL, ports, model name |
| `backend/routes/chat_routes.py` | API endpoints | Request/response formats |
| `backend/services/ollama_service.py` | AI integration | Response handling |
| `backend/services/prompt_templates.py` | Marketing prompts | Tone, messaging, examples |
| `backend/services/web_scraper.py` | URL detection & scraping | URL mappings, keywords |
| `backend/services/search_service.py` | Search orchestration | Logic flow |
| `src/services/aiService.js` | Frontend API calls | Error handling |
| `vite.config.js` | Frontend build config | Proxy settings |

---

**Last Updated:** November 25, 2025
**Version:** 1.0
