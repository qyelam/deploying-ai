from langchain.tools import tool
import requests
import json

@tool
def get_news(n:int=1):
    """
    Returns a news article from the elonmu.sh API.
    """
    url = "https://elonmu.sh/api"
    params = {
        "count": n
    }
    response = requests.get(url, params=params)
    resp_dict = json.loads(response.text)
    news_list = resp_dict.get("data", [])
    news = "\n".join([f"{i+1}. {new}\n" for i, new in enumerate(news_list)])
    return news
