import os
from typing import Dict, Any
from dotenv import load_dotenv

def load_config() -> Dict[str, Any]:
    """Load configuration based on environment"""
    # Load .env file first
    load_dotenv()
    
    # Get environment
    env = os.getenv('ENVIRONMENT', 'development').lower()
    
    # Import the appropriate config
    if env == 'staging':
        from .staging import config
    elif env == 'production':
        from .production import config
    else:
        from .development import config
    
    return config

# Export the config
config = load_config()
