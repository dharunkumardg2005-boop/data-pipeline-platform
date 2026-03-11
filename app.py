from fastapi import FastAPI
import psycopg2

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Data Pipeline API Running"}

@app.get("/health")
def health():
    return {"status": "OK"}