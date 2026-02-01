from fastapi import FastAPI

app = FastAPI(title="service_5457")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5457"}
