from fastapi import FastAPI
import fastapi


app = FastAPI()
@app.get("/")
def check():
    return {"message":"api is running"}