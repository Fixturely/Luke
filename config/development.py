import os

config = {
    'ENVIRONMENT': 'development',
    'DEBUG': True,
    'LOG_LEVEL': 'DEBUG',
    
    # Database
    'DATABASE_URL': os.getenv('DATABASE_URL', 'postgresql://admin:admin@localhost:5411/mike-local-db'),
    
    # OpenAI
    'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY'),
    'OPENAI_MODEL': os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo'),
    
    # API
    'API_HOST': os.getenv('API_HOST', '0.0.0.0'),
    'API_PORT': int(os.getenv('API_PORT', 8000)),
    
    # Additional dev settings
    'RELOAD': True,
    'LOG_REQUESTS': True,
}
