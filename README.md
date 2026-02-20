# ☀️ AI-Powered Smart Morning Assistant
An automated system that combines real-time weather data with Large Language Models (LLMs) to provide personalized daily lifestyle recommendations.

## 🚀 The Goal
The goal of this project is to build an end-to-end AI agent that fetches live external data (Weather API) and uses Google Gemini Pro to reason and provide actionable insights (Outfit Recommendations) via an automated workflow.

## 🛠️ Tech Stack
- **Framework:** FastAPI (Python)
- **AI Orchestration:** LangChain
- **LLM:** Google Gemini Pro
- **Automation:** n8n (Low-code workflow engine)
- **Data Source:** Open-Meteo API

## 📂 Project Structure
- `main.py`: Entry point for the FastAPI server.
- `brain.py`: AI logic using LangChain and Gemini.
- `tools.py`: Helper functions for fetching external API data.
- `.env`: Secure storage for API keys.