# Online Search Fallback - Complete Testing Guide

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    User Question                            │
└────────────┬──────────────────────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────────────────────────┐
│        Is it a Healthcare Question?                         │
│   (Check keywords: billing, insurance, coding, etc.)        │
└────────┬──────────────────────────────────┬────────────────┘
         │ YES                              │ NO
         ▼                                  ▼
    ┌─────────────┐               ┌──────────────────────┐
    │Search BP    │               │Use General Knowledge │
    │source:     │               │source: 'none'        │
    │'BP' or     │               │(No web search)       │
    │'external'  │               └──────────────────────┘
    └──────┬──────┘
           │
           ▼
    ┌─────────────────────┐
    │Found good BP        │
    │content?             │
    │(>100 chars + URL)   │
    └──┬─────────────┬────┘
   YES │             │ NO
       ▼             ▼
   [BP Content]  [Online Search]
   source:BP    ├─ DuckDuckGo API
   source:BP    ├─ Curated URLs
                └─ Fallback sources
                   source: external
       │             │
       └─────┬───────┘
             ▼
    ┌──────────────────────┐
    │Select Prompt Template│
    │Based on Source       │
    └──────────┬───────────┘
               ▼
    ┌──────────────────────┐
    │AI Generates Response │
    │Cites Source          │
    │Promotes BP naturally │
    └──────────┬───────────┘
               ▼
    ┌──────────────────────┐
    │Return to User        │
    │+ Source URL          │
    │+ Source Type         │
    └──────────────────────┘
```

## Test Suite

### Test Group 1: BillingParadise Content (Should use BP source)

#### Test 1.1: Medical Coding Question
```
Category: Medical Coding
Question: "What is ICD-10 coding?"
Expected:
  ✓ Response discusses ICD-10 specifics
  ✓ Source Type: 'billingparadise' 
  ✓ References BillingParadise expertise
  ✓ Offers next steps (demo, consultation)
```

#### Test 1.2: RCM Question
```
Category: Healthcare RCM
Question: "How can we improve our revenue cycle?"
Expected:
  ✓ Discusses RCM optimization
  ✓ Source Type: 'billingparadise'
  ✓ Mentions BillingParadise solutions
  ✓ Specific numbers/case studies if available
```

#### Test 1.3: Denial Management
```
Category: Claims & Denials
Question: "What's the best way to handle claim denials?"
Expected:
  ✓ Expert denial management advice
  ✓ Source Type: 'billingparadise'
  ✓ References BP expertise
  ✓ Mentions 40% reduction statistic
```

### Test Group 2: Online Search Fallback (Should search online)

#### Test 2.1: Healthcare Insurance (Not BP content)
```
Category: General Healthcare Knowledge
Question: "What's the difference between HMO and PPO?"
Expected:
  ✓ Clear HMO vs PPO explanation
  ✓ Source Type: 'external'
  ✓ Cites external source (Medicare, healthline, etc.)
  ✓ Links to external resource URL
  ✓ Naturally connects to BP solution
```

#### Test 2.2: Medicare Information
```
Category: Career Guidance
Question: "What are Medicare eligibility requirements?"
Expected:
  ✓ Accurate Medicare eligibility info
  ✓ Source Type: 'external'
  ✓ Primary URL points to official source
  ✓ Cites Medicare.gov in response
  ✓ Suggests BP can help optimize Medicare billing
```

#### Test 2.3: General Health Information
```
Category: General Healthcare Knowledge
Question: "What are common healthcare compliance issues?"
Expected:
  ✓ Relevant compliance information
  ✓ Source Type: 'external' (if online search needed)
  ✓ URLs point to healthcare authority sources
  ✓ Response acknowledges external source
  ✓ BP positioned as compliance solution
```

### Test Group 3: Non-Healthcare Questions (No search)

#### Test 3.1: Non-Healthcare Query
```
Question: "What's the capital of France?"
Expected:
  ✓ Provides answer using general knowledge
  ✓ Source Type: 'none'
  ✓ No search request made
  ✓ Still mentions BillingParadise naturally
  ✓ Redirects to healthcare topics
```

#### Test 3.2: Programming Question
```
Question: "How do I write a loop in Python?"
Expected:
  ✓ Explains Python loops
  ✓ Source Type: 'none'
  ✓ Friendly response
  ✓ Suggests healthcare IT solutions from BP
```

### Test Group 4: Network & API Verification

#### Test 4.1: Check API Requests
```
Steps:
1. Open DevTools (F12)
2. Go to Network tab
3. Clear all requests
4. Send question: "What are health insurance deductibles?"
5. Look for new requests

Expected:
  ✓ POST to /api/search (search request)
  ✓ POST to /api/generate (AI request)
  ✓ Both return status 200
  ✓ Search response includes 'source' field
```

#### Test 4.2: Check Response Payload
```
Steps:
1. Open Network tab
2. Click on /api/search request
3. Go to Response tab
4. Look at JSON structure

Expected:
  ✓ Contains 'success': true
  ✓ Contains 'data' object with:
    - 'primaryUrl'
    - 'additionalUrls'
    - 'content'
    - 'source' (NEW - 'billingparadise', 'external', etc.)
```

#### Test 4.3: Check Console Logs
```
Steps:
1. Open DevTools (F12)
2. Go to Console tab
3. Send a question
4. Look for log messages

Expected:
  ✓ "AI Service Response: {...}"
  ✓ "Source Type: {type}"
  ✓ No error messages
  ✓ May see info: "Search found results"
```

### Test Group 5: Source Attribution

#### Test 5.1: BillingParadise Attribution
```
Steps:
1. Ask about medical coding
2. Read the AI response carefully
3. Look for:
   - Specific BillingParadise mentions
   - References to BP expertise
   - Call-to-action (demo, consultation)

Expected:
  ✓ Response clearly comes from BP knowledge
  ✓ Confident recommendations
  ✓ Natural promotion
```

#### Test 5.2: External Source Attribution
```
Steps:
1. Ask about Medicare benefits
2. Read the AI response
3. Look for citations like:
   - "According to Medicare.gov..."
   - "Healthcare.gov states..."
   - "Healthline reports..."

Expected:
  ✓ External source explicitly mentioned
  ✓ Credible source names used
  ✓ BP connection still natural
```

### Test Group 6: Message Persistence (Already fixed)

#### Test 6.1: Save/Restore Messages
```
Steps:
1. Send question about insurance
2. Get response about HMO/PPO
3. Refresh page (Ctrl+R)
4. Check message is still there

Expected:
  ✓ Your question visible
  ✓ AI response visible
  ✓ Source URL saved in message
  ✓ Chat history maintained
```

#### Test 6.2: Multiple Messages
```
Steps:
1. Send 3 questions
2. Get 3 responses
3. Refresh page

Expected:
  ✓ All 6 messages still visible
  ✓ Correct order maintained
  ✓ All source types tracked correctly
```

### Test Group 7: Error Handling

#### Test 7.1: Network Failure Simulation
```
Steps:
1. Open DevTools → Network tab
2. Set throttling to "Offline"
3. Try to send message
4. Observe response

Expected:
  ✓ Graceful error message
  ✓ Fallback response provided
  ✓ No crash/hang
  ✓ User can retry
```

#### Test 7.2: Slow Network
```
Steps:
1. Open DevTools → Network
2. Set throttling to "Slow 3G"
3. Send message
4. Wait for response

Expected:
  ✓ Response eventually arrives
  ✓ Typing indicator shows progress
  ✓ No timeout errors
  ✓ Response quality not affected
```

### Test Group 8: Source Type Verification

#### Test 8.1: Check Source in Chat
```
Steps:
1. Open Browser DevTools
2. Go to Application → Storage → Local Storage
3. Click on http://localhost:5174
4. Find 'healthcare_chats' key
5. Expand and look at saved messages

Expected:
  ✓ Each message has role: 'user' or 'assistant'
  ✓ Messages have content field
  ✓ sourceType stored with context
  ✓ URLs stored with responses
```

#### Test 8.2: Verify Source Type Param
```
Steps:
1. Network tab → Find /api/generate request
2. Go to Request → Payload section
3. Look for 'sourceType' field

Expected:
  ✓ Shows 'billingparadise', 'external', or 'none'
  ✓ Matches expected source
  ✓ Properly formatted
```

## Manual Test Scenarios

### Scenario A: Complete User Journey (BP Content)
```
1. Open app
2. Select "Medical Coding" category
3. Ask: "What certifications should I get for medical coding?"
4. Observe response
5. Refresh page
6. Verify message persisted
7. Ask follow-up: "What is CPT coding?"
8. Check both questions answered
```

### Scenario B: Complete User Journey (Online Search)
```
1. Open app
2. Select "Insurance Options" category
3. Ask: "What is a healthcare deductible?"
4. Observe response (likely external source)
5. Click source URL to verify
6. Refresh and verify persistence
7. Ask: "Compare deductibles across plan types"
8. Check all responses are comprehensive
```

### Scenario C: Mixed Content
```
1. Ask BP-content question: "How do I reduce denial rates?"
2. Observe BP source and expertise
3. Ask non-BP question: "What is HIPAA?"
4. Observe external source search
5. Ask non-healthcare: "Tell a joke about billing"
6. Observe general knowledge without search
7. Verify all three response types different
```

## Monitoring Checklist

### Pre-Launch Checks
- [ ] All files compile without errors
- [ ] No console errors on page load
- [ ] Dev server running on http://localhost:5174
- [ ] Backend API accessible
- [ ] Search endpoint working (/api/search)
- [ ] Generate endpoint working (/api/generate)

### During Testing
- [ ] Network requests complete successfully
- [ ] Response times acceptable (<5 seconds)
- [ ] Messages display correctly
- [ ] Source attribution clear
- [ ] No duplicate requests
- [ ] Proper error handling

### Post-Test Analysis
- [ ] Record which sources were used
- [ ] Note any unexpected behaviors
- [ ] Check response quality
- [ ] Verify source citations are accurate
- [ ] Confirm BP promotion is natural

## Performance Benchmarks

### Expected Response Times
- **BP Content Found**: 1-2 seconds
- **Online Search Fallback**: 2-4 seconds (additional DuckDuckGo call)
- **Error/Fallback**: <1 second (uses cached data)

### Success Rates
- **Healthcare Questions**: 90%+ get answer
- **Online Fallback**: Should work 80%+ of time
- **Overall**: 95%+ of questions answered

## Logs to Check

### Frontend Logs (Browser Console)
```
✓ "AI Service Response: {...}"
✓ "Source Type: external"
✓ No errors with "Search error" or "Error details"
```

### Backend Logs (Terminal)
```
✓ "Searching for: {query}"
✓ "Search completed. Primary URL: {url}"
✓ "Generating response for category: {category}"
✓ "Response generated: {length} characters"
```

## Troubleshooting Issues

### Issue: Always gets 'none' source type
- **Check**: Is the question healthcare-related?
- **Solution**: Try keywords like "billing", "coding", "insurance"

### Issue: No response from online search
- **Check**: Is DuckDuckGo API accessible?
- **Check**: Network tab for /api/search status
- **Solution**: Check internet connection, retry

### Issue: Wrong source attribution
- **Check**: Source type in response payload
- **Check**: Search context includes 'source' field
- **Solution**: Verify online_search_service is returning source

### Issue: Very slow responses
- **Check**: Network throttling in DevTools
- **Check**: DuckDuckGo API latency
- **Solution**: May need to cache results or switch providers

## Sign-Off Checklist

Before considering implementation complete:

- [ ] Test Group 1 (BP Content) - All pass
- [ ] Test Group 2 (Online Search) - All pass
- [ ] Test Group 3 (Non-Healthcare) - All pass
- [ ] Test Group 4 (Network & API) - All pass
- [ ] Test Group 5 (Attribution) - All pass
- [ ] Test Group 6 (Persistence) - All pass
- [ ] Test Group 7 (Error Handling) - All pass
- [ ] Test Group 8 (Source Verification) - All pass
- [ ] All Scenarios (A, B, C) - All pass
- [ ] Performance acceptable
- [ ] Logs show proper flow
- [ ] No unexpected behavior
- [ ] Documentation complete

## Next Steps After Testing

1. ✅ **Test Completion**: Run full test suite
2. ✅ **Fix Issues**: Address any failures
3. ✅ **Performance**: Monitor response times
4. ✅ **User Feedback**: Gather initial feedback
5. ✅ **Optimization**: Cache frequent searches
6. ✅ **Analytics**: Track source usage
7. ✅ **Scaling**: Consider deployment strategy

## Questions?

See documentation files:
- `ONLINE_SEARCH_FEATURE.md` - Full technical documentation
- `ONLINE_SEARCH_IMPLEMENTATION.md` - Implementation summary
- Backend logs for detailed debugging
