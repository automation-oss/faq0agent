# Quick Test Guide - Chat Persistence Fix

## ✅ Verify the Fix Works

### Step 1: Start the Application
```bash
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Start Backend  
cd backend && python main.py

# Terminal 3: Start Frontend
npm run dev
# Opens http://localhost:5173
```

### Step 2: Create a Chat with Messages
1. Open the app in browser
2. Select a category (e.g., "Healthcare RCM")
3. Ask a question: **"What is RCM?"**
4. Wait for AI response
5. Verify you see:
   - Your message (right side, light background)
   - AI response (left side, white background)
   - Source URL link

### Step 3: Refresh the Page
**Press F5 (or Ctrl+R)**

### ✅ Expected Result After Refresh
- ✓ Your user message still visible
- ✓ AI response still visible
- ✓ Source URL still there
- ✓ Chat title matches your question
- ✓ No errors in browser console

### Step 4: Ask Another Question
1. Type a follow-up: **"Tell me more about RCM"**
2. Get AI response
3. Refresh page (F5)

### ✅ Expected Result
- ✓ Both messages persist (first + second)
- ✓ Chat history complete
- ✓ No message loss

### Step 5: Create a Different Chat
1. Click "New Chat" button
2. Select a different category (e.g., "Medical Coding")
3. Ask a question
4. Refresh page

### ✅ Expected Result
- ✓ New chat appears in sidebar
- ✓ Messages in new chat are visible
- ✓ Previous RCM chat is still in sidebar with its messages intact

### Step 6: Switch Between Chats
1. Click the RCM chat in sidebar
2. Verify all RCM messages appear
3. Click the Medical Coding chat
4. Verify all coding messages appear
5. Refresh page
6. Verify correct chat reopens with all messages

### ✅ Expected Result
- ✓ Switching works smoothly
- ✓ Each chat shows its own messages
- ✓ After refresh, last viewed chat reopens with all messages

---

## 🔍 Technical Verification

### Check Browser Console
Open DevTools (F12) → Console tab

**Expected logs:**
```
ChatInterface: Chat changed, syncing from context chat-xxx
MessageList rendering with messages: Array(2)
Total messages: 2
User messages count: 1
Assistant messages count: 1
```

**Unexpected (these would indicate problems):**
```
❌ "localMessages is empty"
❌ "currentChat is undefined"
❌ "Chat changed but no messages"
```

### Check LocalStorage
In Console, run:
```javascript
// View all stored chats
console.table(JSON.parse(localStorage.getItem('healthcare_chats')))

// View current chat ID
console.log('Current Chat:', localStorage.getItem('healthcare_current_chat_id'))

// Check specific chat
const chats = JSON.parse(localStorage.getItem('healthcare_chats'))
console.table(chats[0].messages)
```

**Expected:**
- Multiple chat objects with IDs
- Each chat has array of messages
- Messages have `role` and `content` fields
- Assistant messages may have `sourceUrl`

### Check Network Tab
1. Open DevTools → Network tab
2. Refresh page (F5)
3. Filter by "healthcare_"

**Expected:**
- No API calls to /api/generate on page load
- Only localStorage operations
- API calls only when user sends new message

---

## 🧪 Edge Case Testing

### Test 1: Browser Close & Reopen
```
1. Create a chat with messages
2. Close browser completely (not just tab)
3. Reopen browser
4. Go to http://localhost:5173
5. ✅ Chat should appear with all messages
```

### Test 2: Hard Refresh
```
1. Create a chat with messages
2. Press Ctrl+F5 (hard refresh, clears cache)
3. ✅ Messages should still appear
```

### Test 3: Clear Some Cache
```
1. Create a chat
2. DevTools → Application → LocalStorage
3. Clear everything EXCEPT healthcare_chats
4. Refresh page
5. ✅ Messages should still appear
```

### Test 4: Multiple Tabs
```
1. Create a chat in Tab A
2. Open http://localhost:5173 in Tab B
3. Chat appears in Tab B
4. Ask question in Tab B
5. Go back to Tab A
6. Refresh Tab A
7. ✅ New question appears in Tab A
```

### Test 5: Switch Chats Quickly
```
1. Create Chat 1 with messages
2. Create Chat 2 with messages
3. Quickly click between them
4. ✅ No messages should mix up
5. ✅ Each chat shows correct messages
```

---

## 📊 Success Metrics

**All of the following should be TRUE:**

- [ ] User messages persist after refresh
- [ ] AI responses persist after refresh
- [ ] Multiple chats are stored correctly
- [ ] Switching between chats works
- [ ] Chat titles show correctly
- [ ] Source URLs are preserved
- [ ] No console errors
- [ ] localStorage has correct data
- [ ] Browser close/reopen restores chats
- [ ] Hard refresh (Ctrl+F5) preserves messages

---

## ❌ If Something Still Doesn't Work

### Check These:
1. **Browser Console**
   - F12 → Console tab
   - Look for red errors
   - Share any error messages

2. **LocalStorage Contents**
   - F12 → Application → LocalStorage
   - Look for 'healthcare_chats' key
   - Verify it contains valid JSON

3. **Network Issues**
   - Check if AI backend is responding
   - New questions should generate responses
   - Old messages are local (don't hit backend)

4. **Cache Issues**
   - Try Ctrl+F5 (hard refresh)
   - Or Clear browser cache entirely
   - Then reload page

### Debug Info to Collect:
```javascript
// In browser console:
console.log('Stored chats:', localStorage.getItem('healthcare_chats'))
console.log('Current chat ID:', localStorage.getItem('healthcare_current_chat_id'))
console.log('Total chats:', JSON.parse(localStorage.getItem('healthcare_chats') || '[]').length)
```

---

## 📋 What Was Fixed

**Problem:** Messages disappeared on page refresh

**Root Cause:** 
- Messages stored in localStorage but not synced on load
- ChatInterface wasn't syncing after ChatContext loaded from storage

**Solution:**
1. Enhanced ChatContext to set current chat after loading
2. Added message sync in ChatInterface when currentChat updates
3. Better handling of undefined/null cases

**Files Changed:**
- `src/context/ChatContext.jsx` (initialization logic)
- `src/components/ChatInterface.jsx` (synchronization logic)

---

## 📞 Need Help?

If persistence still isn't working:

1. **Check DevTools**
   - F12 → Console for errors
   - F12 → Application → LocalStorage for data
   
2. **Try These Steps**
   - Ctrl+F5 (hard refresh)
   - Clear all localStorage
   - Close browser completely
   - Reopen and test again

3. **Review Logs**
   - Check for "Chat changed, syncing" in console
   - Verify message count matches UI

---

**Test Status:** ✅ **READY TO VERIFY**

**Expected Outcome:** Messages persist through page refresh ✓

**Date:** November 25, 2025
