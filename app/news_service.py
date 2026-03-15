# fe8437a93f9a433b8513ae2caa14dbe0

import requests
from datetime import datetime,timedelta
from .models import News
from .database import sessionmLocal

NEWS_API_KEY = "fe8437a93f9a433b8513ae2caa14dbe0"

NEWS_URL = "https://newsapi.org/v2/top-headlines"

def fetch_and_store_news():

    db = sessionmLocal()

    params= {
        "country": "us",
        "apiKey": NEWS_API_KEY
    }

    response = requests.get(NEWS_URL, params= params)

    data = response.json()

    articles = data.get("articles",[])

    for article in articles:
        news = News(
            title = article.get("title"),
            description = article.get("description"),
            url = article.get("url"),
            source = article.get("source",{}).get("name"),
            published_at = parse_date(article.get("publishedAt"))
        )
        db.add(news)
    db.commit()
        
    db.close()

    return {"message": "News stored successfully", "count": len(articles)}

def fetch_news(news_date):
    db = sessionmLocal()

    try:
        start = datetime.combine(news_date, datetime.min.time())
        end = start + timedelta(days=1)
        news = db.query(News).filter(
            News.published_at >= start,
            News.published_at < end
        ).all()

        result = []
        for n in news:
            result.append({
                "title": n.title,
                "description": n.description,
                "url": n.url,
                "published_at": n.published_at
            })

        return result

    finally:
        db.close()

def parse_date(date_string):

    if not date_string:
        return None
    return datetime.strptime(date_string, "%Y-%m-%dT%H:%M:%SZ")
