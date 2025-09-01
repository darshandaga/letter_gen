"""
Configuration module for IILM Letter Generator
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration"""
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    # Application Configuration
    OUTPUT_DIR = os.getenv('OUTPUT_DIR', 'generated_letters')
    TEMPLATES_DIR = os.getenv('TEMPLATES_DIR', 'data')
    
    # Streamlit Configuration
    PAGE_TITLE = "IILM Letter Generator"
    PAGE_ICON = "📄"
    LAYOUT = "wide"
    
    # PDF Configuration
    PAGE_SIZE = "A4"
    
    # LLM Configuration
    MODEL_NAME = "gpt-3.5-turbo"
    TEMPERATURE = 0.3
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required. Please set it in .env file")
        
        return True
