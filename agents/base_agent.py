import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

def call_llm(system_prompt: str, user_message: str) -> str:
    response = model.generate_content(system_prompt + "\n\n" + user_message)
    return response.text