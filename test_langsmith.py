"""
Test LangSmith Configuration
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 60)
print("LangSmith Configuration Test")
print("=" * 60)
print()

# Check configuration
tracing = os.getenv("LANGCHAIN_TRACING_V2", "false")
api_key = os.getenv("LANGCHAIN_API_KEY", "")
project = os.getenv("LANGCHAIN_PROJECT", "")

print("Configuration:")
print(f"  LANGCHAIN_TRACING_V2: {tracing}")
print(f"  LANGCHAIN_API_KEY: {api_key[:20]}...{api_key[-10:] if len(api_key) > 30 else api_key}")
print(f"  LANGCHAIN_PROJECT: {project}")
print()

if tracing.lower() == "true" and api_key:
    print("✅ LangSmith is configured!")
    print()
    print("Next steps:")
    print("  1. Restart API server: python api_server.py")
    print("  2. Ask a question in Streamlit")
    print("  3. View traces at: https://smith.langchain.com/")
    print()
    
    # Test connection
    try:
        from langsmith import Client
        client = Client()
        print("Testing connection to LangSmith...")
        projects = list(client.list_projects(limit=1))
        print("✅ Connection successful!")
        print(f"   You have access to LangSmith projects")
    except Exception as e:
        print(f"⚠️  Connection test failed: {e}")
        print("   But configuration looks correct - try restarting API server")
else:
    print("❌ LangSmith is NOT configured")
    print()
    print("Please add to .env file:")
    print("  LANGCHAIN_TRACING_V2=true")
    print("  LANGCHAIN_API_KEY=your_langchain_api_key_here")
    print("  LANGCHAIN_PROJECT=sql-chatbot")

print()
print("=" * 60)



