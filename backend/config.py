import os
from dotenv import load_dotenv  

load_dotenv()

def get_api_key() -> str:
    api_key = os.getenv("API_KEY")
    # print("DEBUG: Loaded API key ->", api_key)
    if not api_key:
        raise ValueError("perhaps API key not created. please set it in the .env file")
    #print(f"DEBUG: Loaded API Key)-> {api_key[:6]..."}
    return api_key
 
def get_base_url() -> str:
    base_url = os.getenv("BASE_URL")
    if not base_url:
        raise ValueError("Base URL not found. Please set it in the .env file")
    return base_url
        