# How to See AI Thinking Process

## 🎯 Two Ways to View Agent's Thinking

---

## Method 1: Streamlit UI (Simple - Already Built In!)

### Step 1: Look at the Sidebar

In your Streamlit interface (left side), you should see:

```
🧠 Display Options
☐ Show AI Thinking Process
   Display step-by-step reasoning and SQL queries
```

### Step 2: Check the Box

Click on the checkbox to enable it:

```
🧠 Display Options
☑ Show AI Thinking Process  ← CHECK THIS!
   Display step-by-step reasoning and SQL queries
```

### Step 3: Ask a Question

Now when you ask a question, you'll see an expandable section:

```
🧠 AI Thinking Process (click to expand)
Total steps: 3

Step 1: sql_db_list_tables
[Shows tables found]

Step 2: sql_db_schema
[Shows table structure]

Step 3: sql_db_query
┌───────────────────────┐
│ SELECT TOP 10         │
│   a.ActivityID,       │
│   e.FirstName + ' ... │
│ FROM Activities a     │
│ LEFT JOIN ...         │
└───────────────────────┘
[Shows query results]

### Final Answer
[AI's answer]
```

---

## Method 2: LangSmith (Professional - Recommended!)

LangSmith is LangChain's official monitoring platform - much more powerful!

### Step 1: Get API Key

1. Go to: https://smith.langchain.com/
2. Sign up (FREE tier available)
3. Go to Settings → API Keys
4. Create new API key
5. Copy it

### Step 2: Update `.env` File

Add these lines to your `.env` file:

```env
# LangSmith Configuration
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls_your_api_key_here
LANGCHAIN_PROJECT=sql-chatbot
```

### Step 3: Install LangSmith

```bash
pip install langsmith
```

Or:
```bash
pip install -r requirements.txt
```

### Step 4: Restart API Server

```bash
python api_server.py
```

You should see:
```
🔍 LangSmith tracing enabled - Project: sql-chatbot
   View traces at: https://smith.langchain.com/
```

### Step 5: Ask Questions

Use Streamlit or API as normal.

### Step 6: View in LangSmith

1. Open: https://smith.langchain.com/
2. Click your project: **sql-chatbot**
3. See all your queries with full traces!

---

## 📊 What LangSmith Shows You

### Run Tree View
```
SQL Chat Agent (Total: 2.3s)
├─ System Prompt (0.1s)
│  └─ Tokens: 450 input, 0 output
├─ Tool: sql_db_list_tables (0.3s)
│  └─ Found: Activities, Employees, Jobs, Trays...
├─ Tool: sql_db_schema (0.4s)
│  └─ Retrieved schema for Activities, Employees
├─ LLM: Generate SQL (0.5s)
│  └─ Tokens: 890 input, 120 output
├─ Tool: sql_db_query (1.0s)
│  └─ SQL: SELECT TOP 10 a.ActivityID, e.FirstName...
│  └─ Result: 10 rows returned
└─ Final Response (0.1s)
   └─ Tokens: 200 input, 150 output
```

### Plus:
- 📈 **Performance Metrics**: See which steps are slow
- 💰 **Cost Tracking**: Token usage and estimated cost
- 📝 **Full History**: Every query saved
- 🔍 **Search & Filter**: Find specific queries
- 📊 **Analytics**: Charts and trends
- 🐛 **Error Tracking**: Identify failing queries

---

## 🆚 Comparison

| Feature | Streamlit UI | LangSmith |
|---------|-------------|-----------|
| Real-time display | ✅ Yes | ✅ Yes |
| Historical data | ❌ No | ✅ Yes |
| Performance metrics | ❌ No | ✅ Yes |
| Cost tracking | ❌ No | ✅ Yes |
| Search & filter | ❌ No | ✅ Yes |
| Team sharing | ❌ No | ✅ Yes |
| Setup complexity | ✅ Simple | ⚠️ Medium |
| Cost | ✅ Free | ✅ Free tier |

---

## 💡 Recommendation

**Use BOTH!**

- **Streamlit checkbox**: For end users to see what's happening
- **LangSmith**: For developers to debug and optimize

---

## 🐛 Troubleshooting

### Problem: Checkbox doesn't appear

**Solution**: 
1. Refresh browser
2. Check you're running latest `streamlit_app.py`
3. Restart Streamlit

### Problem: LangSmith not working

**Check**:
1. Is `LANGCHAIN_TRACING_V2=true` in `.env`?
2. Is API key correct?
3. Did you restart API server?
4. Check terminal for error messages

### Problem: Traces not appearing in LangSmith

**Wait**: 
- Traces can take 5-10 seconds to appear
- Refresh the LangSmith page
- Check internet connection

---

## 📚 Learn More

- **Streamlit Setup**: Already done! Just check the box
- **LangSmith Setup**: See `LANGSMITH_SETUP.md` for detailed guide
- **LangSmith Docs**: https://docs.smith.langchain.com/

---

## ✅ Quick Start Checklist

### For Streamlit (1 minute)
- [ ] Open Streamlit
- [ ] Find sidebar
- [ ] Check "Show AI Thinking Process"
- [ ] Ask a question
- [ ] See the steps!

### For LangSmith (5 minutes)
- [ ] Sign up at smith.langchain.com
- [ ] Get API key
- [ ] Add to `.env` file
- [ ] Restart API server
- [ ] Ask a question
- [ ] View trace in LangSmith

---

That's it! Now you can see exactly how the AI agent thinks! 🧠✨



