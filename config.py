class Config:
    SECRET_KEY = 'your-local-secret-key'  # Change this in production
    SQLALCHEMY_DATABASE_URI = 'sqlite:///local.db'
    SESSION_COOKIE_SECURE = False  # Set to True if using HTTPS
    SESSION_COOKIE_HTTPONLY = True
    PERMANENT_SESSION_LIFETIME = 3600  # 1 hour
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Local environment settings
    LOCAL_SERVER = {
        'HOST': 'localhost',
        'PORT': 5000,
        'DEBUG': True,
        'ALLOWED_HOSTS': ['localhost', '127.0.0.1']
    }
    
    # Database backup settings
    DB_BACKUP_DIR = 'backups/'
    BACKUP_COUNT = 5