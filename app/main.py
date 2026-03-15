from fastapi import FastAPI, Query, HTTPException
from . import models
from .database import engine
from .news_service import fetch_news
from .tasks import fetch_news_task
from datetime import date
from .middleware import ProcessTimeMiddleware
from app.logger import logger

app = FastAPI()
app.add_middleware(ProcessTimeMiddleware)

# Create tables in database
models.Base.metadata.create_all(bind= engine)

@app.get("/")
def home():
    return {"message":"News API project started"}


@app.get("/news")
def get_news(news_date: date = Query(...)):
    try:
        news = fetch_news(news_date)

        if not news:
            raise HTTPException(status_code=404, detail="No news found")
        return news
    except Exception as e:
        logger.error(f"Database error: {e}")
        raise HTTPException(status_code=500, detail="Internal Server Error")
    