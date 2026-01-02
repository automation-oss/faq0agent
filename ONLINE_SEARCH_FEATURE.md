# Online Search Fallback Feature Documentation

## Overview
The system now implements a smart search strategy that automatically searches online sources when BillingParadise.com doesn't have relevant content. This ensures users always get answers to their questions, even if they're not directly covered on the BillingParadise website.

## Feature Architecture

### Search Flow Diagram
```
User Question
    ↓
[Healthcare Query Detector]
    ↓
    Yes (Healthcare-related) → Search BillingParadise
    No (General knowledge) → Skip search
    ↓
[BillingParadise Search]
    ↓
Has relevant content? 
    ↓ Yes → Use BillingParadise results (source: 'billingparadise')
    ↓ No → Fallback to Online Search (source: 'external')
    ↓
[Online Search Service]
    ├── Try DuckDuckGo API (free, no auth needed)
    ├── Get instant answers or fallback URLs
    └── Use curated healthcare source URLs
    ↓
[AI Response Generation]
    ├── Use appropriate prompt based on source
    ├── Cite source in response
    └── Connect to BillingParadise solution
```

## Components

### 1. Frontend: aiService.js
**Purpose**: Orchestrates search and AI response generation

**Changes**:
- Added `sourceType` tracking ('billingparadise', 'external', 'none', 'error')
- Passes source information to backend
- Returns source type with response

**Key Function**: `generateAIResponse()`
```javascript
// Now returns:
{
  text: "Response content...",
  sourceUrl: "https://...",
  additionalUrls: [...],
  sourceType: "external"  // NEW - indicates source
}
```

### 2. Frontend: webSearchService.js
**Purpose**: Calls backend search API

**Changes**:
- Now returns source information from backend
- Fallback mock results include source type
- Marked fallbacks as 'fallback' source type

**Key Function**: `searchBillingParadise()`
```javascript
// Now returns:
{
  primaryUrl: "https://...",
  additionalUrls: [...],
  content: "...",
  source: "external"  // NEW - indicates source type
}
```

### 3. Backend: online_search_service.py
**New File** - Handles online searches

**Capabilities**:
- DuckDuckGo instant answer API (free, no auth required)
- Curated healthcare source URLs as fallback
- Fetches and extracts page content
- Returns structured results

**Key Classes**:
```python
class OnlineSearchService:
    # Methods:
    - search_online(query) → Dict with search results
    - _search_duckduckgo(query) → DuckDuckGo results
    - _get_fallback_sources(query) → Curated URLs
    - fetch_page_content(url) → Extracted text
```

**Source Mapping** (fallback if DuckDuckGo fails):
- 'insurance' → healthinsurance.gov, medicareamerica.com
- 'medicare' → medicare.gov, medicaid.gov, ssa.gov
- 'medicaid' → medicaid.gov, healthcare.gov
- 'health' → healthline.com, webmd.com, mayoclinic.org
- 'payment' → aapc.com, ahima.org, mgma.com
- 'provider' → cms.gov, npi.gov, hl7.org

### 4. Backend: search_service.py
**Updated** - Now implements fallback logic

**Logic**:
1. Try BillingParadise search
2. Check if results have meaningful content (>100 chars, valid URL)
3. If not, try online search
4. Return results with source type

**Key Method**: `search(query, use_fallback=True)`
```python
# Returns Dict with:
{
  'primaryUrl': '...',
  'additionalUrls': [...],
  'content': '...',
  'source': 'billingparadise' | 'external' | 'error'
}
```

### 5. Backend: prompt_templates.py
**Updated** - Different prompts for different sources

**New Prompts**:
- `BILLINGPARADISE_CONTEXT_PROMPT` - Uses BP content to build trust
- `EXTERNAL_SOURCE_CONTEXT_PROMPT` - Cites external sources, connects to BP solution
- `SIMPLE_PROMPT` - No context available

**Key Function**: `get_prompt_template(has_context, context_source)`
- Returns appropriate prompt based on source type
- Guides AI to cite sources correctly

### 6. Backend: ollama_service.py
**Updated** - Handles source-specific response generation

**Changes**:
- Added `source_type` parameter to `generate_response()`
- Passes source to prompt template selection
- Better context formatting for external sources

## API Contract

### /api/search Endpoint
**Request**:
```json
{
  "query": "What are the benefits of health insurance?"
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "primaryUrl": "https://www.healthinsurance.gov/",
    "additionalUrls": ["https://...", "https://..."],
    "content": "Extracted page content...",
    "source": "external"
  }
}
```

### /api/generate Endpoint
**Request** (NEW: sourceType parameter):
```json
{
  "message": "What's the difference between HMO and PPO?",
  "category": "General Healthcare Knowledge",
  "history": [...],
  "searchContext": {
    "primaryUrl": "https://...",
    "content": "...",
    "source": "external"
  },
  "sourceType": "external"
}
```

**Response**:
```json
{
  "success": true,
  "data": "AI response with cited sources..."
}
```

## Online Search Sources

### Primary: DuckDuckGo API
- **Endpoint**: https://api.duckduckgo.com
- **Advantages**: 
  - Free (no API key required)
  - Provides instant answers
  - No rate limiting for reasonable usage
  - Returns curated Wikipedia/trusted source snippets

### Secondary: Curated Healthcare URLs
When DuckDuckGo doesn't return instant answers, system uses curated URLs:

**Government Sources**:
- healthinsurance.gov - Official health insurance info
- medicare.gov - Official Medicare information
- medicaid.gov - Official Medicaid information
- cms.gov - Centers for Medicare & Medicaid Services

**Professional Organizations**:
- aapc.com - American Academy of Professional Coders
- ahima.org - American Health Information Management Association
- mgma.com - Medical Group Management Association

**Health Information**:
- healthline.com - Medical and health information
- webmd.com - Health information and tools
- mayoclinic.org - Trusted medical information
- nhs.uk - UK National Health Service

## Response Generation Strategy

### For BillingParadise Content
```
User asks → Find BP content → Use BILLINGPARADISE_CONTEXT_PROMPT
→ AI cites BP specifically → Naturally promote BP services
```

### For External Content
```
User asks → Find BP content → Not relevant → Online search
→ Get external sources → Use EXTERNAL_SOURCE_CONTEXT_PROMPT
→ AI cites external sources → Connect to BP solution
→ Example: "According to Medicare.gov... BillingParadise specializes in..."
```

### For No Context
```
User asks → Not healthcare-related → SIMPLE_PROMPT
→ AI uses general knowledge → Still promote BP solution naturally
```

## Error Handling

### Search Failures
```python
# BillingParadise search fails
→ Try online search
→ Online search fails
→ Return fallback sources and empty content
```

### Empty Results
```python
# BillingParadise returns no content
→ Trigger online search
→ Use online results or fallback URLs
```

### Network Issues
```python
# DuckDuckGo API times out
→ Use curated fallback URLs
→ Return sources without content (AI will use general knowledge)
```

## Example User Flows

### Example 1: Question ON BillingParadise
```
User: "How do you reduce medical billing denials?"
├─ Detected as healthcare query
├─ BillingParadise search: Found content ✓
├─ Source: 'billingparadise'
└─ Response uses BP prompt: 
   "Denials often stem from... BillingParadise specializes in..."
```

### Example 2: Question NOT on BillingParadise
```
User: "What is the difference between HMO and PPO?"
├─ Detected as healthcare query
├─ BillingParadise search: Not enough content ✗
├─ Online search: DuckDuckGo returns answer ✓
├─ Source: 'external'
└─ Response uses external prompt:
   "According to health sources, HMO and PPO are... 
    BillingParadise helps optimize billing for both..."
```

### Example 3: Non-Healthcare Question
```
User: "What's the weather today?"
├─ Not healthcare query → Skip search
├─ Source: 'none'
└─ Response uses simple prompt with general knowledge
```

## Testing the Feature

### Test 1: BillingParadise Content
```
Question: "What is medical coding?"
Expected: Source = 'billingparadise', Uses BP info
```

### Test 2: Online Search Fallback
```
Question: "What are Medicare eligibility requirements?"
Expected: Source = 'external', Uses external source
```

### Test 3: Non-Healthcare
```
Question: "Tell me a joke"
Expected: Source = 'none', AI uses general knowledge
```

### Test 4: Monitor Network Requests
1. Open DevTools → Network tab
2. Send a question
3. Look for POST to `/api/search`
4. Check response includes source type

## Configuration & Customization

### Add More Healthcare Sources
In `online_search_service.py`, expand `_get_fallback_sources()`:
```python
'billing': {
    'primaryUrl': 'https://your-new-source.com/',
    'additionalUrls': [...],
    'content': 'Description...'
}
```

### Change Search Provider
Replace DuckDuckGo with your preferred API in `_search_duckduckgo()`:
- Google Custom Search (requires API key)
- Bing Search API
- SerpAPI (requires API key)

### Adjust Content Length
In `online_search_service.py`:
```python
max_context_length = 3000  # Change from 3000
```

## Performance Impact

- **Search Time**: +200-500ms for online search (when fallback needed)
- **Memory**: Minimal (cache is optional)
- **API Calls**: 
  - Primary: 1 call to BillingParadise
  - Fallback: 1 call to DuckDuckGo (if BP fails)
  - Content: May fetch page if DuckDuckGo returns URL

## Security & Privacy

- **No Authentication Required**: DuckDuckGo API is free and public
- **No User Data Sent**: Only search query (no user info)
- **HTTPS Only**: All external requests use HTTPS
- **Content Sanitization**: HTML stripped, only text extracted
- **User Privacy**: Search queries not logged with user data

## Monitoring & Logging

### Log Statements
```
"Searching online for: {query}"
"Found instant answer from DuckDuckGo"
"Using fallback sources for keyword: {keyword}"
"Online search completed. Primary URL: {url}"
```

### Metrics to Track
- How often fallback is triggered (indicates BP coverage gaps)
- Which keywords trigger online search most
- Response times for searches
- Failed searches vs successful

## Future Enhancements

1. **Caching**: Store frequent searches to reduce API calls
2. **Ranking**: Rank multiple sources by relevance
3. **Citation Formatting**: Better inline citations
4. **Vector Search**: Use embeddings to find similar questions
5. **A/B Testing**: Compare BP-only vs hybrid search
6. **Analytics**: Track which sources are most helpful

## Troubleshooting

### Problem: Always gets online search results
- Check BillingParadise has content for the topic
- Verify scraper is working (check logs)
- Check content length (>100 chars required)

### Problem: No online results either
- Check DuckDuckGo API is accessible
- Verify network/firewall allows external requests
- Check logs for timeout errors
- Fallback sources should still load

### Problem: Wrong source attribution
- Check context_source parameter is passed correctly
- Verify prompt template selection logic
- Check searchContext includes source field

## Additional Resources

- DuckDuckGo API Docs: https://duckduckgo.com/api
- Prompt Engineering Tips: See prompt_templates.py
- Logging: Check backend logs for detailed flow
