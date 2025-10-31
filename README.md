# Security Lab Environment

A local security testing environment for learning web vulnerabilities and penetration testing.

[English](#english) | [Bahasa Indonesia](#bahasa-indonesia)

## English

### Overview
This security lab provides a controlled environment for practicing various web security vulnerabilities without requiring internet connectivity. It includes 400 challenges across different difficulty levels:
- 100 Low-level challenges
- 100 Medium-level challenges
- 100 High-level challenges
- 100 Critical-level challenges

### Requirements
- Python 3.8 or higher
- 2GB RAM minimum
- 1GB free disk space
- Burp Suite Community/Professional
- Modern web browser

### Installation
1. Clone this repository:
```batch
git clone https://github.com/yourusername/vuln-lab2.git
cd vuln-lab2
```

2. Run the setup script:
```batch
setup.bat
```

3. Start the lab:
```batch
python run.py
```

4. Access the lab at: `http://localhost:5000`

### Features
- Offline vulnerability testing
- Progressive hint system
- Built-in solution guides
- Challenge tracking
- Score management
- Local proxy support
- Database backup system

### Challenge Categories
1. Authentication Vulnerabilities
2. Authorization Bypasses
3. Injection Flaws
4. XSS Vulnerabilities
5. CSRF Attacks
6. File Upload Vulnerabilities
7. API Security Issues
8. Business Logic Flaws

## Bahasa Indonesia

### Gambaran Umum
Lab keamanan ini menyediakan lingkungan terkontrol untuk mempraktikkan berbagai kerentanan keamanan web tanpa memerlukan koneksi internet. Mencakup 400 tantangan dengan tingkat kesulitan berbeda:
- 100 tantangan tingkat Rendah
- 100 tantangan tingkat Menengah
- 100 tantangan tingkat Tinggi
- 100 tantangan tingkat Kritis

### Persyaratan
- Python 3.8 atau lebih tinggi
- Minimal RAM 2GB
- Ruang disk kosong 1GB
- Burp Suite Community/Professional
- Browser web modern

### Instalasi
1. Clone repositori ini:
```batch
git clone https://github.com/yourusername/vuln-lab2.git
cd vuln-lab2
```

2. Jalankan script setup:
```batch
setup.bat
```

3. Mulai lab:
```batch
python run.py
```

4. Akses lab di: `http://localhost:5000`

### Fitur
- Pengujian kerentanan offline
- Sistem petunjuk bertahap
- Panduan solusi tersedia
- Pelacakan tantangan
- Manajemen skor
- Dukungan proxy lokal
- Sistem backup database

### Kategori Tantangan
1. Kerentanan Autentikasi
2. Bypass Otorisasi
3. Kerentanan Injeksi
4. Kerentanan XSS
5. Serangan CSRF
6. Kerentanan Upload File
7. Masalah Keamanan API
8. Kerentanan Logika Bisnis

## Directory Structure
```
vuln-lab2/
├── app.py              # Main application file
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
├── setup.bat          # Setup script
├── database/          # Database files
├── static/            # Static assets
├── templates/         # HTML templates
├── challenges/        # Challenge files
└── backups/          # Database backups
```

## License
MIT License - See LICENSE file for details

## Contributing
Please read CONTRIBUTING.md for details on contributing to this project.

## Support
For help and issues, please submit an issue in the repository.

## Troubleshooting Guide

### Common Issues and Solutions

#### 1. Installation Issues

**Problem**: `pip install` fails with permission error
```
ERROR: Could not install packages. Permission denied
```
**Solution**:
- Run Command Prompt as Administrator
- Try installing with: `pip install --user -r requirements.txt`

**Problem**: Missing Visual C++ Build Tools
```
error: Microsoft Visual C++ 14.0 or greater is required
```
**Solution**:
- Download and install [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
- Restart your computer
- Run setup.bat again

#### 2. Database Issues

**Problem**: Database initialization error
```
sqlite3.OperationalError: database is locked
```
**Solution**:
- Stop all running instances of the application
- Delete the `local.db` file
- Run `python init_db.py` again

**Problem**: Database migration failed
```
alembic.util.CommandError: Can't locate revision
```
**Solution**:
- Delete the `migrations` folder
- Run:
```batch
flask db init
flask db migrate
flask db upgrade
```

#### 3. Proxy Configuration

**Problem**: Burp Suite connection issues
```
Connection refused: localhost:8080
```
**Solution**:
- Verify Burp Suite is running
- Check proxy settings in browser:
  - Host: 127.0.0.1
  - Port: 8080
- Install Burp's CA certificate

#### 4. Challenge Environment

**Problem**: Challenge environment not loading
```
Error: Challenge workspace not found
```
**Solution**:
- Reset the challenge: `python reset_challenge.py --id <challenge_id>`
- Check file permissions in challenges directory
- Verify all required files exist

#### 5. Memory Issues

**Problem**: Application crashes with memory error
```
MemoryError: Unable to allocate memory
```
**Solution**:
- Close unnecessary applications
- Increase virtual memory
- Ensure system meets minimum requirements (2GB RAM)

### Debug Mode

To run the application in debug mode:
```batch
set FLASK_DEBUG=1
set FLASK_ENV=development
python run.py
```

### Log Files

Important log locations:
```
/logs/app.log         # Application logs
/logs/access.log      # Access logs
/logs/error.log       # Error logs
```

To enable verbose logging:
```batch
set LOG_LEVEL=DEBUG
python run.py
```

### System Check

Run the diagnostic tool:
```batch
python diagnostic.py
```

This will check:
- System requirements
- Required dependencies
- Database connectivity
- Proxy configuration
- File permissions
- Available ports

### Recovery Options

1. Reset all challenges:
```batch
python reset_all.py
```

2. Backup database:
```batch
python backup_db.py
```

3. Restore from backup:
```batch
python restore_db.py --backup backup_name.db
```

### Getting Help

If you encounter issues not covered here:

1. Check the detailed logs in `/logs/`
2. Run the diagnostic tool
3. Submit an issue with:
   - Error message
   - Log files
   - System information
   - Steps to reproduce

For urgent issues, contact: support@securitylab.local