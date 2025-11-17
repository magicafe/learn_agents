import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

def get_attraction(city: str, weather: str) -> str:
    """
    Search for attractions in a city according to weather with Tavily API.
    """
    tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    query = f"Recommended Tourist Sites in {city} for {weather} Weather, Along with Explanations"
    try:
        response = tavily_client.search(query=query, search_depth="basic", include_answer=True)
        if response.get("answer"):
            return response["answer"]
        formatted_results = []
        for result in response.get("results", []):
            formatted_results.append(f"{result['title']}: {result['content']}")
        
        if not formatted_results:
            return "Cannot find any tourist sites for this weather."

        return "Tourist Sites:\n" + "\n".join(formatted_results)
    except Exception as e:
        return f"Error: {e}"