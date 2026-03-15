# FastAPI News Fetching Service

This project is a backend service built using FastAPI that fetches news from NewsAPI, stores the results in a MySQL database, and schedules automatic updates using Celery.

## Features

- FastAPI REST API
- MySQL database integration
- Celery background task processing
- Celery Beat scheduler running every minute
- Integration with NewsAPI
- Custom middleware to measure API processing time
- Logging and error handling

## Tech Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Celery
- Redis
- Uvicorn

## Project Structure
app/
main.py
database.py
models.py
news_service.py
tasks.py
celery_worker.py
middleware.py

## Setup Instructions

### 1 Install Dependencies


pip install -r requirements.txt


### 2 Start Redis


redis-server


### 3 Run FastAPI Application


uvicorn app.main:app --reload


### 4 Start Celery Worker


celery -A app.celery_worker.celery_app worker --loglevel=info


### 5 Start Celery Beat Scheduler


celery -A app.celery_worker.celery_app beat --loglevel=info


## Scheduled Task

Celery Beat triggers a background task every **60 seconds** which:

1. Fetches the latest news from NewsAPI
2. Stores the news articles in the MySQL database

## API Endpoint

### Get News by Date


GET /news?news_date=YYYY-MM-DD

## Middleware

A custom middleware measures the time taken for each API request and returns:


{
"data": [...],
"total_time_taken": 12.45
}


## Error Handling

The application handles:

- News API failures
- Database connection issues
- Missing query parameters

## Logging

Logging is implemented using the following levels:

- INFO
- WARNING
- ERROR

## Author

Rupa Gupta