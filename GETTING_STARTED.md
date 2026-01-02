# BillingParadise Marketing AI - Getting Started Checklist

## ✅ Pre-Flight Checklist (Do This First!)

### 1. System Requirements
- [ ] You have Node.js 16+ installed (`node --version`)
- [ ] You have Python 3.8+ installed (`python --version`)
- [ ] You have Git installed (optional but recommended)
- [ ] You have admin access to install packages
- [ ] You have ~2GB free disk space

### 2. Download & Extract Project
- [ ] Project folder exists: `c:\Users\Santhosh\Desktop\rag`
- [ ] All files are present (check package.json, vite.config.js, etc.)
- [ ] You're in the correct directory in terminal

### 3. Install Ollama
- [ ] Download Ollama from https://ollama.ai
- [ ] Install it (follow installer instructions)
- [ ] Test installation: `ollama --version` in terminal
- [ ] Have at least 2GB RAM available for Ollama

---

## 🚀 Quick Start (Do This Now!)

### Step 1: Install Dependencies
```bash
# Install Python dependencies
cd c:\Users\Santhosh\Desktop\rag\backend
pip install -r requirements.txt

# Install Node.js dependencies (from project root)
cd ..
npm install
```

**Expected:** Both commands complete without errors
**Time:** 3-5 minutes

### Step 2: Download Ollama Model
Open a terminal and run:
```bash
ollama pull qwen:0.5b
```

**Expected:** Downloads ~350MB model
**Time:** 2-5 minutes (depends on internet speed)

### Step 3: Start Ollama Server (Terminal 1)
```bash
ollama serve
```

**Expected output:**
```
Loading model metadata
time=2024-01-15 10:30:45.123 level=info msg="listening on 127.0.0.1:11434"
```

**✅ Keep this terminal open!** (Don't close it)

### Step 4: Start Backend Server (Terminal 2)
```bash
cd c:\Users\Santhosh\Desktop\rag\backend
python main.py
```

**Expected output:**
```
============================================================
BillingParadise Marketing Agent Backend Starting...
Ollama URL: http://localhost:11434
Ollama Model: qwen:0.5b
Server: 0.0.0.0:5000
============================================================
INFO: Uvicorn running on http://0.0.0.0:5000
```

**✅ Keep this terminal open!** (Don't close it)

### Step 5: Start Frontend Server (Terminal 3)
```bash
cd c:\Users\Santhosh\Desktop\rag
npm run dev
```

**Expected output:**
```
VITE v4.x.x ready in xxx ms

➜  Local:   http://localhost:5173/
➜  press h to show help
```

**✅ Your browser might open automatically!**

---

## 🎉 Success! Now Test It

### Quick Test #1: Open Frontend
1. Open your browser
2. Go to: `http://localhost:5173`
3. You should see the BillingParadise chat interface
4. ✅ If you see the chat screen, you're good!

### Quick Test #2: Ask a Question
1. Select a category from the dropdown (e.g., "Healthcare RCM")
2. Type: `What is RCM?`
3. Press Enter or click Send
4. Wait for response (should take 5-10 seconds)
5. ✅ If you get an answer mentioning BillingParadise, SUCCESS!

### Quick Test #3: Verify Backend is Running
Open a new terminal and run:
```bash
curl http://localhost:5000/api/health
```

**Expected response:**
```json
{"status": "healthy", "ollama": "connected"}
```

✅ If you see this, everything is working!

---

## 🎯 First Questions to Try

Try these in order to test different features:

1. **Simple Question (no search needed)**
   > "What is medical coding?"
   - AI should respond with explanation + BillingParadise mention

2. **Service-Related Question (triggers search)**
   > "How can I improve my RCM?"
   - AI should search BillingParadise website
   - Response includes source URL

3. **Specialty Question**
   > "Tell me about cardiology billing"
   - AI should search cardiology-specific page
   - Response focused on that specialty

4. **Problem-Solving Question**
   > "How do I reduce claim denials?"
   - AI should provide solution + promote BillingParadise
   - Include statistics about denial reduction

5. **Follow-up Question**
   > "Can you provide more details?"
   - AI should remember context from previous question
   - Builds on conversation history

---

## 🆘 If Something Goes Wrong

### Problem: "I see an error on the website"
**Solution:**
1. Check all 3 terminals are still running
2. Look for red error messages in any terminal
3. Run test script: `python backend/test_setup.py`
4. This will identify which part is broken

### Problem: "Responses are not coming through"
**Steps to fix:**
1. Kill all terminals (Ctrl+C)
2. Wait 2 seconds
3. Restart in this order:
   - Terminal 1: `ollama serve`
   - Wait 5 seconds
   - Terminal 2: `python backend/main.py`
   - Wait 5 seconds
   - Terminal 3: `npm run dev`

### Problem: "Port 5000 is already in use"
**Solution:**
```bash
# Find what's using port 5000 and kill it
netstat -ano | findstr :5000
# Get the PID from last column, then kill it:
taskkill /PID <PID> /F
```

### Problem: "Ollama model not downloading"
**Solution:**
```bash
# Try pulling the model again
ollama pull qwen:0.5b

# Or use a different model:
ollama pull mistral:latest
# Then update backend/.env:
# OLLAMA_MODEL=mistral:latest
```

---

## 📊 Troubleshooting Flowchart

```
Is frontend loading? (http://localhost:5173)
  ├─ NO → npm run dev not running or failed
  │       Solution: Kill terminal, run "npm run dev" again
  │
  └─ YES → Can you type in chat?
           ├─ NO → Frontend issue
           │       Check browser console (F12)
           │
           └─ YES → Does response appear?
                    ├─ NO → Backend not running or not responding
                    │       Solution: Check "python main.py" terminal for errors
                    │
                    └─ YES → Does response mention BillingParadise?
                             ├─ NO → Ollama or prompt issue
                             │       Solution: Check if Ollama is running
                             │
                             └─ YES → 🎉 YOU'RE ALL SET!
```

---

## 📝 Important Files to Know

| File | What It Does | When You Might Need It |
|------|--------------|----------------------|
| `backend/main.py` | Backend server | Starting/stopping backend |
| `backend/.env` | Backend config | Changing AI model or port |
| `vite.config.js` | Frontend config | Changing frontend port |
| `.env` | Frontend config | Changing backend URL |
| `backend/test_setup.py` | Validation script | Testing if everything works |

---

## ⚙️ Customization Quick Tips

### Change AI Model (for better quality)
**File:** `backend/.env`

Change this line:
```env
OLLAMA_MODEL=gemma3:1b
```

To:
```env
OLLAMA_MODEL=mistral:latest
```

Then run: `ollama pull mistral:latest`

**Models:**
- `qwen:0.5b` - Fast, lightweight (DEFAULT)
- `mistral:latest` - Better quality, slower
- `llama2:latest` - Highest quality, very slow

### Change Response Length
**File:** `backend/.env`

Add or modify:
```env
MAX_RESPONSE_LENGTH=300
```

Lower = shorter responses, Higher = longer responses

### Change Frontend Port
**File:** `vite.config.js`

Change this line:
```javascript
port: 5173,
```

To:
```javascript
port: 3000,  // or any other port
```

---

## 🎓 Understanding the Flow

When you ask the AI a question, here's what happens:

```
1. You type in chat box
   ↓
2. Frontend sends to backend
   ↓
3. Backend checks if it's a healthcare question
   ↓
4. If YES: Scrapes BillingParadise.com for info
   ↓
5. Ollama AI generates response using:
   - System prompt (marketing instructions)
   - Scraped content
   - Your question
   ↓
6. Response sent back to frontend
   ↓
7. You see answer with source links
```

**Time Taken:** 5-15 seconds (includes AI thinking time)

---

## ✨ What Makes This Special

This AI chatbot is different because:

✅ **It's a Marketing Agent** - Not just answering, but promoting services
✅ **It Searches for Context** - Finds relevant BillingParadise pages
✅ **It Remembers Conversation** - Uses chat history for context
✅ **It's Concise** - Keeps answers short and punchy (2-3 sentences)
✅ **It Has a Call-to-Action** - Always suggests next step
✅ **It Runs Locally** - No data sent to external servers
✅ **It's Customizable** - Change tone, services, messaging

---

## 🎯 Success Indicators

You'll know it's working correctly when:

- [ ] Frontend loads at http://localhost:5173
- [ ] Can type questions and get responses
- [ ] Responses mention BillingParadise services
- [ ] Responses include source URLs
- [ ] Chat history is maintained (follow-ups work)
- [ ] Responses appear within 5-15 seconds
- [ ] No error messages in any terminal
- [ ] Each response asks a follow-up question

---

## 📞 Getting Help

### Check These First:
1. Run the test script: `python backend/test_setup.py`
2. Check terminal outputs for error messages
3. Look at browser console: Press F12 → Console tab
4. Verify all 3 terminals are running

### Most Common Issues:
| Error | Fix |
|-------|-----|
| "Can't connect to backend" | `python main.py` not running in Terminal 2 |
| "Ollama not responding" | `ollama serve` not running in Terminal 1 |
| "Website won't load" | `npm run dev` not running in Terminal 3 |
| "Empty responses" | Ollama is slow, wait 30+ seconds on first run |
| "Port already in use" | Kill process using that port (see Troubleshooting) |

---

## 🏁 Next Steps After Testing

Once everything works:

1. **Customize Marketing Messages**
   - Edit `backend/services/prompt_templates.py`
   - Change tone, add your messaging

2. **Add More Services**
   - Update `backend/services/web_scraper.py`
   - Add more URL mappings

3. **Monitor Performance**
   - Check response times
   - Track which topics users ask about

4. **Plan Enhancements**
   - Add email capture
   - Create analytics dashboard
   - Fine-tune responses

---

## 📋 Final Checklist

Before considering setup complete:

- [ ] All 3 servers running without errors
- [ ] Frontend loads in browser
- [ ] Can ask questions and get responses
- [ ] Responses mention BillingParadise
- [ ] Source URLs are provided
- [ ] Chat history works (follow-ups understood)
- [ ] Response time is acceptable (< 15 seconds)
- [ ] Test script passes all checks

---

## 🎉 Congratulations!

If you've checked all the boxes above, you now have a **fully functional AI marketing chatbot for BillingParadise**!

**Next: Start customizing it to match your specific needs and brand voice.**

For detailed information, see:
- 📖 **SETUP_GUIDE.md** - Complete setup instructions
- 📚 **IMPLEMENTATION_SUMMARY.md** - Technical architecture
- 💡 **QUICK_REFERENCE.md** - Customization examples

---

**Questions?** Check the troubleshooting sections or run `python backend/test_setup.py` for diagnostics.

**Ready to go live?** Review the deployment section in SETUP_GUIDE.md.

---

**Happy chatting! 🚀**
