from fastapi import FastAPI
from tools import get_weather
from brain import get_ai_recommendation

app = FastAPI()

@app.get("/smart-morning")
def smart_morning():
    # 🌍 Ask the 'Eyes' for data
    temp = get_weather()
    
    # 🧠 Ask the 'Mind' to think
    advice = get_ai_recommendation(temp)
    
    # 🍽️ Serve the result
    return {"temperature": temp, "recommendation": advice}