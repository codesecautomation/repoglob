from fastapi import FastAPI

app = FastAPI(title="service_5220")

@app.get("/")
def read_root():
    return {"message": "Hello from service_5220"}
