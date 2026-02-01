from fastapi import FastAPI

app = FastAPI(title="service_8072")

@app.get("/")
def read_root():
    return {"message": "Hello from service_8072"}
