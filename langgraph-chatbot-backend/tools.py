# tools.py
from langchain.tools import tool
import requests

@tool
def get_weather(city: str) -> str:
    """
    Get current weather in Celsius for a given city.
    """
    try:
        url = f"https://wttr.in/{city}?format=%t"
        res = requests.get(url)
        return f"{city} ka weather hai: {res.text.strip()}"
    except Exception as e:
        return f"Weather fetch karte waqt error aaya: {str(e)}"