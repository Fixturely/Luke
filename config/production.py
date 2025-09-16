import os

config = {
    'ENVIRONMENT': 'production',
    'DEBUG': False,
    'LOG_LEVEL': 'WARNING',
    
    # Database
    'DATABASE_URL': os.getenv('DATABASE_URL'),
    
    # OpenAI
    'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY'),
    'OPENAI_MODEL': os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo'),
    
    # API
    'API_HOST': os.getenv('API_HOST', '0.0.0.0'),
    'API_PORT': int(os.getenv('API_PORT', 8000)),
    
    # Additional prod settings
    'RELOAD': False,
    'LOG_REQUESTS': False,
}
