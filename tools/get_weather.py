import requests
import json

def get_weather(city: str) -> str:
    """
    Get the weather for a city with wttr.in API.
    """
    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        current_condition = data["current_condition"][0]
        weather_desc = current_condition["weatherDesc"][0]["value"]
        temp_c = current_condition["temp_C"]

        return f"The weather in {city} is {weather_desc} with a temperature of {temp_c}°C."
    except requests.RequestException as e:
        return f"Error: {e}"
    except (KeyError, IndexError) as e:
        return f"Error: {e}"


if __name__ == "__main__":
    city = "Beijing"
    print(get_weather(city))
