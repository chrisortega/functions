from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Your Python function executed successfully!"}

@app.get("/compute")
def compute_function(x: int, y: int):
    # Place your custom function logic here
    result = x + y
    return {"result": result}
