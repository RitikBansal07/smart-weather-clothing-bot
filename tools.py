import requests

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=22.7179&longitude=75.8333&current_weather=true"
    response = requests.get(url)
    data = response.json()
    return data["current_weather"]["temperature"]