# SQL Database Chatbot

LangChain-based intelligent database query assistant that supports natural language queries to SQL Server database with complex JOIN support.

## ✨ Features

- 🤖 **Natural Language Queries**: Ask questions in English or Chinese, automatically generate SQL queries
- 🔗 **Complex Query Support**: Support multi-table JOIN, aggregation, filtering and other complex SQL operations
- 🚀 **Multiple Interfaces**: Provides Streamlit and Gradio frontend options
- 🔌 **API Interface**: FastAPI backend, easy to integrate into other systems
- 🛡️ **Secure Read-Only**: Only supports SELECT queries, will not modify data
- 📊 **Table Info Display**: Automatically retrieve database table structure and metadata

## 🏗️ Architecture

```
┌─────────────┐      ┌──────────────┐      ┌────────────────┐
│   Frontend  │ ───> │  FastAPI     │ ───> │  LangChain     │
│ (Streamlit/ │ <─── │  Backend     │ <─── │  SQL Agent     │
│  Gradio)    │      └──────────────┘      └────────────────┘
└─────────────┘                                     │
                                                    ▼
                                            ┌────────────────┐
                                            │  SQL Server    │
                                            │  Database      │
                                            └────────────────┘
```

## 📋 Prerequisites

- Python 3.8+
- SQL Server database
- OpenAI API Key
- ODBC Driver 17 for SQL Server (usually pre-installed on Windows)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create `.env` file with your configuration:

```bash
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4

# Database Configuration
DB_SERVER=ro-sql
DB_NAME=handworkdata
DB_USER=phpuser
DB_PASSWORD=EAPoe!849USA

# API Configuration
API_PORT=8000
```

### 3. Start Backend API Service

```bash
python api_server.py
```

Visit API Documentation: http://localhost:8000/docs

### 4. Start Frontend Interface (Optional)

**Option A: Streamlit** (Recommended)

```bash
python -m streamlit run streamlit_app.py
```

Visit: http://localhost:8501

**Option B: Gradio**

```bash
python gradio_app.py
```

Visit: http://localhost:7860

## 📚 Usage Examples

### Natural Language Query Examples

1. **View Table Information**
   - "What tables are in the database?"
   - "Show structure of all tables"

2. **Simple Queries**
   - "Show first 10 records"
   - "Query all users"

3. **Statistical Queries**
   - "Count records by category"
   - "Calculate total sales"

4. **Complex JOIN Queries**
   - "Query users and their order information"
   - "Count number of employees and average salary by department"
   - "Query customer information who have orders in the last week"

5. **Time Range Queries**
   - "Query orders from the last 7 days"
   - "Show sales data for this month"

### API Usage Examples

**Chat Query**

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"question": "What tables are in the database?"}'
```

**Get Table List**

```bash
curl "http://localhost:8000/tables"
```

**Get Table Relationships**

```bash
curl "http://localhost:8000/tables/relationships"
```

**Health Check**

```bash
curl "http://localhost:8000/health"
```

## 🔧 Project Structure

```
lanchainDemo/
├── config.py              # Configuration file
├── sql_agent_en.py        # LangChain SQL Agent core module (English)
├── api_server.py          # FastAPI backend service (English)
├── streamlit_app.py       # Streamlit frontend interface
├── gradio_app.py          # Gradio frontend interface
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template
└── README_EN.md           # This document
```

## 🎯 Core Functionality

### 1. SQL Agent (`sql_agent_en.py`)

Core class `EnhancedSQLChatAgent`:

```python
from sql_agent_en import ask_db

# Direct usage
answer = ask_db("Query first 10 records from users table")
print(answer)
```

Main methods:
- `ask_db(question)`: Natural language query
- `list_tables()`: Get all table names
- `get_table_info()`: Get table structure information
- `execute_sql(sql)`: Execute SQL directly
- `get_relationships_info()`: Get table relationship documentation

### 2. API Service (`api_server.py`)

Available endpoints:

| Endpoint | Method | Description |
|------|------|------|
| `/` | GET | Root path |
| `/health` | GET | Health check |
| `/chat` | POST | Chat query |
| `/tables` | GET | Get table list |
| `/tables/info` | GET | Get table information |
| `/tables/relationships` | GET | Get table relationships |
| `/sql/execute` | POST | Execute SQL (SELECT only) |

## 📊 Database Schema

### Core Tables

- **Activities**: Activity record table (core fact table)
- **ActivityTypes**: Activity type table
- **Customers**: Customer table
- **Departments**: Department table
- **Employees**: Employee table
- **Jobs**: Job/Order table
- **Trays**: Tray table

### Table Relationships

```
Customers → Jobs → Trays
                 → Activities → Employees
                             → ActivityTypes
                             → Departments
```

See `TABLE_RELATIONSHIPS.md` for detailed relationship documentation.

## ⚙️ Advanced Configuration

### Customize Table Range

In `sql_agent_en.py`:

```python
self.db = SQLDatabase(
    self.engine,
    include_tables=['table1', 'table2'],  # Only include specified tables
    sample_rows_in_table_info=2
)
```

### Adjust Agent Parameters

```python
self.agent_executor = create_sql_agent(
    llm=llm,
    db=self.db,
    agent_type="openai-tools",
    verbose=True,
    max_iterations=20,        # Maximum iterations
    max_execution_time=90,    # Maximum execution time (seconds)
)
```

## 🔒 Security Notes

1. **Read-Only Queries**: API enforces SELECT-only statements
2. **Environment Variables**: Do not commit `.env` file to version control
3. **Database Permissions**: Recommended to use read-only database account
4. **CORS**: Production environment should limit allowed domains

## 🐛 Troubleshooting

### 1. Cannot Connect to Database

**Issue**: `Database connection failed`

**Solution**:
- Check if database server is accessible
- Verify username and password are correct
- Check firewall settings
- Ensure ODBC Driver is installed

### 2. API Service Won't Start

**Issue**: `Address already in use`

**Solution**:
```bash
# Modify port in .env
API_PORT=8001
```

### 3. OpenAI API Error

**Issue**: `API key invalid`

**Solution**:
- Check if API Key in `.env` is correct
- Confirm OpenAI account has sufficient balance
- Check network connection

### 4. Query Timeout

**Issue**: Complex queries timeout

**Solution**:
- Increase `max_execution_time` in `sql_agent_en.py`
- Optimize question description, be more specific
- Check database indexes

## 🚀 Deployment Recommendations

### Development Environment

Use Streamlit or Gradio for quick functionality validation.

### Production Environment

1. **Backend Deployment**:
   ```bash
   # Use gunicorn
   pip install gunicorn
   gunicorn api_server:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

2. **Frontend Integration**:
   - Integrate API into existing Vue/React application
   - Use Nginx reverse proxy
   - Add authentication middleware

3. **Docker Deployment** (Optional):
   ```dockerfile
   FROM python:3.9
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD ["python", "api_server.py"]
   ```

## 📈 Future Extensions

- [ ] Add user authentication and permission control
- [ ] Support query result visualization (charts)
- [ ] Query history and favorites
- [ ] Export query results (Excel/CSV)
- [ ] Support more database types (MySQL, PostgreSQL)
- [ ] Multi-turn dialogue context understanding
- [ ] Query optimization suggestions

## 📝 License

MIT License

## 🤝 Contributing

Issues and Pull Requests are welcome!

## 📧 Contact

For questions, please submit an Issue.

---

**Tech Stack**: LangChain + OpenAI GPT-4 + FastAPI + Streamlit/Gradio + SQL Server

