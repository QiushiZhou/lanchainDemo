"""
Streamlit Frontend Interface
Provides an easy-to-use chat interface for database queries
"""
import streamlit as st
import requests
from typing import List, Dict
from config import settings


# Page configuration
st.set_page_config(
    page_title="SQL Chatbot",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API base URL
API_BASE_URL = f"http://localhost:{settings.api_port}"


def check_api_health() -> bool:
    """Check if API service is available"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False


def get_tables() -> List[str]:
    """Get all table names"""
    try:
        response = requests.get(f"{API_BASE_URL}/tables", timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data.get("tables", [])
        return []
    except Exception as e:
        st.error(f"Failed to get table list: {str(e)}")
        return []


def get_table_info() -> str:
    """Get table information"""
    try:
        response = requests.get(f"{API_BASE_URL}/tables/info", timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data.get("info", "")
        return ""
    except Exception as e:
        st.error(f"Failed to get table info: {str(e)}")
        return ""


def get_relationships() -> str:
    """Get table relationships"""
    try:
        response = requests.get(f"{API_BASE_URL}/tables/relationships", timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data.get("info", "")
        return ""
    except Exception as e:
        st.error(f"Failed to get relationships: {str(e)}")
        return ""


def ask_question(question: str, show_steps: bool = False) -> Dict:
    """Send question to API"""
    try:
        # Choose endpoint based on show_steps flag
        endpoint = f"{API_BASE_URL}/chat/steps" if show_steps else f"{API_BASE_URL}/chat"
        
        response = requests.post(
            endpoint,
            json={"question": question},
            timeout=60
        )
        if response.status_code == 200:
            return response.json()
        else:
            return {
                "success": False,
                "answer": f"API Error: {response.status_code}",
                "steps": []
            }
    except Exception as e:
        return {
            "success": False,
            "answer": f"Request failed: {str(e)}",
            "steps": []
        }


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "api_available" not in st.session_state:
    st.session_state.api_available = False

if "show_thinking" not in st.session_state:
    st.session_state.show_thinking = False


# Header and description
st.title("💬 SQL Database Chatbot")
st.markdown("""
This is an intelligent database query assistant powered by LangChain. Ask questions in natural language, and the system will automatically generate SQL queries and return results.

**Example Questions:**
- What tables are in the database?
- Show the first 10 records
- Count activities by department
- Query customer orders from the last week
""")

# Sidebar
with st.sidebar:
    st.header("⚙️ System Status")
    
    # Check API status
    if st.button("🔄 Check Connection", use_container_width=True):
        with st.spinner("Checking..."):
            st.session_state.api_available = check_api_health()
    
    # Display status
    if st.session_state.api_available:
        st.success("✅ API Service is Running")
    else:
        st.error("❌ API Service Unavailable")
        st.info(f"Please ensure API service is running: python api_server.py")
    
    st.divider()
    
    # Database information
    st.header("📊 Database Info")
    
    if st.button("📋 View All Tables", use_container_width=True):
        if st.session_state.api_available:
            with st.spinner("Loading..."):
                tables = get_tables()
                if tables:
                    st.success(f"Found {len(tables)} tables:")
                    for table in tables:
                        st.text(f"• {table}")
                else:
                    st.warning("No tables found or unable to connect")
        else:
            st.error("API service unavailable")
    
    if st.button("🔗 View Relationships", use_container_width=True):
        if st.session_state.api_available:
            with st.spinner("Loading..."):
                relationships = get_relationships()
                if relationships:
                    with st.expander("Table Relationships", expanded=True):
                        st.text(relationships)
                else:
                    st.warning("Unable to retrieve relationships")
        else:
            st.error("API service unavailable")
    
    st.divider()
    
    # Quick questions
    st.header("🚀 Quick Questions")
    quick_questions = [
        "What tables are in the database?",
        "Show all table structures",
        "Count total records",
    ]
    
    for q in quick_questions:
        if st.button(q, use_container_width=True):
            # Add to message history
            st.session_state.messages.append({"role": "user", "content": q})
            # Rerun to display
            st.rerun()
    
    st.divider()
    
    # Show thinking process toggle
    st.header("🧠 Display Options")
    st.session_state.show_thinking = st.checkbox(
        "Show AI Thinking Process",
        value=st.session_state.show_thinking,
        help="Display step-by-step reasoning and SQL queries"
    )
    
    st.divider()
    
    # Clear history
    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    
    # Configuration info
    with st.expander("ℹ️ Configuration"):
        st.text(f"Database: {settings.db_name}")
        st.text(f"Server: {settings.db_server}")
        st.text(f"API Port: {settings.api_port}")
        st.text(f"Model: {settings.openai_model}")


# Main interface - Chat area
st.header("💭 Chat")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Enter your question..."):
    # Check if API is available
    if not st.session_state.api_available:
        st.session_state.api_available = check_api_health()
    
    if not st.session_state.api_available:
        st.error("⚠️ API service unavailable. Please start the API service first: `python api_server.py`")
    else:
        # Display user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # Use appropriate endpoint based on show_thinking flag
                response = ask_question(prompt, show_steps=st.session_state.show_thinking)
                answer = response.get("answer", "No response received")
                
                # Show thinking steps if enabled
                if st.session_state.show_thinking and response.get("steps"):
                    with st.expander("🧠 AI Thinking Process", expanded=True):
                        steps = response.get("steps", [])
                        st.info(f"Total steps: {len(steps)}")
                        
                        for step in steps:
                            step_num = step.get("step_number", 0)
                            action = step.get("action", "Unknown")
                            action_input = step.get("action_input", "")
                            observation = step.get("observation", "")
                            
                            st.markdown(f"### Step {step_num}: {action}")
                            
                            if action_input:
                                if action == "sql_db_query":
                                    st.code(action_input, language="sql")
                                else:
                                    st.code(action_input)
                            
                            if observation:
                                with st.expander(f"Result (Step {step_num})"):
                                    st.text(observation)
                            
                            st.markdown("---")
                
                # Display based on success status
                if response.get("success", False):
                    st.markdown("### Final Answer")
                    st.markdown(answer)
                else:
                    st.error(answer)
                
                # Save to history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })


# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray; font-size: 0.9em;'>
    <p>💡 Tip: Use natural language to describe the data you want to query, AI will automatically generate SQL and execute</p>
    <p>⚠️ Note: This system only supports read-only queries and will not modify database content</p>
</div>
""", unsafe_allow_html=True)


# Footer info
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("🔧 **Tech Stack**: LangChain + FastAPI + Streamlit")
with col2:
    st.markdown("🤖 **AI Model**: " + settings.openai_model)
with col3:
    st.markdown("📚 **Database**: SQL Server")

