import requests, os
from dotenv import load_dotenv
load_dotenv()

def get_news():
    key = os.getenv("NEWS_API_KEY")
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={key}"
    articles = requests.get(url).json()["articles"][:3]
    return "Here are today's top news: " + ", ".join(a["title"] for a in articles)
