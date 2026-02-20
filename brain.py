import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load the secret key from the .env file
load_dotenv()

def get_ai_recommendation(temperature):
    llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")
    prompt = f"The temperature is {temperature}°C. What should I wear?"
    response = llm.invoke(prompt)
    return response.content