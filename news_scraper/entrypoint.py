#!/usr/bin/env python3
import os
import sys
import time
import socket
import subprocess

def wait_for_db(host, port, max_attempts=30):
    """Wait for database to be ready"""
    print("Waiting for database...")
    attempts = 0
    while attempts < max_attempts:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((host, int(port)))
            sock.close()
            if result == 0:
                print("Database is ready!")
                return True
        except Exception:
            pass
        attempts += 1
        time.sleep(1)
    
    print(f"Could not connect to database after {max_attempts} attempts")
    return False

def run_command(command, description):
    """Run a Django management command"""
    print(f"{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running {description}: {e}")
        if e.stderr:
            print(f"Error output: {e.stderr}")
        return False

def main():
    # Get database connection info from environment
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_port = os.environ.get('DB_PORT', '5432')
    
    # Wait for database
    if not wait_for_db(db_host, db_port):
        sys.exit(1)
    
    # Run migrations
    if not run_command('python manage.py migrate --noinput', 'Running database migrations'):
        sys.exit(1)
    
    # Collect static files
    if not run_command('python manage.py collectstatic --noinput', 'Collecting static files'):
        print("Warning: Static files collection failed, but continuing...")
    
    # Start Django server
    print("Starting Django server...")
    os.system('python manage.py runserver 0.0.0.0:8000')

if __name__ == '__main__':
    main()