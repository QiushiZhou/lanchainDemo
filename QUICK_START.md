# Quick Start Guide

## ✅ System is Ready!

All configuration is complete:
- ✅ `.env` file created
- ✅ OpenAI API Key configured
- ✅ Database connection verified (73 tables)
- ✅ All dependencies installed
- ✅ English version deployed

---

## 🚀 How to Use

### Method 1: Using API Documentation (Recommended - No Frontend Needed)

The API backend is already running!

**Step 1**: Open your browser and visit:
```
http://localhost:8000/docs
```

**Step 2**: Test the `/chat` endpoint:
1. Click on **POST /chat** to expand
2. Click **Try it out** button
3. Enter in Request body:
```json
{
  "question": "What tables are in the database?"
}
```
4. Click **Execute**
5. View the response below

**More Example Questions**:
```json
{"question": "Show the last 10 activity records with employee names"}
{"question": "Count activities by department"}
{"question": "Query all jobs for a specific customer"}
```

---

### Method 2: Using Command Line (PowerShell)

Test directly in PowerShell:

```powershell
$body = @{
    question = "What tables are in the database?"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method Post -Body $body -ContentType "application/json"
```

---

### Method 3: Using Python Script

Create a test file `test_chat.py`:

```python
import requests

def ask(question):
    response = requests.post(
        "http://localhost:8000/chat",
        json={"question": question}
    )
    result = response.json()
    print(f"\nQuestion: {result['question']}")
    print(f"Answer: {result['answer']}\n")

# Test queries
ask("What tables are in the database?")
ask("Show the last 10 activities with employee names and activity types")
ask("Count activities by department this month")
```

Run:
```bash
python test_chat.py
```

---

## 📊 Your Database Information

- **Server**: ro-sql
- **Database**: handworkdata  
- **Table Count**: 73 tables
- **Core Tables**: Activities, ActivityTypes, Customers, Departments, Employees, Jobs, Trays
- **Status**: ✅ Connected

---

## 💡 Example Questions

### Basic Queries

```
1. "What tables are in the database?"
2. "Show structure of the Employees table"
3. "Count total records in each table"
```

### Business Queries

```
1. "Show the last 10 activity records"
2. "Query activities for employee John Smith"
3. "Count activities by department"
4. "Show jobs for customer ABC"
5. "Query tray information for job J123"
```

### Complex JOIN Queries

```
1. "Show activity records with employee names and activity types"
2. "Query jobs with customer information and tray counts"
3. "Count total pieces by employee and department"
4. "Show employees with the most activities in the last 7 days"
```

### Time-Based Queries

```
1. "Show activities from the last 7 days"
2. "Count activities by department this month"
3. "Query jobs created this year"
```

---

## 📡 Available API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/health` | GET | Health check |
| `/chat` | POST | Natural language query (Main) |
| `/tables` | GET | List all tables |
| `/tables/info` | GET | Get table structure |
| `/tables/relationships` | GET | Get table relationships |
| `/sql/execute` | POST | Execute SQL directly (SELECT only) |

---

## 🎯 Tips for Better Results

### 1. Be Specific

❌ Bad: "Show data"  
✅ Good: "Show the last 10 records from Activities table"

### 2. Specify Time Ranges

❌ Bad: "Show activities"  
✅ Good: "Show activities from the last 7 days"

### 3. Mention Table Names

❌ Bad: "Count records"  
✅ Good: "Count records in each department"

### 4. Use Limits

❌ Bad: "Show all activities"  
✅ Good: "Show the last 100 activities"

---

## 📚 Documentation

- **Complete Documentation**: `README_EN.md`
- **Table Relationships**: `TABLE_RELATIONSHIPS.md`
- **Architecture**: `ARCHITECTURE.md`

---

## 🔧 API Testing Tools

### Using curl

```bash
# Health check
curl http://localhost:8000/health

# Chat query
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"question": "What tables are in the database?"}'

# Get table list
curl http://localhost:8000/tables

# Get table relationships
curl http://localhost:8000/tables/relationships
```

### Using Postman

1. Create new POST request
2. URL: `http://localhost:8000/chat`
3. Headers: `Content-Type: application/json`
4. Body (raw JSON):
```json
{
  "question": "Show the last 10 activities with employee names"
}
```

---

## ❓ Common Issues

### Q: How to see generated SQL?

**A**: Check the terminal window where `api_server.py` is running. It shows:
- Natural language question
- Generated SQL query
- Query results
- AI's natural language response

### Q: Query is slow?

**A**: 
1. Add limit conditions (e.g., "Show first 10 records")
2. Narrow time range
3. Check database indexes

### Q: AI misunderstood my question?

**A**: 
1. Use more specific descriptions
2. Mention table names and field names
3. Break complex questions into steps

### Q: Can I modify data?

**A**: No. The system only supports SELECT queries to ensure data safety.

---

## 🎉 You're All Set!

The API is running and ready to use. Start by visiting:

**http://localhost:8000/docs**

Try asking some questions and see the magic happen! 🚀

---

## 📞 Need Help?

- Check terminal logs for detailed information
- Review `TABLE_RELATIONSHIPS.md` for table structure
- Visit `/docs` for interactive API documentation
- All core tables are already understood by the AI

Happy querying! 🎊



