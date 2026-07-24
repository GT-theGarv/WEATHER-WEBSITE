from fastapi import FastAPI
from datetime import datetime
from dtos import *
import requests
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

import os
load_dotenv()
key = os.getenv("api_key")

app=FastAPI()
app.mount("/HTML", StaticFiles(directory="../HTML"), name="HTML")

@app.get("/")
def home():
    return FileResponse("../HTML/home.html")

@app.post("/")
def get_info(info:INFO):
    ans={}
    url=(f"https://api.openweathermap.org/data/2.5/weather?q={info.city}&appid={key}&units=metric")
    print("before output")
    response=requests.get(url,timeout=10)
    response=(response.json())
    if response.get("cod") != 200:
        return {"error": response.get("message", "city not found")}
    if("description" in info.fields):
        ans['description']=response["weather"][0]["description"]
    for i in response["main"]:
        if i in info.fields:
            ans[i]=response["main"][i]
    if("visibility" in info.fields):
            ans['visibility']=response["visibility"]
    if("wind" in info.fields):
         for i in response["wind"]:
              ans["wind "+i]=response["wind"][i]
    for i in response["sys"]:
         if (i in info.fields):
              ans[i]=datetime.fromtimestamp(response["sys"][i]).strftime("%I:%M:%S %p")
    return ans
