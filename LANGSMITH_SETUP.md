# LangSmith Integration Guide

## 🔍 What is LangSmith?

**LangSmith** is LangChain's official platform for monitoring, debugging, and testing LLM applications. It provides:

- 🎯 **Real-time Tracing**: See every step of your agent's reasoning
- 📊 **Performance Metrics**: Track latency, token usage, and costs
- 🐛 **Debugging Tools**: Identify and fix issues quickly
- 📈 **Analytics Dashboard**: Visualize patterns and trends
- 🧪 **Testing Suite**: Create and run test cases

**Official Website**: https://smith.langchain.com/

---

## 🚀 Quick Start

### Step 1: Get LangSmith API Key

1. Visit: https://smith.langchain.com/
2. Sign up or log in (free tier available)
3. Go to **Settings** → **API Keys**
4. Click **Create API Key**
5. Copy your API key

### Step 2: Install Dependencies

```bash
pip install langsmith
```

Or reinstall all requirements:
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables

Update your `.env` file:

```env
# Enable LangSmith tracing
LANGCHAIN_TRACING_V2=true

# Your LangSmith API key
LANGCHAIN_API_KEY=ls_xxxxxxxxxxxxxxxxxxxxx

# Project name (optional, default: sql-chatbot)
LANGCHAIN_PROJECT=sql-chatbot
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

---

## 📊 What You'll See in LangSmith

### Trace Details

Every query will show:

1. **Input**: User's natural language question
2. **Steps**:
   - Tool calls (sql_db_list_tables, sql_db_query, etc.)
   - LLM prompts and responses
   - SQL queries generated
   - Query results
3. **Output**: Final answer to user
4. **Metadata**:
   - Duration of each step
   - Token usage
   - Model used
   - Timestamps

### Example Trace View

```
Run Tree
└─ SQL Chat Agent
   ├─ LLM Call (System Prompt)
   │  └─ Duration: 450ms, Tokens: 120
   ├─ Tool: sql_db_list_tables
   │  └─ Result: Activities, Employees, Jobs...
   ├─ Tool: sql_db_schema
   │  └─ Duration: 200ms
   │  └─ Result: Table structure...
   ├─ Tool: sql_db_query
   │  └─ SQL: SELECT TOP 10...
   │  └─ Duration: 850ms
   │  └─ Result: Query results...
   └─ Final Answer
      └─ The last 10 activities show...
```

---

## 🎯 Use Cases

### 1. Debugging Queries

**Problem**: User asks "Show employee activities" but gets wrong results

**Solution**: 
1. Open LangSmith trace
2. See which SQL was generated
3. Check if correct tables were queried
4. Identify where logic went wrong

### 2. Performance Optimization

**Problem**: Some queries are slow

**Solution**:
1. View all traces in LangSmith
2. Sort by duration
3. Identify slow steps
4. Optimize SQL queries or add indexes

### 3. Token Usage Tracking

**Problem**: Need to monitor OpenAI costs

**Solution**:
1. LangSmith shows token count for each query
2. View aggregated statistics
3. Identify expensive queries
4. Optimize prompts

### 4. Testing and Validation

**Problem**: Need to ensure queries work correctly

**Solution**:
1. Create test datasets in LangSmith
2. Run queries against test data
3. Compare outputs
4. Automated regression testing

---

## 📸 LangSmith UI Overview

### Traces Page

- **List View**: All your queries with timestamps
- **Filters**: By status, duration, model, etc.
- **Search**: Find specific queries
- **Comparison**: Compare multiple runs

### Trace Detail Page

- **Run Tree**: Visual hierarchy of steps
- **Timeline**: See when each step executed
- **Inputs/Outputs**: Full data at each step
- **Metadata**: Performance metrics
- **Feedback**: Add notes and ratings

### Dashboard

- **Charts**: Query volume over time
- **Statistics**: Average latency, token usage
- **Errors**: Failed queries and reasons
- **Trends**: Performance improvements

---

## 🔧 Advanced Configuration

### Custom Tags

Tag queries for better organization:

```python
# In your code (optional enhancement)
from langsmith import Client

client = Client()
client.create_run(
    name="sql_query",
    tags=["production", "analytics", "urgent"]
)
```

### Sampling

Only trace a percentage of queries:

```env
# Trace 50% of queries
LANGCHAIN_TRACING_SAMPLING_RATE=0.5
```

### Custom Projects

Organize by environment:

```env
# Development
LANGCHAIN_PROJECT=sql-chatbot-dev

# Production
LANGCHAIN_PROJECT=sql-chatbot-prod
```

---

## 🆚 Streamlit vs LangSmith

### Streamlit "Show Thinking Process"

**Pros**:
- ✅ Built-in, no external service
- ✅ Real-time display in UI
- ✅ No additional cost
- ✅ Good for end users

**Cons**:
- ❌ Limited to current session
- ❌ No historical data
- ❌ No analytics
- ❌ No performance metrics

### LangSmith

**Pros**:
- ✅ Persistent history
- ✅ Advanced analytics
- ✅ Performance metrics
- ✅ Team collaboration
- ✅ Automated testing
- ✅ API for programmatic access

**Cons**:
- ❌ Requires external service
- ❌ Free tier limits
- ❌ Additional setup

### Recommendation

**Use Both!**
- **Streamlit** for end-user transparency
- **LangSmith** for development and debugging

---

## 💡 Best Practices

### 1. Development

```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=sql-chatbot-dev
```

Trace everything during development to:
- Debug issues
- Understand agent behavior
- Optimize performance

### 2. Production

```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=sql-chatbot-prod
LANGCHAIN_TRACING_SAMPLING_RATE=0.1  # Trace 10%
```

Sample traces in production to:
- Monitor health
- Track performance trends
- Investigate issues

### 3. Privacy

LangSmith stores:
- Prompts
- Responses
- SQL queries
- Results

**For sensitive data**:
- Use on-premise LangSmith (enterprise)
- Disable tracing in production
- Implement data masking

---

## 🐛 Troubleshooting

### Traces Not Appearing

**Check**:
1. Is `LANGCHAIN_TRACING_V2=true`?
2. Is API key correct?
3. Is internet connection working?
4. Check API server logs for errors

**Test Connection**:
```python
from langsmith import Client
client = Client()
print(client.list_projects())  # Should list your projects
```

### API Key Issues

**Error**: "Authentication failed"

**Solution**:
1. Verify API key in `.env`
2. Check no extra spaces
3. Regenerate key if needed

### Performance Impact

**Question**: Does tracing slow down queries?

**Answer**: 
- Minimal impact (~10-50ms per query)
- Asynchronous upload
- Can disable in production if needed

---

## 📚 Resources

- **Official Docs**: https://docs.smith.langchain.com/
- **Python SDK**: https://github.com/langchain-ai/langsmith-sdk
- **Tutorials**: https://python.langchain.com/docs/langsmith/
- **Community**: https://github.com/langchain-ai/langchain/discussions

---

## 🎓 Example: Viewing a Trace

### 1. Run a Query

```bash
# With LangSmith enabled
python api_server.py
```

In Streamlit or via API:
```
"Show the last 10 activities with employee names"
```

### 2. View in LangSmith

1. Open: https://smith.langchain.com/
2. Click **Projects** → **sql-chatbot**
3. See your query in the list
4. Click to view details

### 3. Analyze

- **Duration**: How long did it take?
- **Steps**: What tools were called?
- **SQL**: What query was generated?
- **Tokens**: How many tokens used?
- **Result**: Was it correct?

### 4. Improve

Based on trace:
- Optimize slow SQL queries
- Refine system prompts
- Add better table descriptions
- Cache frequent queries

---

## 🔒 Security Notes

### Data Privacy

LangSmith stores:
- ✅ Query patterns (helpful)
- ✅ SQL structure (helpful)
- ⚠️ Actual data results (may contain sensitive info)

### Recommendations

1. **Review data** sent to LangSmith
2. **Use sampling** to limit exposure
3. **Mask sensitive fields** if needed
4. **Use enterprise plan** for on-premise hosting

---

## ✅ Quick Checklist

- [ ] Sign up for LangSmith account
- [ ] Get API key
- [ ] Add to `.env` file
- [ ] Install `langsmith` package
- [ ] Restart API server
- [ ] Test a query
- [ ] View trace in LangSmith dashboard
- [ ] Explore different views and metrics

---

## 🎉 Next Steps

Once LangSmith is configured:

1. **Explore the Dashboard** - Get familiar with the UI
2. **Run Test Queries** - See how different questions trace
3. **Set Up Alerts** - Get notified of errors
4. **Create Datasets** - Build test suites
5. **Analyze Patterns** - Improve your prompts

Happy Tracing! 🚀



