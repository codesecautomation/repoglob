from fastapi import FastAPI

app = FastAPI(title="service_5350")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5350"}
