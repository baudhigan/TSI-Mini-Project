import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
api_model = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

if not api_model:
    raise ValueError("GEMINI_MODEL is missing")

client = genai.Client(api_key = api_key)

def Ask(prompt: int):
        response = client.models.generate_content(
            model = api_model,
            contents = prompt
        )
        return response.text

def Summarise(text: str):
    prompt = f"""
    Summarize the following text in simple language.
    Keep the important information.

    Text:
    {text}
    """
    response = client.models.generate_content(
            model = api_model,
            contents=prompt
            )
    return response.text

    