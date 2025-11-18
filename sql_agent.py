"""
Enhanced LangChain SQL Agent
Includes custom table relationship documentation
"""
import os
from typing import Dict, Any, List
from sqlalchemy import create_engine, text
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent
from langchain_core.callbacks import BaseCallbackHandler
from config import settings

# Set LangSmith environment variables for tracing
if settings.langchain_tracing_v2.lower() == "true":
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_API_KEY"] = settings.langchain_api_key
    os.environ["LANGCHAIN_PROJECT"] = settings.langchain_project
    print(f"🔍 LangSmith tracing enabled - Project: {settings.langchain_project}")
    print(f"   View traces at: https://smith.langchain.com/")


# Callback handler to capture thinking steps
class ThinkingStepsCallback(BaseCallbackHandler):
    """Callback to capture agent thinking steps"""
    
    def __init__(self):
        self.steps = []
        self.current_step = {}
    
    def on_tool_start(self, serialized: Dict, input_str: str, **kwargs) -> None:
        """Called when a tool starts"""
        tool_name = serialized.get("name", "Unknown")
        self.current_step = {
            "action": tool_name,
            "action_input": input_str
        }
    
    def on_tool_end(self, output: str, **kwargs) -> None:
        """Called when a tool ends"""
        if self.current_step:
            self.current_step["observation"] = output[:1000]
            self.steps.append(self.current_step.copy())
            self.current_step = {}
    
    def on_tool_error(self, error: Exception, **kwargs) -> None:
        """Called when a tool errors"""
        if self.current_step:
            self.current_step["observation"] = f"Error: {str(error)}"
            self.steps.append(self.current_step.copy())
            self.current_step = {}


# Table Relationship Documentation
TABLE_RELATIONSHIPS = """
Database Table Relationships (No explicit foreign keys, but following business logic relationships exist):

Core Tables and Relationships:

1. **Customers** (Customer Table)
   - CustomerID: Primary Key
   - Referenced by Jobs table

2. **Jobs** (Job/Order Table)
   - JobID: Primary Key
   - CustomerID: Links to Customers table (Many-to-One)
   - Referenced by Trays and Activities tables

3. **Trays** (Tray Table)
   - TrayID: Primary Key
   - JobID: Links to Jobs table (Many-to-One)
   - Referenced by Activities table

4. **Employees** (Employee Table)
   - EmployeeID: Primary Key
   - Referenced by Activities table

5. **Departments** (Department Table)
   - DepartmentID: Primary Key
   - Referenced by Activities table

6. **ActivityTypes** (Activity Type Table)
   - ActivityTypeID: Primary Key
   - Referenced by Activities table

7. **Activities** (Activity Record Table - Core Fact Table)
   - ActivityID: Primary Key
   - EmployeeID: Links to Employees table (Many-to-One)
   - ActivityTypeID: Links to ActivityTypes table (Many-to-One)
   - DepartmentID: Links to Departments table (Many-to-One)
   - TrayID: Links to Trays table (Many-to-One)
   - JobID: Links to Jobs table (Many-to-One)

Common Query Patterns:

1. Query all jobs for a customer:
   JOIN Customers ON Jobs.CustomerID = Customers.CustomerID

2. Query all trays for a job:
   JOIN Trays ON Trays.JobID = Jobs.JobID

3. Query activity records for an employee:
   JOIN Activities ON Activities.EmployeeID = Employees.EmployeeID

4. Query complete activity information (with employee, type, department):
   FROM Activities
   LEFT JOIN Employees ON Activities.EmployeeID = Employees.EmployeeID
   LEFT JOIN ActivityTypes ON Activities.ActivityTypeID = ActivityTypes.ActivityTypeID
   LEFT JOIN Departments ON Activities.DepartmentID = Departments.DepartmentID

5. Query complete job information (customer, trays, activities):
   FROM Jobs
   LEFT JOIN Customers ON Jobs.CustomerID = Customers.CustomerID
   LEFT JOIN Trays ON Trays.JobID = Jobs.JobID
   LEFT JOIN Activities ON Activities.JobID = Jobs.JobID

Important Field Descriptions:
- DateTime, WorkDate: Activity date and time
- Pieces: Number of pieces
- Homework: Whether this is homework
- Rate: Rate/Price
- Active, InActive: Status flags
"""


class EnhancedSQLChatAgent:
    """Enhanced SQL Chat Agent with table relationship documentation"""
    
    def __init__(self):
        """Initialize SQL Agent"""
        self.engine = None
        self.db = None
        self.agent_executor = None
        self._initialize()
    
    def _initialize(self):
        """Initialize database connection and Agent"""
        try:
            # Create database engine
            print(f"Connecting to database: {settings.db_server}/{settings.db_name}")
            self.engine = create_engine(
                settings.database_url,
                echo=False,
                pool_pre_ping=True,
                pool_recycle=3600
            )
            
            # Test connection
            with self.engine.connect() as conn:
                result = conn.execute(text("SELECT 1"))
                print("Database connection successful!")
            
            # Create LangChain SQLDatabase wrapper
            # Only include core business tables
            self.db = SQLDatabase(
                self.engine,
                include_tables=['Activities', 'ActivityTypes', 'Customers', 
                               'Departments', 'Employees', 'Jobs', 'Trays'],
                sample_rows_in_table_info=2
            )
            
            # Create LLM
            llm = ChatOpenAI(
                model=settings.openai_model,
                temperature=0,
                api_key=settings.openai_api_key
            )
            
            # Create enhanced system prompt
            system_prefix = f"""You are a SQL expert helping users query a SQL Server database.

IMPORTANT SECURITY RULE: You can ONLY generate SELECT queries. Never generate INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, or any other data modification statements.

{TABLE_RELATIONSHIPS}

Query Guidelines:
1. ONLY generate SELECT queries (read-only)
2. Always use TOP N to limit returned rows (default TOP 100)
3. Use meaningful column aliases
4. Use GROUP BY for aggregation queries
5. Use DATEDIFF or direct comparison for date comparisons
6. Use LIKE for string searches
7. Prefer LEFT JOIN to avoid losing data
8. Consider the relationships above when joining tables

CRITICAL: You MUST:
1. Generate an appropriate SQL query
2. Execute the query against the database
3. Return the QUERY RESULTS (not just the SQL statement)
4. Format the results in a clear, readable way for the user

Always complete the full workflow: understand question → generate SQL → execute → return results.
"""
            
            # Create SQL Agent with custom prefix
            self.agent_executor = create_sql_agent(
                llm=llm,
                db=self.db,
                agent_type="openai-tools",
                verbose=True,
                handle_parsing_errors=True,
                max_iterations=20,
                max_execution_time=90,
                prefix=system_prefix,
                return_intermediate_steps=True  # Enable intermediate steps capture
            )
            
            print("Enhanced SQL Agent initialized successfully!")
            print(f"Loaded {len(self.db.get_usable_table_names())} core business tables")
            
        except Exception as e:
            print(f"Initialization failed: {str(e)}")
            # Try pyodbc as fallback
            try:
                print("Attempting connection with pyodbc...")
                self.engine = create_engine(
                    settings.database_url_pyodbc,
                    echo=False,
                    pool_pre_ping=True,
                    pool_recycle=3600
                )
                
                with self.engine.connect() as conn:
                    result = conn.execute(text("SELECT 1"))
                    print("Database connection successful (pyodbc)!")
                
                self.db = SQLDatabase(
                    self.engine,
                    include_tables=['Activities', 'ActivityTypes', 'Customers', 
                                   'Departments', 'Employees', 'Jobs', 'Trays'],
                    sample_rows_in_table_info=2
                )
                
                llm = ChatOpenAI(
                    model=settings.openai_model,
                    temperature=0,
                    api_key=settings.openai_api_key
                )
                
                system_prefix = f"""You are a SQL expert helping users query a SQL Server database.

IMPORTANT SECURITY RULE: You can ONLY generate SELECT queries. Never generate INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, or any other data modification statements.

{TABLE_RELATIONSHIPS}

Query Guidelines:
1. ONLY generate SELECT queries (read-only)
2. Always use TOP N to limit returned rows (default TOP 100)
3. Use meaningful column aliases
4. Use GROUP BY for aggregation queries
5. Use DATEDIFF or direct comparison for date comparisons
6. Use LIKE for string searches
7. Prefer LEFT JOIN to avoid losing data
8. Consider the relationships above when joining tables

CRITICAL: You MUST:
1. Generate an appropriate SQL query
2. Execute the query against the database
3. Return the QUERY RESULTS (not just the SQL statement)
4. Format the results in a clear, readable way for the user

Always complete the full workflow: understand question → generate SQL → execute → return results.
"""
                
                self.agent_executor = create_sql_agent(
                    llm=llm,
                    db=self.db,
                    agent_type="openai-tools",
                    verbose=True,
                    handle_parsing_errors=True,
                    max_iterations=20,
                    max_execution_time=90,
                    prefix=system_prefix,
                    return_intermediate_steps=True  # Enable intermediate steps capture
                )
                
                print("Enhanced SQL Agent initialized successfully (pyodbc)!")
                
            except Exception as e2:
                print(f"All connection attempts failed: {str(e2)}")
                raise
    
    def ask_db(self, question: str) -> str:
        """
        Ask the database a question in natural language
        
        Args:
            question: Natural language question
            
        Returns:
            Query result as string
        """
        try:
            if not self.agent_executor:
                return "Error: SQL Agent not initialized"
            
            print(f"\nReceived question: {question}")
            
            # Execute query
            result = self.agent_executor.invoke({"input": question})
            
            return result.get("output", "No results found")
            
        except Exception as e:
            error_msg = f"Query error: {str(e)}"
            print(error_msg)
            return error_msg
    
    def ask_db_with_steps(self, question: str) -> Dict[str, Any]:
        """
        Ask the database a question and return detailed steps using callback
        
        Args:
            question: Natural language question
            
        Returns:
            Dictionary containing answer and intermediate steps
        """
        try:
            if not self.agent_executor:
                return {
                    "success": False,
                    "error": "SQL Agent not initialized",
                    "steps": [],
                    "answer": "Error: SQL Agent not initialized"
                }
            
            print(f"\nReceived question (with steps): {question}")
            
            # Create callback to capture steps
            callback = ThinkingStepsCallback()
            
            # Execute query with callback
            result = self.agent_executor.invoke(
                {"input": question},
                {"callbacks": [callback]}
            )
            
            # Format captured steps
            steps = []
            for i, step in enumerate(callback.steps, 1):
                step_info = {
                    "step_number": i,
                    "action": step.get("action", "Unknown"),
                    "action_input": step.get("action_input", ""),
                    "observation": step.get("observation", "")
                }
                steps.append(step_info)
            
            print(f"✅ Captured {len(steps)} thinking steps")
            
            answer = result.get("output", "No results found")
            
            return {
                "success": True,
                "question": question,
                "answer": answer,
                "steps": steps,
                "total_steps": len(steps)
            }
            
        except Exception as e:
            error_msg = f"Query error: {str(e)}"
            print(f"ERROR in ask_db_with_steps: {error_msg}")
            import traceback
            traceback.print_exc()
            return {
                "success": False,
                "error": error_msg,
                "question": question,
                "answer": error_msg,
                "steps": []
            }
    
    def get_table_info(self) -> str:
        """Get database table information"""
        try:
            if not self.db:
                return "Database not connected"
            
            return self.db.get_table_info()
            
        except Exception as e:
            return f"Failed to get table info: {str(e)}"
    
    def list_tables(self) -> list:
        """List all table names"""
        try:
            if not self.db:
                return []
            
            return self.db.get_usable_table_names()
            
        except Exception as e:
            print(f"Failed to get table list: {str(e)}")
            return []
    
    def execute_sql(self, sql: str) -> Dict[str, Any]:
        """
        Execute SQL query directly
        
        Args:
            sql: SQL query statement
            
        Returns:
            Query result dictionary
        """
        try:
            if not self.db:
                return {"error": "Database not connected"}
            
            result = self.db.run(sql)
            return {"success": True, "result": result}
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def get_relationships_info(self) -> str:
        """Get table relationship documentation"""
        return TABLE_RELATIONSHIPS


# Global instance
_agent_instance = None


def get_agent() -> EnhancedSQLChatAgent:
    """Get SQL Agent singleton"""
    global _agent_instance
    if _agent_instance is None:
        _agent_instance = EnhancedSQLChatAgent()
    return _agent_instance


# Convenience function
def ask_db(question: str) -> str:
    """
    Convenience function: Ask database a question
    
    Args:
        question: Natural language question
        
    Returns:
        Query result
    """
    agent = get_agent()
    return agent.ask_db(question)


if __name__ == "__main__":
    # Test code
    print("=== Enhanced SQL Agent Test ===\n")
    
    agent = get_agent()
    
    # List all tables
    print("Core tables in database:")
    tables = agent.list_tables()
    for table in tables:
        print(f"  - {table}")
    
    print("\n" + "="*50 + "\n")
    
    # Show relationship documentation
    print("Table Relationship Documentation:")
    print(agent.get_relationships_info())
    
    print("\n" + "="*50 + "\n")
    
    # Example queries
    test_questions = [
        "What are the core business tables?",
        "Show the last 10 activity records with employee names and activity types",
        "Count activities by department",
    ]
    
    for question in test_questions:
        print(f"Question: {question}")
        answer = agent.ask_db(question)
        print(f"Answer: {answer}")
        print("\n" + "="*50 + "\n")

