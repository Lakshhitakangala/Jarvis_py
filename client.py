from dotenv import load_dotenv
from google import genai
import time

# Load API key from .env
load_dotenv()

# Create Gemini client
client = genai.Client()

# generate response from gemini

def aiProcess(command):
    for attempt in range(3):
        try:
            # generate content() give command to gemini and request for response
            response = client.models.generate_content(
                model="gemini-4-hydrogen",
                contents=command,
                config={
                    "system_instruction": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Assistant. Give short responses."
                }
            )

            return response.text

        except Exception as e:
            if "503" in str(e):
                print(f"Gemini is busy. Retrying... ({attempt + 1}/3)")
                time.sleep(2 * (attempt + 1))
            else:
                print("Gemini Error:", e)
                return "Sorry, something went wrong."

    return "Gemini is still busy. Please try again later."