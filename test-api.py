# Import libraries
import requests  # To send HTTP requests
from dotenv import load_dotenv  # To load .env file
import os  # To access API key

# Load API key from .env
load_dotenv()

# API endpoint URL with prompt
url = "http://127.0.0.1:8000/generate?prompt=Tell me about SuperIntelligence"

# Headers (VERY IMPORTANT)
headers = {
    "x-api-key": os.getenv("API_KEY"),  # Send API key for authentication
    "Content-Type": "application/json"
}

# Send POST request to your API
response = requests.post(url, headers=headers)

# Print response from server (LLM output)
print(response.json())