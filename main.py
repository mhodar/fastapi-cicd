from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Python"}

@app.get("/health")
def health():
    return {"status": "healthy"}
