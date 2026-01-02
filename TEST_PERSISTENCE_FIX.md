# Testing the Chat Persistence Fix

## Quick Test Steps

### Test 1: Send Message and Refresh
1. Open http://localhost:5174/
2. Click on any healthcare category (e.g., "Insurance Options")
3. Type a message: "What are the benefits of health insurance?"
4. Wait for the AI response
5. **Press F5 or Ctrl+R to refresh the page**
6. ✅ **PASS**: Both your message and the AI response should still be visible
7. ✅ **FAIL**: If your message is missing but AI response is there

### Test 2: Send Multiple Messages
1. From Test 1, send another message: "Tell me more about billing"
2. Wait for AI response
3. Send a third message: "What about payment plans?"
4. Wait for AI response
5. **Refresh the page**
6. ✅ **PASS**: All 3 messages + 3 responses should be visible

### Test 3: Switch Chats and Refresh
1. Click "New Chat"
2. Send message: "Hello in new chat"
3. Wait for response
4. Click the first chat from the sidebar (if visible)
5. You should see the original messages from Test 1
6. **Refresh the page**
7. ✅ **PASS**: You're still on the first chat with its messages
8. Switch to second chat - it should have its message

### Test 4: Close and Reopen Browser Tab
1. Send a message and get a response
2. **Close the browser tab completely**
3. **Open a new tab and navigate to http://localhost:5174/**
4. ✅ **PASS**: The chat should still be there with all messages

### Test 5: Open Developer Tools to Verify localStorage
1. Open the chat and send a message
2. Press F12 to open Developer Tools
3. Go to Application → Storage → Local Storage → http://localhost:5174
4. Look for key `healthcare_chats`
5. Click it and expand the JSON
6. ✅ **PASS**: You should see your message in the "messages" array
7. Verify the structure contains:
   ```json
   {
     "id": "chat-XXXXX",
     "title": "Your message...",
     "category": "Category Name",
     "messages": [
       {"role": "user", "content": "Your message"},
       {"role": "assistant", "content": "AI response"}
     ]
   }
   ```

## What Should Happen (Post-Fix)

### On Message Send:
1. Your message appears immediately (from localMessages state)
2. AI processes and responds
3. Response appears immediately
4. **Both are saved to localStorage** (NEW - this was broken before)

### On Page Refresh:
1. ChatContext useEffect loads from localStorage
2. Chats array is populated with all messages
3. ChatInterface syncs localMessages from currentChat
4. All messages display on screen
5. User can continue the conversation

## Common Issues and Solutions

### Issue: Still missing user messages on refresh
**Solution**: 
- Check browser console (F12) for errors
- Verify localStorage has data: DevTools → Application → Local Storage
- Clear cache: Ctrl+Shift+Delete → Clear browsing data

### Issue: Messages keep disappearing
**Solution**:
- The `addMessage()` function may not be getting the correct chatId
- Check console logs in ChatInterface for the chatId being used
- Verify a chat was created before sending messages

### Issue: Old localStorage data is incorrect
**Solution**:
- Open DevTools → Application → Local Storage → http://localhost:5174
- Right-click `healthcare_chats` → Delete
- Refresh the page
- Start fresh and test again

## How to Monitor During Testing

Add temporary console.log statements to verify the flow:

```javascript
// In addMessage (line ~137)
setChats(prevChats => {
  console.log('addMessage called with chatId:', chatId)
  console.log('Current chats:', prevChats)
  // ... rest of function
  localStorage.setItem('healthcare_chats', JSON.stringify(updatedChats))
  console.log('Saved to localStorage:', updatedChats)
  return updatedChats
})

// In ChatInterface useEffect
useEffect(() => {
  console.log('Message sync: currentChat.messages =', currentChat?.messages)
  // ... rest of effect
}, [currentChatId, currentChat?.messages])
```

## Success Criteria

✅ All 5 tests pass
✅ No error messages in browser console
✅ localStorage has properly formatted JSON with all messages
✅ Switching between chats preserves messages
✅ Page refresh shows all messages
✅ Closing and reopening browser tab shows messages
