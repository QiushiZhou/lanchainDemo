"""
Database Connection Test Script
Validates configuration and connectivity
"""
import sys
import io

# Set stdout encoding to UTF-8 on Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from config import settings
from sqlalchemy import create_engine, text


def test_connection():
    """Test database connection"""
    print("="*60)
    print("SQL Server Connection Test")
    print("="*60)
    print()
    
    # Display configuration
    print("Configuration:")
    print(f"  Server: {settings.db_server}")
    print(f"  Database: {settings.db_name}")
    print(f"  Username: {settings.db_user}")
    print(f"  Password: {'*' * len(settings.db_password)}")
    print()
    
    # Test pymssql
    print("Method 1: Attempting connection with pymssql...")
    try:
        engine = create_engine(
            settings.database_url,
            echo=False,
            pool_pre_ping=True
        )
        
        with engine.connect() as conn:
            result = conn.execute(text("SELECT @@VERSION as version"))
            version = result.fetchone()
            print("✅ pymssql connection successful!")
            print(f"   Database version: {version[0][:50]}...")
            print()
            
            # Test table query
            result = conn.execute(text("""
                SELECT COUNT(*) as table_count 
                FROM INFORMATION_SCHEMA.TABLES 
                WHERE TABLE_TYPE = 'BASE TABLE'
            """))
            count = result.fetchone()
            print(f"   Number of tables: {count[0]}")
            print()
            
            return True
            
    except Exception as e:
        print(f"❌ pymssql connection failed: {str(e)}")
        print()
    
    # Test pyodbc
    print("Method 2: Attempting connection with pyodbc...")
    try:
        engine = create_engine(
            settings.database_url_pyodbc,
            echo=False,
            pool_pre_ping=True
        )
        
        with engine.connect() as conn:
            result = conn.execute(text("SELECT @@VERSION as version"))
            version = result.fetchone()
            print("✅ pyodbc connection successful!")
            print(f"   Database version: {version[0][:50]}...")
            print()
            
            # Test table query
            result = conn.execute(text("""
                SELECT COUNT(*) as table_count 
                FROM INFORMATION_SCHEMA.TABLES 
                WHERE TABLE_TYPE = 'BASE TABLE'
            """))
            count = result.fetchone()
            print(f"   Number of tables: {count[0]}")
            print()
            
            return True
            
    except Exception as e:
        print(f"❌ pyodbc connection failed: {str(e)}")
        print()
    
    print("="*60)
    print("❌ All connection methods failed!")
    print()
    print("Please check:")
    print("  1. Database server is accessible")
    print("  2. Username and password are correct")
    print("  3. Firewall settings")
    print("  4. ODBC driver is installed")
    print("="*60)
    
    return False


def test_openai():
    """Test OpenAI API"""
    print()
    print("="*60)
    print("OpenAI API Test")
    print("="*60)
    print()
    
    if not settings.openai_api_key:
        print("❌ OPENAI_API_KEY not set")
        return False
    
    print(f"API Key: {settings.openai_api_key[:10]}...{settings.openai_api_key[-4:]}")
    print(f"Model: {settings.openai_model}")
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=settings.openai_api_key)
        
        # Test simple request
        response = client.chat.completions.create(
            model=settings.openai_model,
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=5
        )
        
        print("✅ OpenAI API connection successful!")
        print()
        return True
        
    except Exception as e:
        print(f"❌ OpenAI API connection failed: {str(e)}")
        print()
        return False


if __name__ == "__main__":
    print()
    
    # Test database
    db_ok = test_connection()
    
    # Test OpenAI
    openai_ok = test_openai()
    
    # Summary
    print("="*60)
    print("Test Summary")
    print("="*60)
    print(f"Database Connection: {'✅ Success' if db_ok else '❌ Failed'}")
    print(f"OpenAI API: {'✅ Success' if openai_ok else '❌ Failed'}")
    print("="*60)
    print()
    
    if db_ok and openai_ok:
        print("🎉 All tests passed! Ready to use.")
        print()
        print("Next steps:")
        print("  1. Start API service: python api_server.py")
        print("  2. Visit API docs: http://localhost:8000/docs")
        sys.exit(0)
    else:
        print("⚠️  Some tests failed, please resolve the issues above.")
        sys.exit(1)
