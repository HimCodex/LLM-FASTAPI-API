# Import required libraries
from fastapi import FastAPI, Depends, HTTPException, Header  # FastAPI tools
import ollama  # To talk with local AI model
import os  # To read environment variables
from dotenv import load_dotenv  # To load .env file

# Load values from .env file (like API_KEY)
load_dotenv()

# Create a dictionary to store API key and its credits
# Example: {"my-secret-key": 5}
API_KEY_CREDITS = {os.getenv("API_KEY"): 5}

# Just for debugging: print API key and credits
print(API_KEY_CREDITS)

# Create FastAPI app
app = FastAPI()


# 🔐 Function to verify API key before allowing access
def verify_api_key(x_api_key: str = Header(None)):
    """
    This function runs BEFORE the main endpoint.
    It checks if the user has a valid API key and enough credits.
    """

    # Get credits for the given API key
    # If key not found → return 0
    credits = API_KEY_CREDITS.get(x_api_key, 0)

    # If no credits OR invalid key → block request
    if credits <= 0:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key, or no credits"
        )

    # If valid → return API key (used later)
    return x_api_key


# 🚀 Main API endpoint
@app.post("/generate")
def generate(prompt: str, x_api_key: str = Depends(verify_api_key)):
    """
    This endpoint:
    1. Takes a prompt from user
    2. Checks API key (via Depends)
    3. Sends prompt to LLM
    4. Returns response
    """

    # Reduce 1 credit for this API key (usage tracking)
    API_KEY_CREDITS[x_api_key] -= 1

    # Send prompt to Ollama model
    response = ollama.chat(
        model="qwen3.5:cloud",  # Model name (make sure it's available)
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    # Extract only the useful text from response
    return {
        "response": response["message"]["content"]
    }