import sys
import os
import sqlite3
import subprocess
import psutil
import requests
import json
import socket
import sqlite3

def create_table():
    """
    Membuat tabel users jika belum ada
    """
    conn = sqlite3.connect("local.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    );
    """)

    conn.commit()
    conn.close()


def check_git():
    """
    Cek apakah Git terinstal dan dapat dijalankan.
    """
    try:
        result = subprocess.run(["git", "--version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def check_docker():
    """
    Cek apakah Docker terinstal dan berjalan.
    """
    try:
        result = subprocess.run(["docker", "info"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.returncode == 0
    except FileNotFoundError:
        return False


def check_burp_suite(host='127.0.0.1', port=8080, timeout=1.0):
    """
    Return True kalau ada layanan mendengarkan di host:port (mis. Burp Suite).
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((host, port))
        s.close()
        return True
    except Exception:
        return False

def check_requirements():
    # Check Python version
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        sys.exit(1)

    # Check required directories
    required_dirs = ['templates', 'static', 'database', 'backups']
    for dir_name in required_dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            print(f"Created missing directory: {dir_name}")

    # Check database
    try:
        conn = sqlite3.connect('local.db')
        conn.close()
    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        sys.exit(1)

    # Check port availability
    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(('localhost', 5000))
        sock.close()
    except:
        print("Error: Port 5000 is already in use")
        sys.exit(1)

    # Check system resources
    check_system_resources()

    # Check required tools
    check_required_tools()

    # Verify database schema
    verify_database_schema()

def check_system_resources():
    min_memory = 2 * 1024 * 1024 * 1024  # 2GB
    if psutil.virtual_memory().available < min_memory:
        print("Warning: System has less than 2GB available memory")

    disk_usage = psutil.disk_usage('.')
    if disk_usage.free < 1 * 1024 * 1024 * 1024:  # 1GB
        print("Warning: Less than 1GB free disk space")

def check_required_tools():
    required_tools = {
        'burpsuite': check_burp_suite,
        'docker': check_docker,
        'git': check_git
    }

    for tool, checker in required_tools.items():
        if not checker():
            print(f"Warning: {tool} not found or not properly configured")

def verify_database_schema():
    try:
        conn = sqlite3.connect('local.db')
        cursor = conn.cursor()

        expected_tables = [
            'users', 'challenges', 'challenge_attempts',
            'hints_used', 'user_progress', 'solutions'
        ]

        for table in expected_tables:
            cursor.execute(f"SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table,))
            if not cursor.fetchone():
                print(f"Creating missing table: {table}")
                create_table(conn, table)

        conn.close()
    except sqlite3.Error as e:
        print(f"Database schema verification failed: {e}")
        sys.exit(1)

def create_hints_file():
    if not os.path.exists('data/hints.json'):
        default_hints = {
            "1": [
                "Try looking at the request parameters",
                "Check for IDOR vulnerability",
                "Try modifying the user ID in the request"
            ],
            # Add more default hints
        }
        os.makedirs('data', exist_ok=True)
        with open('data/hints.json', 'w') as f:
            json.dump(default_hints, f, indent=2)

if __name__ == '__main__':
    try:
        check_requirements()
        create_hints_file()
        from app import app
        print("Starting Security Lab environment...")
        print("Access the lab at: http://localhost:5000")
        print("Burp Suite proxy should be configured to: localhost:8080")
        app.run(host='localhost', port=5000, debug=True)
    except Exception as e:
        print(f"Failed to start the lab: {e}")
        sys.exit(1)