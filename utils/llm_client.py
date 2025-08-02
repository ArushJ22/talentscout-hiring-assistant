"""
Gemini API client for generating technical questions and sentiment analysis.
"""
import requests
import os

GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Prompt template loader
def load_prompt_template(path):
    with open(path, "r") as f:
        return f.read()

# Generate technical questions using Gemini API
def generate_questions_gemini(tech_stack, language="en"):
    prompt = load_prompt_template("prompts/question_prompt.txt").format(tech_stack=tech_stack)
    headers = {"Content-Type": "application/json"}
    data = {
        "contents": [{
            "parts": [{"text": prompt}],
            "role": "user"
        }],
        "generationConfig": {
            "maxOutputTokens": 512
        }
    }
    response = requests.post(f"{GEMINI_API_URL}?key={GEMINI_API_KEY}", json=data, headers=headers)
    print("Gemini API response:", response.status_code, response.text)  # Debug print
    if response.status_code == 200:
        result = response.json()
        try:
            text = result["candidates"][0]["content"]["parts"][0]["text"]
            questions = [q.strip() for q in text.split("\n") if q.strip()]
            return questions
        except Exception as e:
            print("Error parsing Gemini response:", e)
            return ["Error: Unable to parse Gemini response."]
    else:
        return [f"Error: Unable to generate questions. Status {response.status_code}: {response.text}"]

# Sentiment analysis using Gemini API
def analyze_sentiment_gemini(text, language="en"):
    prompt = f"Analyze the sentiment of the following response: {text}"
    headers = {"Content-Type": "application/json"}
    data = {
        "contents": [{
            "parts": [{"text": prompt}],
            "role": "user"
        }],
        "generationConfig": {
            "maxOutputTokens": 128
        }
    }
    response = requests.post(f"{GEMINI_API_URL}?key={GEMINI_API_KEY}", json=data, headers=headers)
    if response.status_code == 200:
        result = response.json()
        sentiment = result["candidates"][0]["content"]["parts"][0]["text"]
        return sentiment
    else:
        return "Error: Unable to analyze sentiment."
