from fastapi import FastAPI

app = FastAPI(title="service_6963")

@app.get("/")
def read_root():
    return {"message": "Hello from service_6963"}
