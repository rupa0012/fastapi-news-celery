from .celery_worker import celery_app
from .news_service import fetch_and_store_news
from app.logger import logger

@celery_app.task
def fetch_news_task():
    try:    
        logger.info("Fetching news from API")
        logger.info("News successfully stored")
        result = fetch_and_store_news()
        return result
    except Exception as e:
        logger.error(f"News fetch failed: {e}")