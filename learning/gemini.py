import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError

model_name = "gemini-3.5-flash-lite"

def load_gemini():
  load_dotenv(".env")

  return genai.Client(api_key=os.environ["GEMINI_API_KEY"])

def ask_gemini(prompt, client, wait = 10):
  for attempt in range(6):
    try:
      response = client.models.generate_content(model=model_name, contents=prompt)
      return response.text.strip()
    except ServerError:
      time.sleep(wait)

  raise RuntimeError("Gemini is too busy. Please try again later.")