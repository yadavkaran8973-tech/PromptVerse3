from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

app=FastAPI()

os.makedirs("outputs",exist_ok=True)

app.mount(
"/outputs",
StaticFiles(directory="outputs"),
name="outputs"
)

@app.get("/")
def home():
    return {"status":"PromptVerse AI service running"}
