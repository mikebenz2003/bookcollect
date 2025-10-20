from fastapi import FastAPI, HTTPException, Query
from typing import Optional, Dict
from fastapi.middleware.cors import CORSMiddleware
import requests
from config import get_api_key, get_base_url

app = FastAPI(title="weatherAPI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
def fetch_weather(city: str, units: str = "metric"):
    api_key = get_api_key()
    base_url = get_base_url()
    params ={
        "q": city,
        "appid": api_key,
        "units": units
    }
    response = requests.get(base_url, params=params)
    if response.status_code !=200:
        raise Exception(f"Error fetching data for weather:{response.status_code} {response.text}")
    return response.json()

@app.get("/")
def entry():
    return{"status": "App Running!"}

@app.get("/Weather")
def current_weather(
    city: str = Query(..., description="City"),
    units: Optional[str] = Query("metric",description="units: metric")
    ):
    if not city:
        raise HTTPException(status_code=400, detail="City parameter is required")
    return fetch_weather(city, units)


