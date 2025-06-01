from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Passtore backend is running correctly"}