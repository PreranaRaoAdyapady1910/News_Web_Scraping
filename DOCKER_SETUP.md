# Docker Containerization Setup for News Scraper

This document provides comprehensive instructions for containerizing and running the News Scraper Django application using Docker.

## Project Overview

This is a Django web application for news scraping that uses:
- **Backend**: Django 4.2.7
- **Database**: PostgreSQL
- **Dependencies**: requests, beautifulsoup4, lxml, psycopg2-binary

## Files Created for Containerization

### 1. Dockerfile (`news_scraper/Dockerfile`)
- Multi-stage build configuration
- Python 3.11 slim base image
- System dependencies for PostgreSQL client
- Python package installation
- Static files collection
- Exposes port 8000

### 2. docker-compose.yml
- Orchestrates Django app and PostgreSQL database
- Creates persistent volume for database data
- Sets up networking between services
- Environment variable configuration
- Health checks for database

### 3. .dockerignore (`news_scraper/.dockerignore`)
- Excludes unnecessary files from Docker build context
- Improves build performance and security

### 4. Updated Django Settings
- Environment variable support for database configuration
- Updated ALLOWED_HOSTS for container networking

## Prerequisites

Before you begin, ensure you have installed:

1. **Docker Desktop**: Download from [docker.com](https://www.docker.com/products/docker-desktop/)
2. **Docker Compose**: Usually included with Docker Desktop

Verify installation:
```bash
docker --version
docker-compose --version
```

## Setup and Deployment Steps

### Important Notes:
- **All commands must be run in Command Prompt (CMD) or PowerShell** - NOT in Docker Desktop GUI
- **Docker Desktop must be running** before executing any commands
- You can use either Command Prompt, PowerShell, or Git Bash on Windows

### Step 1: Ensure Docker Desktop is Running
1. **Start Docker Desktop** from Windows Start Menu
2. Wait for Docker Desktop to fully start (you'll see the whale icon in system tray)
3. Verify Docker is running by opening **Command Prompt** or **PowerShell** and run:
   ```cmd
   docker --version
   docker-compose --version
   ```

### Step 2: Navigate to Project Directory
Open **Command Prompt** or **PowerShell** and navigate to your project:
```cmd
cd "C:\Learning\News Website Scrapping"
```

**Note**: Use quotes around the path because it contains spaces. You can also:
- Right-click in the project folder and select "Open in Terminal" (Windows 11)
- Or use File Explorer address bar and type `cmd` then press Enter

### Step 3: Build and Start Services
In the **Command Prompt/PowerShell** (make sure you're in the project directory):
```cmd
docker-compose up --build -d
```

**What this command does**:
- `docker-compose`: Uses the docker-compose.yml file in current directory
- `up`: Creates and starts containers
- `--build`: Builds/rebuilds images before starting
- `-d`: Runs in detached mode (background)

**Expected output**:
```
Creating network "news-website-scrapping_default" with the default driver
Creating volume "news-website-scrapping_postgres_data" with default driver
Building web
Step 1/10 : FROM python:3.11-slim
...
Creating news-website-scrapping_db_1  ... done
Creating news-website-scrapping_web_1 ... done
```

### Step 4: Wait for Services to Start
Check if services are running:
```cmd
docker-compose ps
```

**Expected output**:
```
Name                             Command               State           Ports
----------------------------------------------------------------------------------
news-website-scrapping_db_1    docker-entrypoint.sh postgres    Up      0.0.0.0:5432->5432/tcp
news-website-scrapping_web_1   python manage.py runserver ...   Up      0.0.0.0:8000->8000/tcp
```

### Step 5: Database Initialization (Automatic)
The database migrations now run automatically when the container starts! You should see in the logs:
```
web_1  | Waiting for database...
web_1  | Database is ready!
web_1  | Running database migrations...
web_1  | Collecting static files...
web_1  | Starting Django server...
```

**Optional - Create superuser:**
```cmd
# Create superuser (you'll be prompted for username/password)
docker-compose exec web python manage.py createsuperuser
```

**Note**: `docker-compose exec web` runs commands inside the web container

### Step 6: Access the Application
- **Web Application**: Open browser and go to http://localhost:8000
- **Database**: Available at localhost:5432 (if you need direct access)

## Command Execution Locations

### ✅ Where TO Run Commands:
1. **Windows Command Prompt (cmd)**
2. **PowerShell**
3. **Git Bash** (if installed)
4. **VS Code Terminal** (if using VS Code)
5. **Windows Terminal**

### ❌ Where NOT to Run Commands:
1. **Docker Desktop GUI** - This is just for monitoring, not for running commands
2. **Inside containers** - Unless specifically using `docker-compose exec`

## Visual Setup Guide

### Getting to Command Prompt/PowerShell:

**Method 1 - Start Menu:**
1. Press `Windows Key`
2. Type `cmd` or `powershell`
3. Press `Enter`

**Method 2 - File Explorer:**
1. Open File Explorer
2. Navigate to `C:\Learning\News Website Scrapping`
3. Click in the address bar and type `cmd`
4. Press `Enter`

**Method 3 - Right-click (Windows 11):**
1. Navigate to project folder in File Explorer
2. Right-click in empty space
3. Select "Open in Terminal"

### Docker Desktop Verification:
Look for the Docker whale icon in your system tray (bottom-right corner of screen). It should show "Docker Desktop is running" when you hover over it.

### Step-by-Step Command Execution:

```cmd
# Step 1: Check you're in the right directory
C:\Learning\News Website Scrapping> dir
# You should see: docker-compose.yml and news_scraper folder

# Step 2: Verify Docker is running  
C:\Learning\News Website Scrapping> docker --version
# Should show: Docker version 20.x.x or newer

# Step 3: Build and start
C:\Learning\News Website Scrapping> docker-compose up --build -d
# Wait for completion (may take 5-10 minutes first time)

# Step 4: Check status
C:\Learning\News Website Scrapping> docker-compose ps  
# Both services should show "Up"

# Step 5: Verify services are running and check logs
C:\Learning\News Website Scrapping> docker-compose logs web
# Should show automatic database migration and server start

# Step 6: Open browser to http://localhost:8000
```

## Useful Docker Commands

### Container Management
```bash
# View running containers
docker-compose ps

# View logs
docker-compose logs web
docker-compose logs db

# Stop services
docker-compose stop

# Start services
docker-compose start

# Restart services
docker-compose restart

# Stop and remove containers
docker-compose down
```

### Database Operations
```bash
# Access Django shell
docker-compose exec web python manage.py shell

# Run Django management commands
docker-compose exec web python manage.py collectstatic

# Access PostgreSQL shell
docker-compose exec db psql -U postgres -d news_scraper
```

### Development Workflow
```bash
# Rebuild only web service after code changes
docker-compose build web
docker-compose up -d web

# View real-time logs
docker-compose logs -f web
```

## Environment Variables

The application supports the following environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| DB_HOST | localhost | Database host |
| DB_NAME | news_scraper | Database name |
| DB_USER | postgres | Database user |
| DB_PASSWORD | 1234 | Database password |
| DB_PORT | 5432 | Database port |
| DEBUG | 1 | Django debug mode |

## Production Considerations

For production deployment, consider these modifications:

1. **Security**:
   ```yaml
   # In docker-compose.yml, remove port mapping for database
   # db:
   #   ports: [] # Remove this line
   ```

2. **Environment Variables**:
   - Use `.env` file for sensitive data
   - Set `DEBUG=0` for production
   - Use strong passwords and secret keys

3. **Static Files**:
   - Configure proper static file serving (nginx)
   - Use external storage for media files

4. **Database**:
   - Use managed database service for production
   - Implement proper backup strategy

## Troubleshooting

### Common Issues

1. **Port Already in Use**:
   ```bash
   # Check what's using the port
   netstat -ano | findstr :8000
   # Kill the process or change port in docker-compose.yml
   ```

2. **Database Connection Issues**:
   ```bash
   # Check database logs
   docker-compose logs db
   # Restart database service
   docker-compose restart db
   ```

3. **Permission Issues**:
   ```bash
   # On Windows, ensure Docker Desktop is running as administrator
   # Check file permissions in the project directory
   ```

### Clean Restart
```bash
# Stop and remove all containers, networks, and volumes
docker-compose down -v
# Rebuild and restart
docker-compose up --build -d
```

## File Structure After Setup

```
News Website Scrapping/
├── docker-compose.yml
├── DOCKER_SETUP.md
└── news_scraper/
    ├── Dockerfile
    ├── .dockerignore
    ├── manage.py
    ├── requirements.txt
    └── news_scraper/
        └── settings.py (updated)
```

## Next Steps

1. **Test the Application**: Access http://localhost:8000 to verify everything works
2. **Run Migrations**: Execute database migrations as shown in Step 3
3. **Load Initial Data**: If you have fixtures or initial data, load them using management commands
4. **Configure Monitoring**: Consider adding logging and monitoring for production use

Your Django News Scraper application is now fully containerized and ready for development or deployment!