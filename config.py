"""
配置文件 - 数据库和API设置
"""
import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    """Application configuration"""
    
    # OpenAI Configuration
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    # Available models (2025): gpt-5-mini, gpt-5, gpt-4.1-mini, gpt-4.1, gpt-4o-mini
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-5-mini")  # Latest lightweight model
    
    # LangSmith Configuration (Optional - for monitoring and debugging)
    langchain_tracing_v2: str = os.getenv("LANGCHAIN_TRACING_V2", "false")
    langchain_api_key: str = os.getenv("LANGCHAIN_API_KEY", "")
    langchain_project: str = os.getenv("LANGCHAIN_PROJECT", "sql-chatbot")
    
    # 数据库配置
    db_server: str = os.getenv("DB_SERVER", "ro-sql")
    db_name: str = os.getenv("DB_NAME", "handworkdata")
    db_user: str = os.getenv("DB_USER", "phpuser")
    db_password: str = os.getenv("DB_PASSWORD", "EAPoe!849USA")
    db_driver: str = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")
    
    # API配置
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))
    
    # Streamlit配置
    streamlit_port: int = int(os.getenv("STREAMLIT_PORT", "8501"))
    
    @property
    def database_url(self) -> str:
        """构建数据库连接字符串"""
        # 使用 pymssql 格式
        return f"mssql+pymssql://{self.db_user}:{self.db_password}@{self.db_server}/{self.db_name}"
    
    @property
    def database_url_pyodbc(self) -> str:
        """构建 pyodbc 数据库连接字符串"""
        driver = self.db_driver.replace(" ", "+")
        return (
            f"mssql+pyodbc://{self.db_user}:{self.db_password}@{self.db_server}/"
            f"{self.db_name}?driver={driver}"
        )
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# 创建全局配置实例
settings = Settings()

