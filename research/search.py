import os
from tavily import TavilyClient


def search_web(query: str, max_results: int = 3):
    api_key = os.getenv("TAVILY_API_KEY")

    if not api_key:
        return {"error": "TAVILY_API_KEY не найден."}

    try:
        client = TavilyClient(api_key=api_key)
        response = client.search(
            query=query,
            max_results=max_results
        )
        return response
    except Exception as error:
        return {"error": f"Ошибка Tavily: {error}"}
