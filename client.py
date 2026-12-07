from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

# Create Gemini client
client = genai.Client()


def aiProcess(command):

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=command,
        config={
            "system_instruction": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Assistant. Give short responses."
        }
    )

    return response.text


